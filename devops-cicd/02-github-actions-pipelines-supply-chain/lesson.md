# CI/CD Pipelines, DAG Fan-Out & Supply-Chain Hardening — Full Instructor Narration & Production Script

- **Lesson ID:** `devops-cicd-01-github-actions-pipelines-supply-chain`
- **Academy Category #38:** CI/CD and release automation (YouTube Category: `Science & Technology` / `28`)
- **Level:** Level 3-5 (Intermediate)
- **Prerequisites:** kubernetes/02-pods-deployments-probes

## Long Tutorial Spoken Script

### 00:00 Why Slow, Unpinned CI Pipelines Leak Secrets & Stall Deploys
A slow twenty-minute serial CI workflow breaks team flow—and trusting mutable GitHub Action tags like at-v4 with write-all tokens turns a third-party supply-chain compromise into stolen cloud credentials! Today inside pipeline_gate.py, we build a topological parallel DAG wave scheduler, hash-deterministic dependency cache keys, artifact provenance signing, and a supply-chain policy auditor catching mutable action refs and over-privileged tokens automatically.

### 00:46 Anatomy of a Hardened Continuous Delivery Pipeline
Look at how mature DevOps pipelines separate fast feedback from privileged release credentials. Wave one runs lint and unit tests simultaneously on read-only tokens with zero deploy secrets. Wave two runs package builds only after wave one passes, computing deterministic artifact digests. Wave three deploys to production using short-lived OIDC federation tokens rather than long-lived static secrets, verifying SLSA-style provenance linking binary digest to exact commit SHA.

### 01:40 Turning Linear Steps Into Parallel Topological DAG Waves
Why run lint, type checks, and unit tests one after another when none depend on the others? Using Kahn's topological sort, every CI job with zero unmet needs enters Wave One simultaneously! Only downstream jobs like package and deploy-prod wait until their upstream parents finish cleanly. Plus if someone accidentally creates a circular dependency between two jobs, Kahn's visited-count check catches the DAG cycle BEFORE any runner spins up.

### 02:35 Implementing schedule_dag & Cycle Guard in Python
Look at schedule_dag inside pipeline_gate.py. We build an indegree table counting how many parent dependencies each job awaits, then group every zero-indegree job into the current sorted wave. As each wave finishes, we decrement child indegrees and promote ready jobs into next_ready. Running python pipeline_gate.py prints our exact parallel execution waves: lint and unit-test together in Wave One, package in Wave Two, and deploy-prod in Wave Three!

### 03:28 Why Mutable Action Tags Like @v4 Are a Supply-Chain Trap
Here is the single highest-impact CI security fix you can ship today. When a workflow writes uses actions/checkout at-v4 or at-main, Git tags are mutable pointers: anyone compromising that upstream action repo can force-push malicious code onto v4 and silently steal secrets during your next CI run! Pinning the exact immutable 40-character hexadecimal commit SHA ensures GitHub executes byte-for-byte reviewed code, and Dependabot can open tested PRs to bump SHAs safely.

### 04:22 Automating Policy Audits, Cache Keys & SLSA Provenance
Now examine audit_supply_chain, build_cache_key, and sign_artifact_provenance. Our policy gate flags both write-all GITHUB_TOKEN scopes and any action ref failing the strict 40-hex SHA regex. Meanwhile, build_cache_key hashes OS, runtime version, and exact lockfile SHA256 bytes—returning deps-ubuntu-24.04-py3.12-ebb38d2cac2bf663—so dependency bumps bust caches automatically. Finally, sign_artifact_provenance binds artifact SHA256 to commit SHA cleanly!

### 05:18 Avoiding Pull Request Target Token Leaks & Cache Poisoning
Two dangerous GitHub Actions pitfalls belong in every code review checklist. First, NEVER combine pull_request_target with checking out untrusted fork pull-request head code—because pull_request_target carries privileged repo write tokens and secrets! Second, isolate workflow cache keys by branch and lockfile hash so low-privilege PR branches cannot poison caches consumed later by protected release builds.

### 06:10 Testing Pipeline Policies & DAG Ordering Automatically
Let's inspect test_pipeline_gate.py so pipeline safety becomes repeatable code rather than wiki checklists. First, test_detects_mutable_tags_and_broad_permissions asserts both write-all tokens and mutable refs get flagged. Second, test_topological_parallel_waves_and_cycle_guard confirms lint and test parallelize before release and verifies cyclic graphs raise ValueError immediately. Third, test_deterministic_cache_key_and_provenance validates lockfile sensitivity and provenance stability across 3 tests!

### 07:02 CI/CD Authentication & Rollout Decision Matrix
Use this DevOps rollout matrix when hardening existing repos. Start by defaulting workflow permissions to contents read at the top of every YAML file, unlocking write scopes job-by-job only where needed. Replace static cloud access keys with OIDC federated roles scoped strictly to refs/heads/main. Pin third-party actions to 40-char commit SHAs with tag comments for readability, and generate immutable SHA256 build provenance before shipping containers.

### 07:55 Top DevOps & Supply-Chain Interview Questions
Prepare crisp answers to three classic CI/CD interview questions. Question one: why pin third-party actions by commit SHA instead of semantic version tags? Because Git tags can be moved stealthily if an upstream maintainer token leaks, whereas SHA digests are content-addressed! Question two: why prefer OIDC federation over stored AWS keys? Because zero long-lived cloud secrets sit inside GitHub secrets! Question three: how do you ensure CI caches never serve corrupted dependencies? Hash lockfiles strictly into cache keys.

### 08:42 Slashing CI Runner Minutes Without Sacrificing Safety
Notice how security and speed align cleanly! Splitting monolithic 18-minute jobs into parallel DAG waves cuts wall-clock feedback time under four minutes while keeping sensitive release steps isolated on minimal runner scopes. Add path filters so markdown-only edits skip heavy Docker builds, reuse deterministic lockfile caches safely, and attach fail-fast unit checks before heavy integration suites spin up.

### 08:52 Ephemeral Clean Runners vs Dirty Self-Hosted Build Pets
Think twice before pointing public or multi-repo CI workflows onto persistent long-lived self-hosted VMs! Persistent disk state leaks environment variables, leftover SSH keys, and poisoned Docker build caches from earlier branches straight into subsequent jobs! Always prefer ephemeral single-use runners—destroyed cleanly after ONE job finishes—or isolate self-hosted Kubernetes ARC runners tightly inside private subnets with short-lived per-job credentials.

### 09:18 Canary Deployments, Auto-Rollback & Artifact Promotion
Notice how real continuous delivery NEVER rebuilds source code per environment! Rebuilding staging then rebuilding prod means staging tests a different binary SHA than customers actually receive! Instead, build and sign ONE immutable OCI container digest once in CI, promote that exact digest from staging to a five-percent production canary, monitor 5xx error rates for five minutes, and trigger automated rollback on SLO breach.

### 09:42 Pre-Commit Secret Gates & Dependency Review in PRs
Never wait until post-merge audits to notice an API token or vulnerable transitive dependency sneaking inside a Friday pull request! Wire lightweight pre-merge secret scanning plus dependency-review checks right into Wave One parallel CI. Blocking accidentally committed tokens BEFORE merge saves full secret rotation fire-drills across AWS, Stripe, and GitHub tokens completely.

### 09:20 Hands-On DevOps Challenge & Release Checklist
Extend pipeline_gate.py in the tutorials repo as your next challenge: add critical-path duration estimation across parallel DAG waves so engineers immediately spot which single slow job bottlenecks total CI runtime, and cover it with a new test! Ship least-privilege tokens, SHA-pinned actions, lockfile-hashed caches, and provenance signatures—and subscribe to TechThrillMatrix for more DevOps and platform engineering labs.

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: Stop Writing uses: actions/checkout@v4 in GitHub Actions!
**Hook:** Mutable @v4 action tags can silently backdoor your CI secrets!
Think @v4 is locked? Git tags are mutable pointers! If an action maintainer account is phished, malicious code pushed to @v4 steals every secret in your next build! Always pin the immutable 40-char commit SHA with a readable # v4 comment.

### Short 2: Why Serial CI Pipelines Waste Half Your Engineering Day!
**Hook:** Running lint, types, and unit tests one by one in CI?
Lint doesn't depend on unit tests, and neither depends on build! Schedule independent CI steps in Wave 1 of a parallel topological DAG so all three run concurrently, cutting wall-clock feedback time 3x before fanning into packaging.

### Short 3: Lock Down GITHUB_TOKEN Before Your Next PR Merge!
**Hook:** Leaving default write-all permissions on CI jobs?
A CI test runner never needs write permissions across issues, packages, or contents! Put permissions: contents: read at the top of your workflow YAML, and grant narrow write or id-token scopes strictly to your isolated release job.

### Short 4: Why You Must Hash Your Lockfile Into CI Cache Keys!
**Hook:** Seeing weird old packages stick around inside CI builds?
Using a static cache key like python-deps serves stale libraries forever even after bumping requirements! Compute cache keys directly from OS, Python version, and SHA256 of your lockfile so every dependency edit automatically busts stale caches.

### Short 5: Use OIDC Instead of Copying Cloud Keys Into GitHub Secrets!
**Hook:** Still pasting static AWS or GCP secrets into repo settings?
Static cloud keys never expire on their own! Switch deploy jobs to OIDC federation with id-token: write so GitHub mints short-lived 15-minute STS tokens restricted exclusively to your repo and protected main branch.

### Short 6: Cancel Stale CI Runs Automatically on New Commits!
**Hook:** Paying CI minutes for outdated commits you just amended?
When you push a quick fix to an open PR, the previous CI run is already obsolete! Add a workflow concurrency group keyed by workflow and PR ref with cancel-in-progress: true—but keep it false on main deploys so releases never abort mid-flight.

### Short 7: Prove What Built Your Release Binary With SLSA Provenance!
**Hook:** How do you prove a container came from CI and not someone's laptop?
Before deploying any package to production, generate a cryptographic provenance digest tying the exact SHA256 artifact hash to its verified commit SHA and builder identity—rejecting unverified manual uploads automatically at deploy time.

### Short 8: The GitHub Actions Trigger That Can Leak Repo Secrets to Forks!
**Hook:** Watch out when mixing pull_request_target and actions/checkout!
Unlike pull_request, pull_request_target runs in the base repo context with secret access! Checking out untrusted fork head code inside pull_request_target lets a malicious PR script exfiltrate your secrets. Keep untrusted fork tests strictly isolated in plain pull_request!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`pipeline_gate.py`)
```python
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
```

**Line-by-Line Explanation:**
- **Line 12 (`SHA40_RE`):** Sets up the structured data or rule configuration used by the demo.
- **Line 15 (`@dataclass(frozen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 18 (`run_cmd: str`):** Sets up the structured data or rule configuration used by the demo.
- **Line 21 (`@dataclass(frozen`):** Sets up the structured data or rule configuration used by the demo.
- **Line 24 (`needs: tuple[str, ...]`):** Sets up the structured data or rule configuration used by the demo.
- **Line 25 (`permissions: dict[str, str]`):** Sets up the structured data or rule configuration used by the demo.
