# Kubernetes Pods, Readiness Probes & Zero-Downtime Rolling Updates — Full Instructor Narration & Production Script

- **Lesson ID:** `kubernetes-01-pods-deployments-probes`
- **Academy Category #19:** Containers and orchestration (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 3-5 (Intermediate)
- **Prerequisites:** docker/02-multi-stage-dockerfiles

## Long Tutorial Spoken Script

### 00:00 Why Your Kubernetes Deploy Drops Users With 502 Errors
You switch your backend over to Kubernetes expecting automatic zero-downtime deploys—yet every single time you push an update, customers hit five-oh-two Bad Gateway errors for twenty seconds! What happened? Single replicas, missing readiness probes letting Services send traffic into booting apps, pinned latest tags, and Recreate rollouts kill uptime silently! Today we dissect Kubernetes Pods versus Deployments, Readiness versus Liveness probes, strict resource limits, and build a working Python manifest policy auditor preventing fragile specs before they ever hit kubectl apply.

### 00:55 Pod vs ReplicaSet vs Deployment Hierarchy
Never create bare standalone Pods directly in production! A Pod is just one ephemeral container unit—if its underlying node crashes or drains for updates, a standalone Pod dies forever! Instead you declare a Deployment cleanly. The Deployment manages ReplicaSets declaring your desired count—say three replicas running version two point four point one—and orchestrates swapping old ReplicaSet pods incrementally into new ReplicaSet pods during upgrades while automatically replacing any crashed instances.

### 01:55 Anatomy of a Fragile Single-Replica Deployment
Inspect FRAGILE_DEPLOYMENT inside k8s_manifest_auditor.py lines thirty-eight through forty-two. Look how brief and risky it looks: replicas equal one, strategy Recreate—which kills the lone pod BEFORE launching the new one causing total downtime!—container image tagged latest, zero readinessProbe, zero livenessProbe, and zero resource requests or limits. Running k8s_manifest_auditor catches all five production risks immediately before deploying!

### 02:55 Readiness Probe vs Liveness Probe (Never Confuse Them!)
This single distinction prevents most Kubernetes production disasters: Readiness Probes control traffic routing, whereas Liveness Probes trigger container restarts! When a new Java or Python pod starts up, its process is alive right away yet still loading caches or warm connections for eight seconds. A failed readinessProbe pulls that pod cleanly out of the Service load balancer without killing it! Meanwhile a failing livenessProbe signals a deadlocked frozen process—telling Kubelet to kill and restart that container automatically.

### 03:55 Zero-Downtime RollingUpdate & Resilient Spec Walkthrough
Look line by line at RESILIENT_DEPLOYMENT inside k8s_manifest_auditor.py lines forty-four through fifty-five! Replicas sits at three across cluster nodes. RollingUpdate declares maxSurge one and maxUnavailable zero—guaranteeing Kubernetes spins UP and readiness-verifies a brand-new fourth pod BEFORE draining and terminating any existing healthy pod! Container image pins immutable version 2.4.1 rather than latest, declares distinct health ready and health live endpoints, and bounds CPU and memory requests plus limits.

### 04:55 Requests vs Limits: Stopping Noisy-Neighbor OOMKills
Omitting CPU and memory resources lets one runaway memory leak crash innocent co-located containers on the same worker node! Understand both numbers: Requests reserve guaranteed capacity Kubernetes uses when picking which node schedules your pod. Limits enforce hard ceilings—if memory exceeds limits, the Linux kernel OOMKills just that container cleanly protecting neighbors; if CPU exceeds limits, CFS bandwidth throttles rather than killing. Set both thoughtfully and match heap caps accordingly.

### 05:50 The Liveness Probe Outage Trap (Checking External DBs)
Watch out for one infamous outage pattern: wiring SELECT 1 against Postgres inside your livenessProbe endpoint! If Postgres pauses for twelve seconds during failover, EVERY single API pod fails its livenessProbe simultaneously—causing Kubernetes to reboot ALL your API pods in an endless crash loop precisely when your DB recovers! Keep database connectivity inside readinessProbe so traffic shifts safely, and reserve livenessProbe strictly for internal in-process deadlock checks!

### 06:45 Writing Automated Manifest Policy Checks in CI
Check audit_deployment_manifest lines fourteen through thirty-five of k8s_manifest_auditor.py. Using pure Python dataclass validation, it verifies replicas at least two, confirms strategy RollingUpdate with maxUnavailable zero, rejects colon latest container tags, checks both readinessProbe and livenessProbe exist on every container, and confirms requests plus limits are populated. Running test_k8s_manifest_auditor.py verifies fragile vs resilient specs cleanly in under one millisecond!

### 07:40 How preStop Sleep Eliminates Last-Second Dropped Connections
Even with readinessProbe passing, Kubernetes updates kube-proxy iptables asynchronously while terminating an old pod! Notice that tiny millisecond race: SIGTERM reaches your app slightly before every load-balancer node removes the dying pod's IP! Production services combine exec-form PID 1 shutdown handlers with a brief five-second preStop lifecycle sleep—giving cluster endpoints ample time to drain the IP before draining in-flight HTTP responses gracefully.

### 08:30 When to Use Kubernetes vs Simpler Platforms
Before spinning up complex Kubernetes clusters everywhere, apply real engineering judgment! Choose Kubernetes when operating multiple microservices needing auto-scaling, canary or rolling deployments, custom network policies, or multi-cloud portability. For single-team MVPs or three-container web backends, managed containers like Cloud Run, ECS Fargate, or simple Docker Compose deploy in five minutes with zero control-plane ops burden!

### 08:50 Pairing Deployments With PodDisruptionBudget & HPA
Before deploying critical services into multi-node clusters, add two companion YAML specs alongside Deployment: PodDisruptionBudget and HorizontalPodAutoscaler! When your cloud provider drains worker nodes cleanly during OS security patching, Kubernetes refuses to evict too many pods simultaneously whenever PodDisruptionBudget specifies minAvailable two! Meanwhile HorizontalPodAutoscaler monitors real CPU or custom RPS metrics against container requests—automatically scaling replicas from three to ten during daytime bursts and shrinking back cleanly at night.

### 09:40 Debugging CrashLoopBackOff vs Pending Pods Fast
When a Kubernetes rollout stalls in staging, two commands pinpoint root causes in ten seconds rather than guessing! First run kubectl describe pod passing your pod name to inspect Scheduler Events: ImagePullBackOff means private registry credentials or wrong version tag, while Insufficient CPU means resource requests exceeded cluster node room! Second, if status prints CrashLoopBackOff, run kubectl logs dash dash previous to view the exact panic stack trace from the container just before crashing!

### 10:25 Top Kubernetes Deployments Interview Questions
Wrap up with three Kubernetes interview staples! Question one: what does exit code 137 on a pod mean? Process terminated by SIGKILL from exceeding its Linux container memory limit (OOMKilled). Question two: what happens if readinessProbe lacks initialDelaySeconds or startupProbe for slow JVM startups? Repeated failed liveness kills boot loops prematurely! Question three: why avoid Recreate strategy in web services? Because Kubernetes shuts down every existing replica before booting replacements, guaranteeing visible downtime.

### 09:15 Production Challenge & Checklist
Your practice exercise right now: extend k8s_manifest_auditor.py to validate that startupProbe exists for slow-booting Java apps OR check terminationGracePeriodSeconds exceeds thirty seconds, and test it inside test_k8s_manifest_auditor.py. Always keep replicas at least two, set RollingUpdate maxUnavailable zero, isolate DB dependencies to readiness probes, pin versioned tags, and bound resources cleanly!

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: Readiness vs Liveness Probe: The #1 Kubernetes Mistake!
**Hook:** Checking Postgres inside livenessProbe can wipe your whole cluster!
Stop putting database checks inside your Kubernetes livenessProbe! When Postgres hiccups for ten seconds, EVERY pod fails livenessProbe together and Kubelet reboots your entire API fleet simultaneously! Keep DB checks in readinessProbe to pause traffic cleanly, and reserve livenessProbe strictly for app deadlocks!

### Short 2: Why Every Kubernetes Deploy Causes 502 Errors (And Fix)
**Hook:** Missing this 1 strategy flag drops active users on deploy!
Seeing brief 502 errors during kubectl apply? Check strategy type and maxUnavailable! Setting maxUnavailable to zero with RollingUpdate and adding a real readinessProbe tells Kubernetes to boot and verify your brand-new Pod BEFORE terminating a single live container!

### Short 3: Never Deploy :latest Docker Tags to Kubernetes!
**Hook:** Why image: myorg/api:latest breaks rollbacks silently!
Using image colon latest inside Kubernetes manifests breaks reproducibility! Tomorrow latest points to a different digest—so scaling up a replica downloads mismatched code across pods and blocks clean rollbacks! Always pin immutable semantic tags or SHA digests!

### Short 4: Kubernetes Pod vs ReplicaSet vs Deployment in 30 Seconds
**Hook:** Why you should NEVER deploy raw Pods in production!
Quick K8s rule: a bare Pod never heals itself if its worker node dies! Wrap Pods inside a Deployment! The Deployment supervises ReplicaSets keeping three copies alive automatically and orchestrates rolling updates and instant rollbacks cleanly!

### Short 5: CPU vs Memory Limits in Kubernetes (One Throttles, One Kills!)
**Hook:** Exceeding CPU vs Memory limits behaves VERY differently in K8s!
Important Linux container fact in Kubernetes: exceed your CPU limit, and the Linux kernel simply throttles CPU shares slowly—yet exceed your memory limit by even one megabyte, and the OOMKiller terminates your pod instantly with Exit Code 137! Set both requests and limits deliberately!

### Short 6: Why You Need a 5-Second preStop Sleep in Kubernetes!
**Hook:** Readiness probes alone STILL drop requests for 1 second during rollout!
Think adding a readinessProbe eliminates 100% of dropped deploy traffic? Almost! There's a tiny race window when Kubelet sends SIGTERM while kube-proxy still removes the dying pod's IP across nodes! Adding a lifecycle preStop sleep 5 lets cluster endpoints drain safely before shutdown!

### Short 7: When NOT to Use Kubernetes (Honest Architect Advice)
**Hook:** Does your 2-person startup really need Kubernetes?
Should a 2-developer MVP launch on Kubernetes? Rarely! Managing ingress controllers, upgrades, and YAML sprawl steals product shipping time! Run Cloud Run or Fargate for stateless containers until multi-service scale, compliance, or custom scheduling genuinely justifies K8s!

### Short 8: Catch Bad Kubernetes YAML Before kubectl apply Using Python!
**Hook:** Validate replicas, probes & limits automatically in 1ms CI!
Stop letting broken single-replica YAML sneak into production! Write an automated manifest policy test in Python checking replicas at least two, RollingUpdate maxUnavailable zero, pinned image versions, probes, and resource limits cleanly before any cluster deploy!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`k8s_manifest_auditor.py`)
```python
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
```

**Line-by-Line Explanation:**
- **Line 8 (`@dataclass(frozen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 14 (`audit_deployment_manifest`):** Defines the core reusable function for this practical lab.
- **Line 15 (`issues: list[str]`):** Sets up the structured data or rule configuration used by the demo.
- **Line 16 (`replicas`):** Sets up the structured data or rule configuration used by the demo.
- **Line 17 (`if replicas < 2:`):** Applies the safety guardrail or business rule check before continuing.
- **Line 20 (`strategy`):** Sets up the structured data or rule configuration used by the demo.
