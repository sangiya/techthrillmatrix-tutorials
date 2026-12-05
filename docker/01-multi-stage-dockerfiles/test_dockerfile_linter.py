import unittest
from dockerfile_linter import BLOATED_DOCKERFILE, OPTIMIZED_DOCKERFILE, audit_dockerfile


class DockerfileLinterTests(unittest.TestCase):
    def test_detects_bloated_dockerfile_issues(self):
        res = audit_dockerfile(BLOATED_DOCKERFILE)
        self.assertFalse(res.is_multi_stage)
        self.assertFalse(res.has_non_root_user)
        self.assertEqual(len(res.issues), 3)

    def test_passes_hardened_multi_stage_dockerfile(self):
        res = audit_dockerfile(OPTIMIZED_DOCKERFILE)
        self.assertTrue(res.is_multi_stage)
        self.assertTrue(res.has_non_root_user)
        self.assertTrue(res.copies_manifest_before_src)
        self.assertEqual(res.issues, [])


if __name__ == "__main__":
    unittest.main()
