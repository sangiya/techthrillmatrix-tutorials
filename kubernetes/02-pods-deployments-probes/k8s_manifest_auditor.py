"""Kubernetes Deployment manifest readiness, resource, and rollout validator."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class K8sAuditResult:
    passed: bool
    issues: list[str]


def audit_deployment_manifest(spec: dict[str, Any]) -> K8sAuditResult:
    issues: list[str] = []
    replicas = int(spec.get("replicas", 0))
    if replicas < 2:
        issues.append("replicas < 2 causes downtime during node drains or rolling restarts.")

    strategy = spec.get("strategy", {})
    if strategy.get("type") != "RollingUpdate" or strategy.get("maxUnavailable", 1) != 0:
        issues.append("Set RollingUpdate with maxUnavailable=0 for zero-downtime deploys.")

    containers = spec.get("containers", [])
    if not containers:
        issues.append("No containers declared in pod template.")
    for c in containers:
        name = c.get("name", "unnamed")
        if ":latest" in str(c.get("image", "")):
            issues.append(f"Container '{name}' uses :latest tag instead of pinned digest/version.")
        if not c.get("readinessProbe"):
            issues.append(f"Container '{name}' lacks readinessProbe; Service routes traffic before app is ready.")
        if not c.get("livenessProbe"):
            issues.append(f"Container '{name}' lacks livenessProbe to restart deadlocked processes.")
        res = c.get("resources", {})
        if not res.get("requests") or not res.get("limits"):
            issues.append(f"Container '{name}' missing CPU/memory requests and limits.")

    return K8sAuditResult(passed=(len(issues) == 0), issues=issues)


FRAGILE_DEPLOYMENT = {
    "replicas": 1,
    "strategy": {"type": "Recreate"},
    "containers": [{"name": "api", "image": "myorg/api:latest"}],
}

RESILIENT_DEPLOYMENT = {
    "replicas": 3,
    "strategy": {"type": "RollingUpdate", "maxSurge": 1, "maxUnavailable": 0},
    "containers": [
        {
            "name": "api",
            "image": "myorg/api:2.4.1",
            "readinessProbe": {"httpGet": "/health/ready", "periodSeconds": 5},
            "livenessProbe": {"httpGet": "/health/live", "periodSeconds": 10},
            "resources": {"requests": {"cpu": "250m", "memory": "256Mi"}, "limits": {"cpu": "500m", "memory": "512Mi"}},
        }
    ],
}

if __name__ == "__main__":
    print("FRAGILE:", audit_deployment_manifest(FRAGILE_DEPLOYMENT))
    print("RESILIENT:", audit_deployment_manifest(RESILIENT_DEPLOYMENT))
