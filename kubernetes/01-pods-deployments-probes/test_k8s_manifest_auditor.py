import unittest
from k8s_manifest_auditor import FRAGILE_DEPLOYMENT, RESILIENT_DEPLOYMENT, audit_deployment_manifest


class K8sManifestAuditorTests(unittest.TestCase):
    def test_detects_fragile_single_replica_deployment(self):
        res = audit_deployment_manifest(FRAGILE_DEPLOYMENT)
        self.assertFalse(res.passed)
        self.assertGreaterEqual(len(res.issues), 5)

    def test_approves_resilient_rolling_update_manifest(self):
        res = audit_deployment_manifest(RESILIENT_DEPLOYMENT)
        self.assertTrue(res.passed)
        self.assertEqual(res.issues, [])


if __name__ == "__main__":
    unittest.main()
