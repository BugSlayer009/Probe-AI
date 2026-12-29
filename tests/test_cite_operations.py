import unittest

from interviewer.cite import Cite
from tests.helpers import make_repo


class CiteOperationNameTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo, cls.sha = make_repo({"src/app.py": "def cache_requests(redis_client, request_key):\n    return redis_client.get(request_key)\n"})

    def test_all_six_spec_named_operations_validate_real_sources(self):
        cite = Cite(
            resume_text="Built a Redis cache.",
            jd_text="Must have Python.",
            repos={"app": self.repo},
            build_texts={"app": ["Ran 4 tests: OK"]},
        )
        cite.add_answer(1, "The Redis cache handles requests.")
        self.assertEqual(cite.cite_resume("Built a Redis cache."), cite.resume("Built a Redis cache."))
        self.assertEqual(cite.cite_jd("Must have Python."), cite.job_description("Must have Python."))
        self.assertEqual(cite.cite_build("app", "Ran 4 tests"), cite.build("app", "Ran 4 tests"))
        self.assertEqual(cite.cite_code("app", "src/app.py", "redis_client.get"),
                         cite.code("app", "src/app.py", needle="redis_client.get"))
        self.assertEqual(cite.cite_commit("app", self.sha), cite.commit("app", self.sha))
        self.assertEqual(cite.cite_answer(1, "Redis cache handles"), cite.answer(1, "Redis cache handles"))
        self.assertIsNone(cite.cite_code("app", "../src/app.py", "cache"))
        self.assertIsNone(cite.cite_answer(2, "not recorded"))


if __name__ == "__main__":
    unittest.main()

