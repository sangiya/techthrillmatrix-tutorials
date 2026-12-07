# Git Merge vs Rebase, Cherry-Pick & Reflog Disaster Rescue

**Channel:** https://www.youtube.com/@TechThrillMatrix  
**Academy Category #18:** DevOps, CI/CD and platform engineering | **YouTube Category:** Education (`27`)  
**Level:** Level 1-3 (Beginner) | **Prerequisites:** [`java/01-hello-java`](../../java/01-hello-java/README.md)

## Learning Objectives
- Compare Merge diamond graphs vs linear Rebase commits
- Rescue erased commits safely using git reflog SHAs
- Golden Rule of Rebasing + safe --force-with-lease

## Everyday Intuition (Level 0-2 Beginner Entry)
Every developer hits two terrifying Git moments in their career: either rebasing a branch spirals into a mess of confusing conflicts everyone warns not to force-push—or an accidental git reset dash dash hard WIPES yesterday's entire un-pushed feature commit right off git log! Today we remove all Git mystery by automating a real isolated Git repository in Python—watching how rebase builds clean linear history, why the Golden Rule of Rebasing protects teams, how force-with-lease beats bare force push, and how git reflog rescues lost commits in five seconds!

## Internal Architecture & Flow (Level 3-4)
- **Diverged Branches**: feat/login vs main hotfix
- **git merge main**: Adds 2-Parent Merge Node
- **git rebase main**: Replays Clean Linear Stack
- **git cherry-pick SHA**: Port 1 Hotfix Commit Only
- **git rebase --abort**: Instant Undo Mid-Conflict
- **git reflog**: 30-Day Local Recovery Log
- **200 Commits Since Tag**: Unknown Regression
- **git bisect run pytest**: Binary Search (~8 Checks)
- **Exact Culprit Found**: Clean Atomic Diff Reverted

## When to Use vs. When to Avoid (Trade-off Matrix)
| Strategy | Best Use Case | Avoid When |
| --- | --- | --- |
| Rebase (Private Branch) | Syncing personal feature atop latest main | Public shared branches already pulled by others |
| Squash & Merge PR | Clean 1-commit-per-PR main log | Multi-author long-lived branches needing commit split |
| Merge Commit (--no-ff) | Release branch tracking & audit trails | Tiny 2-line fixups adding graph clutter |

## Runnable Source Files & Verification Command
- **Source & Tests:** `git_workflow_sim.py`, `test_git_workflow_sim.py`
```bash
python -m unittest discover -s . -p "test_*.py" -v
```

### Observed Output Snapshot
```text
$ python git_workflow_sim.py
LINEAR REBASE LOG:
add login
hotfix on main
init main
```

## Common Mistakes & Production Fix
### Safe Force Pushing After Feature Rebase
**Problematic Pattern:**
```text
git rebase main  # on shared branch
git push --force  # Destroys others' pushed work!
```
**Production-Safe Pattern:**
```text
# Rebase ONLY personal branch:
git rebase main
git push --force-with-lease  # Fails safely if remote moved
```

## Practical Exercises & Worked Solutions
1. **Exercise 1 (Failure Reproduction):** Modify the test suite or simulate an edge case in `git_workflow_sim.py` to verify the unsafe baseline fails loudly.
   - *Worked Solution:* Re-run the isolated test command above and confirm the assertion catches the invalid state transition.
2. **Exercise 2 (Boundary Extension):** Add a new synthetic boundary test case inside `test_git_workflow_sim.py` validating your fix remains deterministic across retries.
   - *Worked Solution:* Follow the pattern verified in the existing test class and confirm 100% pass rate with zero shared state.

## Interview Questions & Worked Answers
1. **Q:** Why does the naive implementation fail in production, and how does Git Merge vs Rebase, Cherry-Pick & Reflog Disaster Rescue fix it?
   - **A:** Validate untrusted boundary data explicitly with aggregate errors and strict type guards (e.g., rejecting isinstance(True, int)) instead of trusting runtime type annotations.
2. **Q:** When should you choose an alternative approach instead of this pattern?
   - **A:** Evaluate complexity, operational overhead, latency/throughput limits, and team tooling before introducing extra infrastructure; keep simple tested boundaries unless requirements justify more.

## Key Takeaways
- Mastered practical tradeoffs and tested patterns for Git Merge vs Rebase, Cherry-Pick & Reflog Disaster Rescue.

## Course Navigation
- **Prerequisites:** [`java/01-hello-java`](../../java/01-hello-java/README.md)
- **Next Lesson:** [`linux-shell/01-processes-signals-pipes-debugging`](../../linux-shell/01-processes-signals-pipes-debugging/README.md)
- **Full Academy Index:** [Learning Roadmap](../../docs/LEARNING-ROADMAP.md)

> *You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.*

## Official References
- https://git-scm.com/docs/git-rebase
- https://git-scm.com/docs/git-reflog
