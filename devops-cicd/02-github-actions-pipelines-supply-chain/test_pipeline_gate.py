import unittest

from pipeline_gate import (
    PipelineJob,
    StepAction,
    audit_supply_chain,
    build_cache_key,
    schedule_dag,
    sign_artifact_provenance,
)


class TestPipelineGate(unittest.TestCase):
    def test_detects_mutable_tags_and_broad_permissions(self) -> None:
        jobs = [
            PipelineJob(
                "ci",
                permissions={"all": "write-all"},
                steps=(StepAction("actions/checkout@main"),),
            )
        ]
        issues = audit_supply_chain(jobs)
        self.assertEqual(len(issues), 2)
        self.assertIn("write-all", issues[0])
        self.assertIn("mutable ref", issues[1])

    def test_topological_parallel_waves_and_cycle_guard(self) -> None:
        sha = "a" * 40
        jobs = [
            PipelineJob("lint", steps=(StepAction(f"actions/checkout@{sha}"),)),
            PipelineJob("test", steps=(StepAction(f"actions/checkout@{sha}"),)),
            PipelineJob("release", needs=("lint", "test"), steps=(StepAction(f"actions/upload@{sha}"),)),
        ]
        self.assertEqual(audit_supply_chain(jobs), [])
        self.assertEqual(schedule_dag(jobs), [["lint", "test"], ["release"]])

        cyclic = [
            PipelineJob("a", needs=("b",)),
            PipelineJob("b", needs=("a",)),
        ]
        with self.assertRaises(ValueError):
            schedule_dag(cyclic)

    def test_deterministic_cache_key_and_provenance(self) -> None:
        k1 = build_cache_key("linux", b"fastapi==0.115.0", "3.12")
        k2 = build_cache_key("linux", b"fastapi==0.115.1", "3.12")
        self.assertNotEqual(k1, k2)
        sig1 = sign_artifact_provenance(b"bin-v1", "1" * 40, "oidc")
        sig2 = sign_artifact_provenance(b"bin-v1", "1" * 40, "oidc")
        self.assertEqual(sig1, sig2)


if __name__ == "__main__":
    unittest.main()
