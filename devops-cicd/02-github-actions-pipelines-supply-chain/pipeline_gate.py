"""CI/CD Pipeline DAG Scheduler, Cache Key Generator & Supply-Chain Policy Gate.

Zero external dependencies — runnable teaching lab for @TechThrillMatrix.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import hashlib
import re

SHA40_RE = re.compile(r"^[0-9a-f]{40}$")


@dataclass(frozen=True)
class StepAction:
    uses: str
    run_cmd: str = ""


@dataclass(frozen=True)
class PipelineJob:
    name: str
    needs: tuple[str, ...] = ()
    permissions: dict[str, str] = field(default_factory=lambda: {"contents": "read"})
    steps: tuple[StepAction, ...] = ()


def audit_supply_chain(jobs: list[PipelineJob]) -> list[str]:
    """Fail builds using mutable action tags or over-broad write-all tokens."""
    violations: list[str] = []
    for job in jobs:
        if job.permissions.get("all") == "write-all" or len([v for v in job.permissions.values() if v == "write"]) > 2:
            violations.append(f"{job.name}: over-privileged GITHUB_TOKEN permissions {job.permissions}")
        for step in job.steps:
            if not step.uses:
                continue
            if "@" not in step.uses:
                violations.append(f"{job.name}: unversioned action {step.uses}")
                continue
            action_name, ref = step.uses.rsplit("@", 1)
            if not SHA40_RE.match(ref):
                violations.append(f"{job.name}: mutable ref '{ref}' on {action_name}; pin full 40-char commit SHA")
    return violations


def schedule_dag(jobs: list[PipelineJob]) -> list[list[str]]:
    """Kahn's topological wave scheduler for parallel CI fan-out."""
    by_name = {job.name: job for job in jobs}
    indegree = {job.name: len(job.needs) for job in jobs}
    dependents: dict[str, list[str]] = {job.name: [] for job in jobs}
    for job in jobs:
        for dep in job.needs:
            if dep not in by_name:
                raise ValueError(f"Unknown dependency '{dep}' in job '{job.name}'")
            dependents[dep].append(job.name)

    waves: list[list[str]] = []
    ready = sorted(name for name, deg in indegree.items() if deg == 0)
    visited = 0
    while ready:
        waves.append(ready)
        visited += len(ready)
        next_ready: list[str] = []
        for name in ready:
            for child in dependents[name]:
                indegree[child] -= 1
                if indegree[child] == 0:
                    next_ready.append(child)
        ready = sorted(next_ready)

    if visited != len(jobs):
        raise ValueError("Cycle detected in CI pipeline DAG")
    return waves


def build_cache_key(os_name: str, lockfile_bytes: bytes, runtime_version: str) -> str:
    digest = hashlib.sha256(lockfile_bytes).hexdigest()[:16]
    return f"deps-{os_name}-{runtime_version}-{digest}"


def sign_artifact_provenance(artifact_bytes: bytes, commit_sha: str, signing_key: str) -> str:
    artifact_sha = hashlib.sha256(artifact_bytes).hexdigest()
    payload = f"slsa-v1|{artifact_sha}|{commit_sha}"
    sig = hashlib.sha256((signing_key + "|" + payload).encode()).hexdigest()
    return f"{artifact_sha}:{sig[:16]}"


if __name__ == "__main__":
    unsafe = [
        PipelineJob("build", permissions={"all": "write-all"}, steps=(StepAction("actions/checkout@v4"),)),
    ]
    hardened = [
        PipelineJob("lint", steps=(StepAction("actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11"),)),
        PipelineJob("unit-test", steps=(StepAction("actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11"),)),
        PipelineJob("package", needs=("lint", "unit-test"), permissions={"contents": "read", "packages": "write"}, steps=(StepAction("docker/build-push-action@4a13e500e55cf31b7a5d59a38ab2040ab0f42f56"),)),
        PipelineJob("deploy-prod", needs=("package",), permissions={"id-token": "write"}, steps=(StepAction("aws-actions/configure-aws-credentials@e3dd6a429d7300a6a4c196c26e071d42e0343502"),)),
    ]
    print("unsafe_violations:", audit_supply_chain(unsafe))
    print("hardened_violations:", audit_supply_chain(hardened))
    print("execution_waves:", schedule_dag(hardened))
    print("cache_key:", build_cache_key("ubuntu-24.04", b"pytest==8.3.0\n", "py3.12"))
    print("provenance:", sign_artifact_provenance(b"release-wheel-binary", "b4ffde65f46336ab88eb53be808477a3936bae11", "oidc-ephemeral"))
