import concurrent.futures
import json
from pathlib import Path
import tempfile
import unittest
from runtime.foundry import Workspace, FoundryError


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'private'
        self.w = Workspace.initialize(self.root)

    def test_register_and_retry(self):
        a = self.w.register('Flint', 'QA', 'a')
        self.assertEqual(a, self.w.register('Flint', 'QA', 'a'))
        self.assertEqual(self.w.names(), [{'id': 'a', 'display_name': 'Flint'}])
        with self.assertRaises(FoundryError):
            self.w.register('Other', 'QA', 'a')

    def test_unicode_name_collision(self):
        self.w.register('Flint', 'QA', 'a')
        for name in (' flINT ', 'Ｆｌｉｎｔ'):
            with self.assertRaises(FoundryError):
                self.w.register(name, 'Developer')

    def test_concurrent_registration(self):
        def register(i):
            try:
                return self.w.register('Same', 'Developer', 'p' + str(i))['id']
            except FoundryError:
                return None
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(register, range(12)))
        self.assertEqual(sum(r is not None for r in results), 1)
        self.assertEqual(len(self.w.names()), 1)

    def test_once_recovery_restart(self):
        self.w.register('Rook', 'QA', 'a')
        self.assertEqual(self.w.recover('a')['status'], 'pending')
        self.w.onboard('a', 'Dry humor; test assumptions.')
        w2 = Workspace(self.root)
        self.assertEqual(w2.onboard('a', 'Replacement')['status'], 'already_complete')
        self.assertIn('Dry humor', w2.recover('a')['documents']['SOUL.md'])
        self.assertNotIn('Replacement', w2.recover('a')['documents']['SOUL.md'])

    def test_partial_onboarding(self):
        self.w.register('Rook', 'QA', 'a')
        agent = self.root / 'agents' / 'a'
        agent.mkdir(parents=True)
        (agent / 'SOUL.md').write_text('original draft', encoding='utf-8')
        self.w.onboard('a', 'later draft')
        self.assertEqual(self.w.recover('a')['documents']['SOUL.md'], 'original draft')
        (agent / 'IDENTITY.md').unlink()
        with self.assertRaises(FoundryError):
            self.w.recover('a')

    def test_user_scope_and_agent_scope(self):
        self.w.register('Rook', 'QA', 'a')
        self.w.register('Flint', 'QA', 'b')
        self.w.set_preference('a', 'person1', 'Prefer short replies.')
        self.assertIsNone(self.w.preference('a', 'person2'))
        self.assertIsNone(self.w.preference('b', 'person1'))
        self.assertIn('short replies', self.w.preference('a', 'person1'))
        self.w.set_preference('a', 'person1', 'Prefer detailed replies.')
        self.assertNotIn('short replies', self.w.preference('a', 'person1'))

    def test_path_traversal_and_unknown_ids(self):
        self.w.register('Rook', 'QA', 'a')
        for id_ in ('../evil', 'unregistered', 'a/b'):
            with self.assertRaises(FoundryError):
                self.w.recover(id_)
        with self.assertRaises(FoundryError):
            self.w.set_preference('a', '../other', 'test')

    def test_symlink_rejected(self):
        self.w.register('Rook', 'QA', 'a')
        self.w.onboard('a', 'test')
        soul = self.root / 'agents' / 'a' / 'SOUL.md'
        other = Path(self.temp.name) / 'other.md'
        other.write_text('other', encoding='utf-8')
        soul.unlink()
        try:
            soul.symlink_to(other)
        except (OSError, NotImplementedError):
            self.skipTest('Symlink creation unavailable')
        with self.assertRaises(FoundryError):
            self.w.recover('a')

    def test_private_ignore_and_existing_directory(self):
        ignore = (self.root / '.gitignore').read_text()
        self.assertIn('.foundry/', ignore)
        self.assertNotIn('agents/', ignore)
        not_empty = Path(self.temp.name) / 'existing'
        not_empty.mkdir()
        (not_empty / 'README.md').write_text('existing')
        with self.assertRaises(FoundryError):
            Workspace.initialize(not_empty)

    def test_marker_validation(self):
        self.w.register('Rook', 'QA', 'a')
        self.w.onboard('a', 'test')
        (self.root / 'agents' / 'a' / 'onboarding.json').write_text(json.dumps({'agent_id': 'b', 'status': 'complete'}))
        with self.assertRaises(FoundryError):
            self.w.recover('a')


if __name__ == '__main__':
    unittest.main()
