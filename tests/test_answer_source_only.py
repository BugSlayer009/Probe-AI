import unittest

from interviewer.cite import Cite
from interviewer.claims import check_answer
from tests.helpers import make_repo


class AnswerSourceOnlyTest(unittest.TestCase):
    def test_readme_text_alone_cannot_support_answer_fact(self):
        repo, _ = make_repo({
            "README.md": "Redis cache request stores tokens for every user.\n",
            "src/app.py": "def main():\n    return 1\n",
        })
        self.assertEqual(check_answer("demo", "Redis cache request stores tokens", Cite(repos={"demo": repo})), [])


if __name__ == "__main__":
    unittest.main()
