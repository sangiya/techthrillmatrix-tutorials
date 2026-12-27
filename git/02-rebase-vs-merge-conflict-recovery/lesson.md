# Git Merge and Rebase: Fix a Conflict

Bring two branches together in two ways, fix a merge conflict line by line, and find lost commits.

## What you will learn

- Bring two branches together with merge
- Make a straight history with rebase
- Fix a conflict
- Find lost work with reflog

## Setup

| Computer | Commands |
| --- | --- |
| Windows | `winget install -e --id Git.Git` |
| macOS | `brew install git` |
| Ubuntu | `sudo apt install git` |

Official pages: <https://git-scm.com/> and <https://git-scm.com/book>

## Theory

- **Commit**: a saved picture of your files.
- **Branch**: your own line of commits. Main does not change while you work there.
- **Merge**: joins two branches with a new commit. You see both lines in the history.
- **Rebase**: puts your commits on top of the other branch. The history is one straight line, and the commits get new numbers.
- **Fast-forward**: nothing new is on main, so main only moves up. No extra commit.
- **Conflict**: both branches changed the same line. You choose the right one.
- **Reflog**: a list of every step on your computer. Lost commits are here (normally for 30 days or more).

The rule: rebase only your own branch, never a branch that other people already use.

## Code

`steps.sh`

```bash
# All commands of the video, in order. Type them one by one.

git init -b main shop
cd shop

echo "Tea 2" > menu.txt
git add .
git commit -m "Add tea"

git switch -c coffee

echo "Coffee 3" > coffee.txt
git add .
git commit -m "Add coffee"

git switch main

echo "Open 9 to 5" > hours.txt
git add .
git commit -m "Add hours"

# way 1: merge
git merge --no-edit coffee
git log --oneline --graph

# go back, and way 2: rebase
git reset --hard HEAD~1
git switch coffee
git rebase main
git log --oneline --graph
git switch main
git merge coffee

# make a conflict
git switch -c price
echo "Tea 4" > menu.txt
git commit -am "Tea costs 4"

git switch main
echo "Tea 3" > menu.txt
git commit -am "Tea costs 3"

git merge price

# open menu.txt, keep only one line: Tea 4
echo "Tea 4" > menu.txt

git add menu.txt
git commit --no-edit

# or stop:
# git merge --abort

# lost and found
git reset --hard HEAD~1

git reflog -2
git reset --hard "HEAD@{1}"
```

These are the commands of the video, one after the other.

`demo.sh`

```bash
#!/usr/bin/env bash
# The whole lesson in one file. Run: bash demo.sh
set -e
cd "$(mktemp -d)"
git init -q -b main shop && cd shop
git config user.name "Ann" && git config user.email "ann@example.com"

echo "Tea 2" > menu.txt
git add . && git commit -qm "Add tea"

git switch -qc coffee                  # a new branch
echo "Coffee 3" > coffee.txt
git add . && git commit -qm "Add coffee"

git switch -q main                     # back to main
echo "Open 9 to 5" > hours.txt
git add . && git commit -qm "Add hours"

echo "--- merge"
git merge -q --no-edit coffee
git log --oneline --graph | cat
git show --no-patch --format="parents: %p" HEAD

echo "--- go back, then rebase"
git reset -q --hard HEAD~1             # main without the merge
git switch -q coffee
git rebase -q main
git log --oneline --graph | cat
git switch -q main && git merge coffee

echo "--- conflict"
git switch -qc price
echo "Tea 4" > menu.txt && git commit -qam "Tea costs 4"
git switch -q main
echo "Tea 3" > menu.txt && git commit -qam "Tea costs 3"
git merge price || true
cat menu.txt
git status --short
echo "Tea 4" > menu.txt                # choose the right line
git add menu.txt
git commit -q --no-edit
cat menu.txt

echo "--- lost and found"
git reset -q --hard HEAD~1             # oh no, the merge is gone
git reflog -3 | cat
git reset -q --hard "HEAD@{1}"         # one step back
cat menu.txt
```

`demo.sh` runs the whole lesson in a new, empty folder. Your commit numbers will be different.

`test_git.py`

```python
import subprocess
from pathlib import Path

DEMO = Path(__file__).with_name("demo.sh")
OUT = subprocess.run(["bash", str(DEMO)], text=True,
                     capture_output=True, check=True).stdout


def test_merge_has_two_parents():
    lines = OUT.splitlines()
    line = [x for x in lines if "parents:" in x][0]
    # the word, and two parents
    assert len(line.split()) == 3


def test_rebase_is_one_line():
    log = OUT.split("--- go back")[1].split("Updating")[0]
    assert "|" not in log                # no second lane
    assert log.index("Add coffee") < log.index("Add hours")


def test_conflict_and_reflog():
    assert "<<<<<<< HEAD" in OUT
    assert OUT.strip().endswith("Tea 4")
```

The tests run `demo.sh` and look at the output.

## Run it

```text
git init -b main shop
cd shop

echo "Tea 2" > menu.txt
git add .
git commit -m "Add tea"

git switch -c coffee

echo "Coffee 3" > coffee.txt
git add .
git commit -m "Add coffee"

git switch main

echo "Open 9 to 5" > hours.txt
git add .
git commit -m "Add hours"

# way 1: merge
git merge --no-edit coffee
git log --oneline --graph

# go back, and way 2: rebase
git reset --hard HEAD~1
git switch coffee
git rebase main
git log --oneline --graph
git switch main
git merge coffee

# make a conflict
git switch -c price
echo "Tea 4" > menu.txt
git commit -am "Tea costs 4"

git switch main
echo "Tea 3" > menu.txt
git commit -am "Tea costs 3"

git merge price

# the file menu.txt now
<<<<<<< HEAD
Tea 3
=======
Tea 4
>>>>>>> price

# menu.txt has only one line now:
# Tea 4

git add menu.txt
git commit --no-edit

# or stop:
# git merge --abort

# lost and found
git reset --hard HEAD~1

git reflog -2
git reset --hard "HEAD@{1}"

# answers
git switch -c cake
echo "Cake 5" > cake.txt; git add .; git commit -m "Add cake"
git switch main
git merge cake

git merge --abort

# setup
git --version
git config --global user.name "Ann"
git config --global user.email "ann@example.com"
```

## Test it

```text
# OUT is the output of demo.sh
python -m pytest -q
...
3 passed
```

## Common mistakes

- `git push --force` after a rebase can delete the work of others. Use `git push --force-with-lease`, and only on your own branch.
- Committing the marker lines `<<<<<<<`, `=======` and `>>>>>>>`. Check with `git diff --check` before the commit.
- `git reset --hard` also deletes changes that you did not commit. Reflog cannot bring those back.

## Practice

1. Make a branch with the name cake, and merge it.
2. Make a conflict, and fix it.
3. Start a merge, and stop it.

## Solutions

1. `git switch -c cake`, add `cake.txt`, commit, `git switch main`, `git merge cake`.

2. Change the same line on two branches and merge. Edit the file, then `git add menu.txt` and `git commit --no-edit`.

3. Make a conflict again and run `git merge --abort`. `git status` says that there is nothing to commit.

## Interview questions

**What is the difference between merge and rebase?**
Merge joins two lines with a new commit. Rebase puts your commits on top of the other branch and gives them new numbers.

**When should you not use rebase?**
On a shared branch. Rebase makes new commits, and the others still have the old ones.

**How do you get a lost commit back?**
Find it with `git reflog`, then `git reset --hard "HEAD@{1}"` or make a branch from its number.

## Next lesson

Linux: programs, signals and pipes.
