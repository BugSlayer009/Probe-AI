import unittest

from interviewer.cite import Cite
from interviewer.copilot import Copilot
from interviewer.jd import parse_requirements
from tests.helpers import make_repo


class RepositoryRelevanceTest(unittest.TestCase):
    def test_source_overlap_creates_cited_question_cue_not_a_skill_claim(self):
        repo, _ = make_repo({"src/app.py": "def convert_csv_to_json(csv_rows, normalize_rows):\n    return normalize_rows(csv_rows)\n"})
        copilot = Copilot()
        copilot.cite = Cite(repos={"demo-app": repo})
        copilot.requirements = parse_requirements("Must have:\n- CSV JSON normalize rows\n")
        relevance, evidence = copilot._relevance({"repo": "demo-app"})
        self.assertIn("1 must-have", relevance)
        self.assertIn("question-planning cue, not proof of skill", relevance)
        self.assertTrue(any(item["type"] == "code" and item["path"] == "src/app.py" for item in evidence))

    def test_missing_repository_stays_unassessed(self):
        copilot = Copilot()
        copilot.requirements = parse_requirements("Must have:\n- Python\n")
        relevance, evidence = copilot._relevance({"repo": None})
        self.assertIn("not assessed", relevance)
        self.assertEqual(evidence, [])


if __name__ == "__main__":
    unittest.main()

