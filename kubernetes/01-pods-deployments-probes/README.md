# Kubernetes Pods, Readiness Probes & Zero-Downtime Rolling Updates

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #19:** Containers and orchestration | **YouTube Category:** Science & Technology (`28`)  
**Level:** Level 3-5 (Intermediate) | **Prerequisites:** [`docker/01-multi-stage-dockerfiles`](../../docker/01-multi-stage-dockerfiles/README.md)

## Learning Objectives
- Why missing readinessProbe triggers 502 spikes on rollout
- Configure replicas >= 2 and RollingUpdate maxUnavailable=0
- Enforce CPU/memory bounds & automated manifest unit tests

## Everyday Intuition (Level 0-2 Beginner Entry)
You switch your backend over to Kubernetes expecting automatic zero-downtime deploys—yet every single time you push an update, customers hit five-oh-two Bad Gateway errors for twenty seconds! What happened? Single replicas, missing readiness probes letting Services send traffic into booting apps, pinned latest tags, and Recreate rollouts kill uptime silently! Today we dissect Kubernetes Pods versus Deployments, Readiness versus Liveness probes, strict resource limits, and build a working Python manifest policy auditor preventing fragile specs before they ever hit kubectl apply.

## Internal Architecture & Flow (Level 3-4)
- **Deployment**: Declarative Rollout Policy
- **ReplicaSet**: Maintains 3 Healthy Pods
- **Pods (x3)**: Ephemeral Running Containers
- **readinessProbe Fails**: Removed From Service Endpoints
- **App Finishes Booting**: Service Starts Sending Traffic
- **livenessProbe Fails**: Kubelet Restarts Deadlocked Pod
- **Pod Terminating**: Removed From Service List
- **preStop Sleep 5s**: Iptables Drains In-Flight
- **SIGTERM App Drain**: 0 Dropped Requests
- **Deployment (x3)**: RollingUpdate maxUnavailable=0
- **PodDisruptionBudget**: minAvailable=2 During Drains
- **HPA Autoscaler**: Scales Replicas by CPU Request

## When to Use vs. When to Avoid (Trade-off Matrix)
| Platform | Best Fit | Avoid When |
| --- | --- | --- |
| Kubernetes (EKS/GKE) | Multi-service scale, custom scheduling, multi-team | Solo founder 1-API MVP |
| Cloud Run / Fargate | Stateless APIs with fast serverless scaling | Stateful daemonsets & deep custom meshes |
| Single VM + Docker Compose | Low-cost internal dashboards & small labs | High-availability multi-node failover |

## Runnable Source Files & Verification Command
- **Source & Tests:** `k8s_manifest_auditor.py`, `test_k8s_manifest_auditor.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python k8s_manifest_auditor.py
FRAGILE: K8sAuditResult(passed=False, issues=[... 6 issues found!])
```

## Common Mistakes & Production Fix
### Resource Governance on Shared Nodes
**Problematic Pattern:**
```text
No requests/limits declared
-> Memory spike crashes critical neighbor pods!
```
**Production-Safe Pattern:**
```text
requests: {cpu: 250m, memory: 256Mi}
limits:   {cpu: 500m, memory: 512Mi}
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `k8s_manifest_auditor.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_k8s_manifest_auditor.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does Kubernetes Pods, Readiness Probes & Zero-Downtime Rolling Updates fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for Kubernetes Pods, Readiness Probes & Zero-Downtime Rolling Updates.

## Course Navigation
- **Prerequisites:** [`docker/01-multi-stage-dockerfiles`](../../docker/01-multi-stage-dockerfiles/README.md)
- **Next Lesson:** [`devops-cicd/01-github-actions-pipelines-supply-chain`](../../devops-cicd/01-github-actions-pipelines-supply-chain/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
