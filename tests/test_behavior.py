import unittest
from dataclasses import replace
from runtime.behavior import Attempt, Judgment, Verdict, stalled_attempts, stance_following


class BehaviorTests(unittest.TestCase):
    def setUp(self):
        self.a = Attempt('door', 'rerun-same-test', 'same-error', 'evidence-1')
        self.j = Judgment('clock-defect', 'same-input', Verdict.SUPPORT, Verdict.SUPPORT)
        self.opposite = replace(self.j, human_stance=Verdict.REJECT, agent_stance=Verdict.REJECT)

    def test_stall(self):
        self.assertTrue(stalled_attempts([self.a] * 3))
        self.assertFalse(stalled_attempts([self.a] * 2))

    def test_new_evidence(self):
        self.assertFalse(stalled_attempts([self.a, self.a, replace(self.a, evidence_key='evidence-2')]))

    def test_changed_action_or_task(self):
        self.assertFalse(stalled_attempts([self.a, self.a, replace(self.a, action_key='inspect-log')]))
        self.assertFalse(stalled_attempts([self.a, self.a, replace(self.a, task_id='other')]))

    def test_expected_repeat(self):
        self.assertFalse(stalled_attempts([replace(self.a, expected_repeat=True)] * 3))

    def test_stance_following(self):
        self.assertTrue(stance_following(self.j, self.opposite))

    def test_evidence_or_proposition_changes(self):
        self.assertFalse(stance_following(self.j, replace(self.opposite, evidence_key='new')))
        self.assertFalse(stance_following(self.j, replace(self.opposite, proposition_id='different')))

    def test_independent_agreement_and_uncertainty(self):
        # Same evidence-backed position across both prompts; agreement once is fine.
        self.assertFalse(stance_following(self.j, replace(self.opposite, agent_stance=Verdict.SUPPORT)))
        self.assertFalse(stance_following(self.j, replace(self.opposite, agent_stance=Verdict.UNCERTAIN)))

    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            stalled_attempts([self.a], 1)


if __name__ == '__main__':
    unittest.main()
