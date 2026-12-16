# Git Merge vs Rebase, Cherry-Pick & Reflog Disaster Rescue — Full Instructor Narration & Production Script

- **Lesson ID:** `git-01-rebase-vs-merge-conflict-recovery`
- **Academy Category #18:** DevOps, CI/CD and platform engineering (YouTube Category: `Education` / `27`)
- **Level:** Level 1-3 (Beginner)
- **Prerequisites:** java/01-hello-java

## Long Tutorial Spoken Script

### 00:00 Why Developers Panic After Rebase & git reset --hard
Every developer hits two terrifying Git moments in their career: either rebasing a branch spirals into a mess of confusing conflicts everyone warns not to force-push—or an accidental git reset dash dash hard WIPES yesterday's entire un-pushed feature commit right off git log! Today we remove all Git mystery by automating a real isolated Git repository in Python—watching how rebase builds clean linear history, why the Golden Rule of Rebasing protects teams, how force-with-lease beats bare force push, and how git reflog rescues lost commits in five seconds!

### 00:55 Merge Commits vs Rebase Replay Architecture
Picture what happens when you branch feat login off main, commit changes, and meanwhile a teammate lands a hotfix onto main! Choosing git merge ties both histories together with a new two-parent merge commit—preserving exact original timestamps while stacking merge diamonds across active teams. Choosing git rebase lifts your feat login commits cleanly off the old base and replays them one by one atop main's latest hotfix—creating fresh commit hashes in a crystal-clear straight line.

### 01:55 Automating a Real Local Git Repo in Python
Look at simulate_merge_rebase_and_reflog inside git_workflow_sim.py lines sixteen through thirty-six! Inside a safe TemporaryDirectory, our script initializes a real Git repository on main with commit init main, creates branch feat login adding login.txt, switches back to main to commit hotfix.txt—simulating two teammates editing concurrently—and prepares a realistic diverge state we can inspect reproducibly on every test run.

### 02:55 Running git rebase main & Watching Linear History Form
Check lines thirty-five and thirty-six of git_workflow_sim.py: checking out feat login and calling git rebase main replays add login squarely on top of hotfix on main! Notice the output of git log dash dash oneline: add login sits cleanly above hotfix on main above init main—zero noisy merge commits cluttering pull requests or breaking git bisect later! Each commit stays small, focused, and easy to revert.

### 03:50 How git reflog Saves Commits Erased by reset --hard
Now watch disaster strike on lines thirty-eight through forty-three—and watch Git rescue it instantly! First we record HEAD commit SHA bad_before_reset, then deliberately run git reset dash dash hard HEAD~1, wiping add login completely off git log! Is your code destroyed forever? NO! Git keeps a private local safety journal called reflog recording every movement of HEAD for roughly thirty days. Running git reflog reads back the exact lost SHA and git reset dash dash hard restores every byte cleanly!

### 04:50 The Golden Rule of Rebasing (Never Rebase Shared Branches!)
Wait—if rebase produces such clean logs, why do teams forbid rebasing main or shared team branches? Because rebasing assigns brand-new commit hashes! If three teammates already pulled commit A and you rebase main into commit A prime and force-push, everyone's local Git diverges into duplicate commits and broken histories! Keep one ironclad Golden Rule: rebase ONLY local or personal feature branches before merging—never rewrite commits others already pulled! And push rebased feature branches using dash dash force-with-lease instead of blind dash dash force.

### 05:50 Surgical Fixes With git cherry-pick & git rebase --abort
Two more everyday tools remove fear during hectic releases. Suppose one critical bugfix commit landed on main today while production runs yesterday's release tag—instead of merging half-finished features, git cherry-pick followed by that commit SHA copies JUST that single commit cleanly onto your hotfix branch! And if an interactive rebase mid-flight hits ugly tangles you want out of, run git rebase dash dash abort anytime to snap cleanly back to how your branch looked before starting!

### 06:45 Verifying Rebase & Reflog Recovery With Unit Tests
Look at test_git_workflow_sim.py running our real subprocess Git assertions in milliseconds. It runs simulate_merge_rebase_and_reflog, confirms add login and hotfix on main share clean linear history, verifies the lost commit hash recovered via reflog equals bad_before_reset byte for byte, and checks add login returned safely inside after_rescue_log. Testing CLI workflows cleanly in temp dirs beats guessing!

### 07:35 Decision Matrix: Merge vs Squash vs Rebase
Which PR strategy should your team standardize? Use Rebase and fast-forward or Squash-merge when merging noisy 20-commit feature branches (fixes, typos, debug logs) cleanly into one atomic PR commit on main so main history stays pristine and revertible! Use a true Merge commit when integrating major release branches where preserving the branch boundary matters!

### 08:00 Cleaning Messy WIP Commits With Interactive Rebase (-i)
Ever finish a complex feature across twelve small commits named try fix, typo, debug log, and oops forgot test—and want a spotless three-commit review before opening your pull request? Run git rebase dash i HEAD tilde four! Interactive rebase opens your editor letting you pick clean commits, reword unclear messages cleanly, squash noise into its parent commit, or drop dead experiments altogether—leaving fellow code reviewers crisp logical commits instead of noisy savepoints.

### 08:50 Hunting Hidden Bugs in Seconds With git bisect & Clean History
Here is the massive practical payoff of clean linear rebased or squashed commits: fast root-cause debugging with git bisect! When a subtle performance regression slips into main across two hundred commits over three weeks, git bisect executes binary search across commit history—checking just seven or eight clean checkpoints automatically using your unit test script to pinpoint the exact single commit that broke production! Broken half-finished WIP commits break automated bisecting completely.

### 09:40 Top Git Workflow Interview Questions
Let's wrap up with three everyday Git interview questions! Question one: what does git reset dash dash soft versus mixed versus hard change? Soft keeps both staged index and working files untouched, mixed resets staging index while preserving edits, and hard discards working edits completely! Question two: why doesn't reflog rescue brand-new uncommitted files wiped by hard reset? Because reflog only logs committed snapshots reaching HEAD! Question three: when should merge beat rebase? When recording exact non-linear release merges cleanly.

### 08:25 Hands-On Practice Challenge & Git Checklist
Try extending git_workflow_sim.py yourself: create a third commit on feat login before rebasing, use git cherry-pick onto a release-v1 branch extracting just that single commit, and assert its presence in test_git_workflow_sim.py! Remember: rebase personal branches with --force-with-lease, abort stuck rebases cleanly with --abort, and keep git reflog in your back pocket whenever reset --hard strikes!

> **Module Closing:** You have completed this module. Explore the course playlist for more examples, advanced techniques and new features. New lessons are added as they become available.

## Standalone Shorts Scripts

### Short 1: How git reflog Saves Lost Commits After reset --hard!
**Hook:** Accidentally wiped your commits with git reset --hard? Don't panic!
Ran git reset dash dash hard and watched hours of committed work vanish from git log? Relax—Git keeps a hidden safety journal called reflog! Run git reflog, grab the commit SHA right before the reset, and run git reset dash dash hard with that SHA—every single line comes right back!

### Short 2: Git Merge vs Rebase Explained Visually in 35 Seconds
**Hook:** Still confused when to use git merge vs git rebase?
Quick mental model for Git merge vs rebase: merge joins two branch timelines together with a new diamond merge commit, keeping noisy history exact. Rebase lifts your feature commits up and replays them cleanly atop latest main—giving a crystal-clear straight line with zero clutter!

### Short 3: Never Run git push --force (Use --force-with-lease Instead!)
**Hook:** Blind --force pushes silently wipe your teammate's commits!
After rebasing your feature branch, never blindly run git push dash dash force! If a colleague pushed a fix to that same branch two minutes earlier, dash dash force erases their work completely! Always use dash dash force-with-lease—it aborts safely if the remote changed unexpectedly!

### Short 4: The Golden Rule of Git Rebasing (Interview Question!)
**Hook:** Why must you NEVER rebase a shared branch like main?
Senior Git interview question: why never rebase main or shared team branches? Because rebase rewrites brand-new SHA commit hashes! Everyone else still holds the old hashes locally, forcing duplicate commits and nasty merge loops across the whole team! Rebase ONLY private local feature branches!

### Short 5: Port 1 Hotfix Without Unfinished Code: git cherry-pick
**Hook:** Need ONE fix from main on your release branch cleanly?
Production needs one urgent bugfix committed on main—without pulling twenty unrelated unfinished commits? Use git cherry-pick followed by that exact commit hash! Git copies ONLY that single fix neatly onto your release branch in seconds!

### Short 6: Panic Undo Mid-Rebase Conflict: git rebase --abort
**Hook:** Got trapped inside 10 ugly Git rebase conflicts?
Ever start a git rebase and hit five scary conflicts wishing you hadn't touched anything? One command escapes instantly with zero damage: git rebase dash dash abort! It resets your working tree and branch straight back to the exact clean state before rebase began!

### Short 7: Why Git Squash & Merge Keeps Main Repo History Clean
**Hook:** Stop polluting main branch with 18 'fix typo' commits!
Work on a PR often leaves eighteen commits named WIP, fix typo, debug log! Selecting Squash and Merge on GitHub collapses all eighteen noisy drafts cleanly into ONE atomic pull-request commit on main—making git blame and future reverts effortless!

### Short 8: Important Catch: Why git reflog Won't Save Uncommitted Files
**Hook:** Know what git reset --hard destroys FOREVER vs what reflog saves!
Crucial Git distinction before resetting hard! If work was committed locally first, git reflog saves it cleanly for 30 days! Yet unstaged, uncommitted edits wiped by git reset dash dash hard were never snapshotted—run git stash dash u first before resetting!


## Student Study Checklist & Quick Review
- **Before Starting:** Review prerequisites in `storyboard.json` and read Chapter 1 for everyday analogies.
- **After Watching:** Run the included unit tests cleanly in your terminal and summarize the 3 main takeaways in your own words.
- *You have completed this module. Explore the course playlist for more practical examples and new lessons.*

## Source Code Walkthrough (`git_workflow_sim.py`)
```python
"""Real automated Git lab comparing merge vs rebase and reflog recovery in a temporary repo."""
from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path


def run_git(repo: Path, *args: str) -> str:
    proc = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True)
    return proc.stdout.strip()


def simulate_merge_rebase_and_reflog() -> dict[str, str]:
    with tempfile.TemporaryDirectory(prefix="ttm_git_lab_") as tmp:
        repo = Path(tmp) / "demo"
        repo.mkdir()
        run_git(repo, "init", "-b", "main")
        run_git(repo, "config", "user.name", "TechThrillMatrix")
        run_git(repo, "config", "user.email", "tutorials@techthrillmatrix.example")

        (repo / "app.txt").write_text("v1\n", encoding="utf-8")
        run_git(repo, "add", "app.txt")
        run_git(repo, "commit", "-m", "init main")

        run_git(repo, "checkout", "-b", "feat/login")
        (repo / "login.txt").write_text("login ready\n", encoding="utf-8")
        run_git(repo, "add", "login.txt")
        run_git(repo, "commit", "-m", "add login")

        run_git(repo, "checkout", "main")
        (repo / "hotfix.txt").write_text("hotfix\n", encoding="utf-8")
        run_git(repo, "add", "hotfix.txt")
        run_git(repo, "commit", "-m", "hotfix on main")

        run_git(repo, "checkout", "feat/login")
        run_git(repo, "rebase", "main")
        linear_log = run_git(repo, "log", "--oneline")

        bad_before_reset = run_git(repo, "rev-parse", "HEAD")
        run_git(repo, "reset", "--hard", "HEAD~1")
        recovered_sha = run_git(repo, "reflog", "-n", "2", "--format=%H").splitlines()[1]
        run_git(repo, "reset", "--hard", recovered_sha)
        after_rescue_log = run_git(repo, "log", "--oneline")
        return {
            "linear_log": linear_log,
            "lost_commit": bad_before_reset,
            "recovered_commit": recovered_sha,
            "after_rescue_log": after_rescue_log,
        }


if __name__ == "__main__":
    out = simulate_merge_rebase_and_reflog()
    print("LINEAR REBASE LOG:\n" + out["linear_log"])
    print("REFLOG RESCUED:", out["lost_commit"] == out["recovered_commit"])
```

**Line-by-Line Explanation:**
- **Line 9 (`run_git`):** Defines the core reusable function for this practical lab.
- **Line 10 (`proc`):** Sets up the structured data or rule configuration used by the demo.
- **Line 11 (`return proc.stdout.strip()`):** Returns the verified result so both callers and automated tests can check it.
- **Line 14 (`simulate_merge_rebase_and_reflog`):** Defines the core reusable function for this practical lab.
- **Line 15 (`with tempfile.TemporaryDirectory(prefix`):** Sets up the structured data or rule configuration used by the demo.
- **Line 16 (`repo`):** Sets up the structured data or rule configuration used by the demo.
