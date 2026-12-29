"""Small, explicit metamorphic checks for answer source matching.

These checks cover spelling and presentation changes. They are not a semantic
accuracy benchmark and do not claim support for translations or Hinglish.
"""
import unittest

from interviewer.cite import Cite
from interviewer.claims import check_answer
from tests.helpers import make_repo


class AnswerMetamorphicTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo, _ = make_repo({
            "src/limiter.py": (
                "def allow_request(redis_client, user_key, token_cost):\n"
                "    available = redis_client.get(user_key)\n"
                "    return available >= token_cost\n"
            )
        })

    def test_case_order_and_filler_do_not_change_matching_lines(self):
        cite = Cite(repos={"limiter": self.repo})
        variants = (
            "Redis client gets user key token cost",
            "the USER KEY is fetched by the redis client, then compare token cost",
            "redis client um gets the user key and token cost",
        )
        locations = [
            [(e["path"], e["start_line"]) for e in check_answer("limiter", answer, cite)]
            for answer in variants
        ]
        self.assertTrue(all(locations))
        self.assertTrue(all(found == locations[0] for found in locations[1:]))

    def test_small_typo_preserves_source_location(self):
        cite = Cite(repos={"limiter": self.repo})
        exact = check_answer("limiter", "redis client gets user key", cite)
        typo = check_answer("limiter", "redis clien gets user key", cite)
        self.assertEqual([(e["path"], e["start_line"]) for e in exact],
                         [(e["path"], e["start_line"]) for e in typo])


if __name__ == "__main__":
    unittest.main()

