import unittest
from git_workflow_sim import simulate_merge_rebase_and_reflog


class GitWorkflowSimTests(unittest.TestCase):
    def test_rebase_linear_history_and_reflog_rescue(self):
        out = simulate_merge_rebase_and_reflog()
        self.assertIn("add login", out["linear_log"])
        self.assertIn("hotfix on main", out["linear_log"])
        self.assertEqual(out["lost_commit"], out["recovered_commit"])
        self.assertIn("add login", out["after_rescue_log"])


if __name__ == "__main__":
    unittest.main()
