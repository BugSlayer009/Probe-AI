import unittest

from interviewer.copilot import Copilot
from tests.test_baseline import make_start


class AdaptiveFollowupTest(unittest.TestCase):
    def test_empty_answer_queues_one_anchored_followup_before_next_topic(self):
        copilot = Copilot()
        copilot.start(**make_start())
        first = copilot.suggest()
        self.assertTrue(first["evidence"])
        copilot.asked(first["question"])
        result = copilot.record("")
        self.assertIn("follow_up", result)
        next_question = copilot.suggest()
        self.assertEqual(next_question["question"], result["follow_up"])
        self.assertEqual(next_question["area"], first["area"])
        self.assertTrue(next_question["evidence"])
        copilot.asked(next_question["question"])
        copilot.record("Still no answer.")
        self.assertNotEqual(copilot.suggest()["question"], next_question["question"])


if __name__ == "__main__":
    unittest.main()

