# CI/CD Pipelines, DAG Fan-Out & Supply-Chain Hardening

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #38:** CI/CD and release automation | **YouTube Category:** Science & Technology (`28`)  
**Level:** Level 3-5 (Intermediate) | **Prerequisites:** [`kubernetes/01-pods-deployments-probes`](../../kubernetes/01-pods-deployments-probes/README.md)

## Learning Objectives
- Topological Job Waves, Deterministic Caches & SHA-Pinned Actions

## Everyday Intuition (Level 0-2 Beginner Entry)
A slow twenty-minute serial CI workflow breaks team flow—and trusting mutable GitHub Action tags like at-v4 with write-all tokens turns a third-party supply-chain compromise into stolen cloud credentials! Today inside pipeline_gate.py, we build a topological parallel DAG wave scheduler, hash-deterministic dependency cache keys, artifact provenance signing, and a supply-chain policy auditor catching mutable action refs and over-privileged tokens automatically.

## Internal Architecture & Flow (Level 3-4)
- **Wave 1: Lint & Unit Tests**: Runs in parallel; contents:read only, zero deploy secrets
- **Deterministic Build Cache**: SHA256(lockfile) prevents stale cross-version caches
- **Wave 2: Artifact + Provenance**: Signs immutable SHA256 artifact digest with commit SHA
- **Wave 3: OIDC Cloud Deploy**: id-token:write scoped only to protected main deployments
- **Wave 1 (Parallel)**: lint + unit-test run together (indegree == 0)
- **Wave 2 (Fan-In)**: package runs after BOTH Wave 1 jobs succeed
- **Wave 3 (Release)**: deploy-prod verifies provenance + ships
- **Untrusted Fork PRs**: Run under pull_request with read-only token and zero prod secrets
- **Cache Key Salt**: Include runner OS + runtime + SHA256(lockfile) every time
- **Deployment Environments**: Gate prod OIDC deploy behind protected main branch + reviewers
- **Parallel Fan-Out**: Run lint + types + unit simultaneously
- **Lockfile Hash Cache**: Skip slow pip/npm downloads safely
- **Concurreny Cancel**: Cancel stale PR runs on new force-push
- **Persistent Runner Risk**: Cross-job /tmp files & stale credentials bleed across runs
- **Ephemeral Job Container**: Clean filesystem per run + wiped immediately after exit
- **CI Build Once**: Tags immutable @sha256 digest + SLSA receipt
- **Staging -> 5% Canary**: Tests identical byte-for-byte container
- **Auto-Rollback Gate**: Reverts traffic instantly if 5xx exceeds threshold

## When to Use vs. When to Avoid (Trade-off Matrix)
| Area | Legacy Risk | Hardened Standard |
| --- | --- | --- |
| Action References | uses: org/action@v4 (mutable) | 40-char commit SHA + # v4 comment |
| GITHUB_TOKEN | Default read-write-all everywhere | Global contents:read + minimal job scopes |
| Cloud Auth | Long-lived JSON/API keys in secrets | Ephemeral OIDC role federation per env |

## Runnable Source Files & Verification Command
- **Source & Tests:** `pipeline_gate.py`, `test_pipeline_gate.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python pipeline_gate.py
execution_waves: [['lint', 'unit-test'], ['package'], ['deploy-prod']]
```

## Common Mistakes & Production Fix
### Pin Full 40-Char Commit SHAs, Never Mutable Tags
**Problematic Pattern:**
```text
permissions: write-all
steps:
  - uses: actions/checkout@v4
```
**Production-Safe Pattern:**
```text
permissions:
  contents: read
steps:
  - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11 # v4
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `pipeline_gate.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_pipeline_gate.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does CI/CD Pipelines, DAG Fan-Out & Supply-Chain Hardening fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for CI/CD Pipelines, DAG Fan-Out & Supply-Chain Hardening.

## Course Navigation
- **Prerequisites:** [`kubernetes/01-pods-deployments-probes`](../../kubernetes/01-pods-deployments-probes/README.md)
- **Next Lesson:** [`cloud-aws/01-s3-iam-least-privilege-presigned`](../../cloud-aws/01-s3-iam-least-privilege-presigned/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions
- https://slsa.dev/spec/v1.0/
