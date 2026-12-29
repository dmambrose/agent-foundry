"""Small local, trusted-controller reference runtime; not a security sandbox."""
import argparse
import contextlib
import json
import os
from pathlib import Path
import re
import sqlite3
import tempfile
import unicodedata
import uuid
from datetime import datetime, timezone


class FoundryError(Exception):
    pass


def now():
    return datetime.now(timezone.utc).isoformat()


def clean_id(value):
    if not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}', value):
        raise FoundryError('Invalid opaque identifier')
    return value


def name_key(name):
    name = unicodedata.normalize('NFKC', name).strip()
    if not name or len(name) > 64 or any(unicodedata.category(c).startswith('C') for c in name):
        raise FoundryError('Name must be 1–64 visible characters')
    return name, name.casefold()


def safe_path(root, *parts):
    """Reject existing symlinks and escapement; trusted controller only (not TOCTOU-safe)."""
    path = root
    for part in parts:
        if not part or part in ('.', '..') or '/' in part or '\\' in part:
            raise FoundryError('Unsafe path component')
        path = path / part
        if path.is_symlink():
            raise FoundryError('Symlink not allowed')
    if not path.resolve().is_relative_to(root):
        raise FoundryError('Path outside workspace')
    return path


def atomic_write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix='.tmp-')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as out:
            out.write(text)
            out.flush()
            os.fsync(out.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def create_once(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix='.tmp-')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as out:
            out.write(text)
            out.flush()
            os.fsync(out.fileno())
        try:
            os.link(tmp, path)  # publish complete file without replacing a prior one
        except FileExistsError:
            pass
    finally:
        os.unlink(tmp)


class Workspace:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.state = safe_path(self.root, '.foundry')
        self.db = safe_path(self.root, '.foundry', 'registry.sqlite3')
        if not self.db.is_file():
            raise FoundryError('Not an initialized private workspace')

    @classmethod
    def initialize(cls, root):
        root = Path(root).resolve()
        root.mkdir(parents=True, exist_ok=True)
        state = safe_path(root, '.foundry')
        db = safe_path(root, '.foundry', 'registry.sqlite3')
        if not db.exists() and (any(p != state for p in root.iterdir()) or (state.exists() and any(state.iterdir()))):
            raise FoundryError('Initialize in a new or empty private directory, not an existing checkout')
        state.mkdir(mode=0o700, exist_ok=True)
        with sqlite3.connect(db, timeout=20) as con:
            con.execute('CREATE TABLE IF NOT EXISTS agents (id TEXT PRIMARY KEY, display_name TEXT NOT NULL, name_key TEXT UNIQUE NOT NULL, role TEXT NOT NULL, created TEXT NOT NULL)')
        create_once(safe_path(root, '.gitignore'), '.foundry/\n.env\n.env.*\n*.pem\n*.key\n*.pfx\n*.log\n.runtime/\n.private/\n')
        return cls(root)

    @contextlib.contextmanager
    def connection(self):
        con = sqlite3.connect(self.db, timeout=20)
        con.row_factory = sqlite3.Row
        try:
            with con:
                yield con
        finally:
            con.close()

    def register(self, display_name, role, agent_id=None):
        name, key = name_key(display_name)
        if not role.strip() or any(unicodedata.category(c).startswith('C') for c in role) or len(role) > 120:
            raise FoundryError('Role must be a short nonempty line')
        # Assign once in the trusted host. An optional preassigned opaque ID allows a retry.
        agent_id = clean_id(agent_id) if agent_id else uuid.uuid4().hex
        with self.connection() as con:
            con.execute('BEGIN IMMEDIATE')
            existing = con.execute('SELECT * FROM agents WHERE id=?', (agent_id,)).fetchone()
            if existing:
                if existing['display_name'] != name or existing['role'] != role:
                    raise FoundryError('Existing stable ID has different registration; use the registered identity')
                return dict(existing)
            try:
                con.execute('INSERT INTO agents VALUES (?,?,?,?,?)', (agent_id, name, key, role, now()))
            except sqlite3.IntegrityError as e:
                raise FoundryError('Display name is already reserved; choose a distinct name') from e
            return dict(con.execute('SELECT * FROM agents WHERE id=?', (agent_id,)).fetchone())

    def names(self):
        with self.connection() as con:
            return [dict(r) for r in con.execute('SELECT id, display_name FROM agents ORDER BY created,id')]

    def get_agent(self, agent_id):
        with self.connection() as con:
            row = con.execute('SELECT * FROM agents WHERE id=?', (clean_id(agent_id),)).fetchone()
        if not row:
            raise FoundryError('Unknown agent ID')
        return dict(row)

    def onboard(self, agent_id, persona):
        row = self.get_agent(agent_id)
        if not persona.strip() or len(persona) > 16000:
            raise FoundryError('Persona must be nonempty and at most 16000 characters')
        # Serialize all onboarding via database write transaction; crash before marker is recoverable.
        with self.connection() as con:
            con.execute('BEGIN IMMEDIATE')
            marker = safe_path(self.root, 'agents', agent_id, 'onboarding.json')
            if marker.exists():
                self.recover(agent_id)
                return {'status': 'already_complete', 'agent_id': agent_id}
            identity = f"# Working identity\n\n- Stable agent ID: {agent_id}\n- Chosen display name: {row['display_name']}\n- Primary responsibility: {row['role']}\n"
            create_once(safe_path(self.root, 'agents', agent_id, 'IDENTITY.md'), identity)
            create_once(safe_path(self.root, 'agents', agent_id, 'SOUL.md'), '# Personal working style\n\n' + persona.strip() + '\n')
            create_once(safe_path(self.root, 'agents', agent_id, 'MEMORY.md'), '# Curated memory\n')
            create_once(safe_path(self.root, 'agents', agent_id, 'EVOLUTION.md'), '# Evolution\n')
            atomic_write(marker, json.dumps({'agent_id': agent_id, 'status': 'complete', 'completed_at': now(), 'schema': 1}, indent=2) + '\n')
            return {'status': 'complete', 'agent_id': agent_id}

    def recover(self, agent_id):
        row = self.get_agent(agent_id)
        marker = safe_path(self.root, 'agents', agent_id, 'onboarding.json')
        if not marker.is_file():
            return {'agent': row, 'status': 'pending'}
        meta = json.loads(marker.read_text(encoding='utf-8'))
        if meta.get('agent_id') != agent_id or meta.get('status') != 'complete':
            raise FoundryError('Invalid onboarding marker')
        docs = {}
        for name in ('IDENTITY.md', 'SOUL.md'):
            path = safe_path(self.root, 'agents', agent_id, name)
            if not path.is_file():
                raise FoundryError(f'Missing identity document: {name}; restore rather than regenerate')
            docs[name] = path.read_text(encoding='utf-8')
        return {'agent': row, 'status': 'complete', 'documents': docs}

    def set_preference(self, agent_id, user_id, directive):
        self.get_agent(agent_id)
        user_id = clean_id(user_id)
        if not directive.strip() or len(directive) > 4000:
            raise FoundryError('Preference must be nonempty and at most 4000 characters')
        # Only explicit/user-confirmed practical preferences. Trusted caller must verify IDs.
        path = safe_path(self.root, '.foundry', 'preferences', agent_id, user_id, 'USER.md')
        atomic_write(path, '# Confirmed practical preferences\n\n<!-- updated: ' + now() + ' -->\n\n' + directive.strip() + '\n')
        return {'status': 'saved', 'agent_id': agent_id, 'user_id': user_id}

    def preference(self, agent_id, user_id):
        self.get_agent(agent_id)
        path = safe_path(self.root, '.foundry', 'preferences', agent_id, clean_id(user_id), 'USER.md')
        return path.read_text(encoding='utf-8') if path.is_file() else None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--workspace', required=True, help='Trusted local private workspace path')
    sub = p.add_subparsers(dest='command', required=True)
    s = sub.add_parser('init'); s.add_argument('--private', action='store_true', required=True)
    s = sub.add_parser('register'); s.add_argument('--name', required=True); s.add_argument('--role', required=True); s.add_argument('--id')
    sub.add_parser('names')
    s = sub.add_parser('onboard'); s.add_argument('--id', required=True); s.add_argument('--persona-file', required=True)
    s = sub.add_parser('recover'); s.add_argument('--id', required=True)
    s = sub.add_parser('set-preference'); s.add_argument('--id', required=True); s.add_argument('--user-id', required=True); s.add_argument('--confirmed', action='store_true', required=True); s.add_argument('--file', required=True)
    s = sub.add_parser('get-preference'); s.add_argument('--id', required=True); s.add_argument('--user-id', required=True)
    args = p.parse_args()
    try:
        if args.command == 'init':
            Workspace.initialize(args.workspace); result = {'status': 'initialized'}
        else:
            w = Workspace(args.workspace)
            if args.command == 'register': result = w.register(args.name, args.role, args.id)
            elif args.command == 'names': result = w.names()
            elif args.command == 'onboard': result = w.onboard(args.id, Path(args.persona_file).read_text(encoding='utf-8'))
            elif args.command == 'recover': result = w.recover(args.id)
            elif args.command == 'set-preference': result = w.set_preference(args.id, args.user_id, Path(args.file).read_text(encoding='utf-8'))
            else: result = {'preference': w.preference(args.id, args.user_id)}
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (FoundryError, OSError, ValueError, sqlite3.Error) as error:
        p.exit(1, f'Foundry: {error}\n')


if __name__ == '__main__':
    main()
