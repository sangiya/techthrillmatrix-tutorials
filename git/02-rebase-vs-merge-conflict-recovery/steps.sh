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
