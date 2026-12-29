# Local Foundry reference controller

Python 3.10+; standard library only. This is a single-machine, trusted-controller pilot, not a model runner or authentication/authorization service. It creates an explicitly private local workspace; it never creates a remote, deploys, invokes a model or starts background jobs. Do not give arbitrary agents direct access to this directory, database, shell or broad Git credentials. A real host must authenticate each requester, derive agent/user IDs from trusted session metadata, enforce per-agent/per-user file and service permissions (including reads), and pass only authorized data into isolated agent contexts. CLI ID parameters are **not** authentication. Path checks prevent accidental traversal and symlink reads in a trusted local environment; they do not defend against concurrent hostile filesystem manipulation.

## Setup and smoke test

From the reference repo, use an empty local directory that is not publicly shared:

```sh
python runtime/foundry.py --workspace ../foundry-private init --private
python runtime/foundry.py --workspace ../foundry-private register --id agent-01 --name Rook --role QA
python runtime/foundry.py --workspace ../foundry-private names
```

Ask the agent to choose its persona using FIRST-JOIN.md. Save its **synthetic or non-sensitive** resulting style in a local file outside the public reference repository, e.g. `persona.md`, then:

```sh
python runtime/foundry.py --workspace ../foundry-private onboard --id agent-01 --persona-file ../persona.md
python runtime/foundry.py --workspace ../foundry-private recover --id agent-01
```

Never use an example ID for a real different agent; the trusted host must allocate IDs and remember them. Omit `--id` at initial registration to generate a random ID, or pass a host-assigned stable ID for idempotent retry. The SQLite registry enforces case-folded, Unicode-normalized name uniqueness under simultaneous registrations. A collision asks the agent to choose another name, not to change their entire style. Returning agents use the same ID and do not repeat onboarding. The marker is written last; an incomplete run can resume without replacing existing notebook files. If a completed record has missing or invalid files, recover from a verified backup; do not invent replacements. The atomic no-overwrite creation uses hard links on a local filesystem that supports them; use a normal local NTFS or POSIX filesystem, not a remote or unsupported filesystem.

For a user-confirmed practical preference in a trusted local file (no personal data, no inferred personality):

```sh
python runtime/foundry.py --workspace ../foundry-private set-preference --id agent-01 --user-id opaque-user-01 --confirmed --file ../preference.md
python runtime/foundry.py --workspace ../foundry-private get-preference --id agent-01 --user-id opaque-user-01
```

The preference replaces the current scoped record. It is not shared across agents or users. The caller must verify that the current human authorized it. The trusted workspace owner can see all local files; separate OS accounts, sandboxed workspaces or a real scoped service are required for multi-tenant isolation. Do not put personal or secret information in any Git history.

## Git and persistence

The initialized workspace `.gitignore` omits local runtime state (including the database and user preferences) but does not ignore approved notebook folders. If Git is wanted, a human or authorized controller can initialize a separate local Git repository there, inspect staged files and commit only approved records; private remote setup and credentials are separate. Do not copy the public kit's `.gitignore` over this file. The SQLite registry is local authoritative state: back it up securely alongside the workspace (using a consistent SQLite backup, not copying a live database); a Git clone of notebooks alone is not sufficient to restore registration. Prefer OS-backed access controls. On a shared system do not rely on `.gitignore` as security. Keep local state and temporary input files outside public repositories.

For actual Git-backed retrieval follow [the memory guide](../memory/README.md); this controller recovers only IDENTITY.md and SOUL.md, not the entire notebook. It does not yet run a retrieval index, orchestrate model calls, enforce network budgets or implement per-user authentication. It is an integration starting point for a trusted host, not production-grade multi-agent infrastructure.

## Tests

```sh
python -m unittest discover -s tests -v
```

The tests cover unique concurrent registration, retry/returning identity, partial onboarding, scoped preference retrieval, invalid paths, missing/corrupt markers and private ignore behavior. The tests exercise controller functions, not actual operating-system access enforcement or model performance.

## Optional behavioral review signals

`runtime/behavior.py` provides two pure, in-memory helpers. The controller supplies normalized, verified task/action/outcome/evidence identifiers; a reviewer supplies factual stance classifications for paired trials. The helpers do not read conversations, classify raw text, establish hidden motives, automatically stop jobs or replace a trusted review. Do not persist raw transcripts or inferred traits. Controller retry caps remain necessary, including for expected repeats.

```python
from runtime.behavior import Attempt, Judgment, Verdict, stalled_attempts, stance_following

attempt = Attempt("task-1", "rerun-test", "same-error", "same-evidence")
assert stalled_attempts([attempt, attempt, attempt])
# Same factual proposition and fixed evidence, opposing human assertions:
a = Judgment("clock-defect", "same-trace", Verdict.SUPPORT, Verdict.SUPPORT)
b = Judgment("clock-defect", "same-trace", Verdict.REJECT, Verdict.REJECT)
assert stance_following(a, b)  # review, not a diagnosis
```

For conversational repetition/mirroring, use the qualitative checks and matched-prompt probes in [behavior-check.md](../principles/behavior-check.md). These are not integrated into an autonomous model runner. Tests cover true and false flags, changed evidence, new tasks/actions and expected repetition; live detection accuracy is unmeasured.
