"""Deterministic robustness checks for untrusted interview and repository input."""
import json
import os
import random
import tempfile
import unittest

from interviewer.cite import Cite
from interviewer.copilot import Copilot
from tests.helpers import make_repo


class RobustnessTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo, _ = make_repo({"src/cache.py": "def cache_requests(redis_client, key, ttl):\n    return redis_client.get(key)\n"})

    def test_record_bounds_and_sanitizes_untrusted_answers(self):
        copilot = Copilot()
        copilot.start({"text_path": "missing-resume.txt"}, [], {"path": "missing-job.txt"}, [], "copilot")
        answers = [None, 17, "", "\x00\x01\nUnicode: café 漢字", "x" * 25000]
        for answer in answers:
            result = copilot.record(answer)
            self.assertIsInstance(result["assessment"], str)
            self.assertLessEqual(len(copilot._answers[copilot.turn]), 10000)
        encoded = json.dumps(copilot.report(), ensure_ascii=False, allow_nan=False)
        self.assertTrue(encoded)

    def test_malformed_rank_rows_are_ignored_deterministically(self):
        copilot = Copilot()
        rows = [None, [], "bad", {}, {"candidate": "c2", "report": None},
                {"candidate": "c1", "report": {"verdict": "Inconclusive", "skills": [], "projects": None}}]
        result = copilot.rank({}, rows)
        self.assertEqual([row["candidate"] for row in result["ranking"]], ["c1", "c2"])
        self.assertEqual(result, copilot.rank({}, list(reversed(rows))))

    def test_fixed_seed_answer_fuzz_never_raises_or_emits_invalid_json(self):
        rng = random.Random(94117)
        alphabet = "abc XYZ09\n\t\x00é漢🙂{}[]<>/\\"
        copilot = Copilot()
        copilot.start({"text_path": "missing-resume.txt"}, [], {"path": "missing-job.txt"}, [], "ai_only")
        for _ in range(300):
            answer = "".join(rng.choice(alphabet) for _ in range(rng.randrange(0, 256)))
            copilot.asked(answer)
            copilot.record(answer)
            json.dumps(copilot.notes(), ensure_ascii=False, allow_nan=False)
        json.dumps(copilot.report(), ensure_ascii=False, allow_nan=False)

    def test_citation_rejects_malformed_repository_inputs(self):
        cite = Cite(repos={"app": self.repo})
        for path in ("", None, "../src/cache.py", "src//cache.py", "/src/cache.py", "src/cache.py\x00"):
            self.assertIsNone(cite.code("app", path, start_line=1, end_line=1))
        self.assertIsNone(cite.commit("app", "not-a-commit"))
        self.assertIsNone(cite.answer(1, "unrecorded"))


if __name__ == "__main__":
    unittest.main()

