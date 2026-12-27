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
