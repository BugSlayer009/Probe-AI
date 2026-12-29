import os
import tempfile
import unittest

from interviewer.copilot import Copilot


class RequiredCoverageRankingTest(unittest.TestCase):
    def test_evidence_backed_must_have_coverage_breaks_same_verdict_tie(self):
        folder = tempfile.mkdtemp(prefix="iicpc-rank-test-")
        jd_path = os.path.join(folder, "job.md")
        with open(jd_path, "w", encoding="utf-8") as handle:
            handle.write("Must have:\n- Python experience.\n\nNice to have:\n- SQL experience.\n")
        evidence = [{"type": "code", "repo": "demo", "path": "app.py", "start_line": 1, "end_line": 1}]
        reports = [
            {"candidate": "nice", "report": {"verdict": "Inconclusive", "job_fit": [
                {"requirement": "SQL experience.", "level": 4, "evidence": evidence}]}},
            {"candidate": "must", "report": {"verdict": "Inconclusive", "job_fit": [
                {"requirement": "Python experience.", "level": 1, "evidence": evidence}]}},
        ]
        ranking = Copilot().rank({"path": jd_path}, reports)["ranking"]
        self.assertEqual([item["candidate"] for item in ranking], ["must", "nice"])
        self.assertIn("1/1 must-have", ranking[0]["reason"])
        self.assertIn("0/1 must-have", ranking[1]["reason"])


if __name__ == "__main__":
    unittest.main()
