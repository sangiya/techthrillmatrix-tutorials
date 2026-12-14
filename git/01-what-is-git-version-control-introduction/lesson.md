# What is Git? Save the first version of a school report

## 1. Overview and learning outcomes

Imagine working on a school report over a week. On Monday, you draft it. On Tuesday, you change the opening. On Wednesday, you want to compare the two openings. Names such as report-final and report-final-again make it hard to find the version you need.

Git keeps a history of the versions you choose to save. After this lesson, you can explain the difference between editing, staging and committing, and you can find your first commit in history.

## 2. Think of a named save point

A commit is like a game save you name yourself. You can look back at the project files as they were at that point. Git has a staging area where you choose the changes to include in the next save.

## 3. The first chapter in three steps

| Step | What you do | What you can see |
| --- | --- | --- |
| Edit | Write a sentence in report.txt | The current file contains your draft |
| Stage | Run git add report.txt | Git has selected the current contents for the next commit |
| Commit | Run git commit -m "Save first draft" | The project history contains a checkpoint with that message |

Git records the version you staged. If you edit the report again after staging, run git status to see what is staged and what has changed since then.

## 4. Glossary

- **Repository.** A project together with the Git history used to manage it.
- **Working files.** The files you open and edit.
- **Staging area.** The set of changes you have selected for the next commit.
- **Commit.** A saved snapshot with a message and a place in the repository history.
- **Branch.** A named line of work. Chapter 2 shows what happens when two lines of work come together.

## 5. Common mistakes and fixes

Read git status and review staged changes before every commit. Keep credentials out of practice files. An ignore rule applies to untracked files. If a credential has already been committed, treat it as exposed and replace it. [Git ignore documentation](https://git-scm.com/docs/gitignore)

## 6. Reference commands

| Command | What it tells Git to do |
| --- | --- |
| git init | Create a repository in the current folder |
| git status | Show staged and unstaged changes |
| git add report.txt | Stage the current version of the report |
| git diff --cached --name-status | List staged files and the kind of change |
| git log -1 --format=%s | Print the subject of the newest commit |

## 7. Guided lab and checked outputs

Run python intro_lab.py from this lesson folder with Git and Python installed. The example creates a temporary repository, writes a report, stages it and saves the first draft. The automated check verifies the staged entry as an addition for report.txt and the newest commit subject as **Save first draft**.

Run python -m unittest -v test_intro_lab to verify both cases. Then repeat the three steps in an empty practice folder of your own. Inspect the staging list before the commit and the history after it.

## 8. Check your understanding

- You edit the report after git add. Which version will git commit save? It saves the version you staged.
- What is the difference between git status and git log? Status describes your current work. Log shows earlier commits.
- **Practice.** Add a second sentence and commit it with a message that describes the change. Explain why you now see two checkpoints.

Continue to [Chapter 2](../02-rebase-vs-merge-conflict-recovery/README.md) after you can explain staging and commits in your own words. [Official Git tutorial](https://git-scm.com/docs/gittutorial)
