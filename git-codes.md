let know about git-commands in this notes

Here is the complete list of Git commands, categorized by what they do (note: people often say "Git comments" when they mean **Git commands**, though if you meant **commit message conventions**, those are included at the bottom!).

---

### 1. Setup & Configuration

* `git config --global user.name "Name"` — Set your author name
* `git config --global user.email "email"` — Set your author email
* `git config --list` — View all active Git settings
* `git init` — Turn the current folder into a new Git repository
* `git clone <url>` — Download an existing remote repository to your computer

### 2. The Daily Workflow (Staging & Committing)

* `git status` — Check which files are modified, staged, or untracked
* `git add <file>` — Stage a specific file for the next commit
* `git add .` — Stage all modified and new files in the current directory
* `git add -p` — Interactively stage specific chunks of a file
* `git commit -m "message"` — Save staged changes as a permanent snapshot
* `git commit -am "message"` — Stage tracked files and commit in one step
* `git commit --amend` — Edit the last commit message or add forgotten staged files

### 3. Inspecting History & Changes

* `git log` — View the full commit history
* `git log --oneline` — View compact, one-line commit history
* `git log --oneline --graph --all` — View visual branch tree of all commits
* `git diff` — Show unstaged line-by-line changes
* `git diff --staged` — Show line-by-line changes currently in the staging area
* `git show <hash>` — View the metadata and changes of a specific commit
* `git blame <file>` — Show who last modified each line of a file and when

### 4. Branching & Merging

* `git branch` — List all local branches (`*` marks the current branch)
* `git branch -a` — List both local and remote branches
* `git branch <name>` — Create a new branch
* `git branch -d <name>` — Delete a merged branch (`-D` forces deletion)
* `git switch <name>` — Switch to an existing branch (modern alternative to `checkout`)
* `git switch -c <name>` — Create a new branch and switch to it immediately
* `git checkout <name>` — Legacy command to switch branches or inspect commits
* `git merge <branch>` — Merge another branch into your current branch
* `git merge --abort` — Cancel a merge in progress (useful during conflicts)
* `git rebase <branch>` — Re-apply your current branch's commits on top of another branch
* `git rebase -i HEAD~<n>` — Interactive rebase (squash, reorder, or edit the last `n` commits)
* `git cherry-pick <hash>` — Apply a single specific commit from another branch to your current branch

### 5. Remote Repositories (GitHub / GitLab / Bitbucket)

* `git remote -v` — List connected remote repositories and their URLs
* `git remote add origin <url>` — Connect your local repo to a remote repository
* `git fetch` — Download remote changes without merging them into your files
* `git pull` — Fetch remote changes and immediately merge them into your current branch
* `git pull --rebase` — Fetch remote changes and rebase your local commits on top
* `git push` — Upload local commits to the remote repository
* `git push -u origin <branch>` — Push a new branch and link it to the remote tracking branch
* `git push --force-with-lease` — Safely overwrite a remote branch (safer than `--force`)

### 6. Stashing (Temporary Shelving)

* `git stash` — Temporarily save uncommitted changes and clean your working directory
* `git stash push -m "label"` — Stash changes with a descriptive message
* `git stash list` — View all saved stashes
* `git stash pop` — Re-apply the most recent stash and delete it from the stash list
* `git stash apply` — Re-apply the most recent stash while keeping it in the stash list
* `git stash drop` — Delete a specific stash
* `git stash clear` — Delete all saved stashes

### 7. Undoing & Fixing Mistakes

* `git restore <file>` — Discard uncommitted edits in a file (cannot be undone)
* `git restore --staged <file>` — Unstage a file while keeping your edits
* `git reset --soft HEAD~1` — Undo the last commit, keeping changes staged
* `git reset HEAD~1` — Undo the last commit, keeping changes unstaged
* `git reset --hard HEAD~1` — Undo the last commit and permanently delete the changes
* `git revert <hash>` — Create a *new* commit that reverses an older commit (safe for shared branches)
* `git clean -fd` — Remove untracked files and folders from your working directory
* `git reflog` — View a chronological log of every action your `HEAD` has taken (used to recover lost commits)

### 8. Tags & Releases

* `git tag` — List all tags
* `git tag -a v1.0.0 -m "Release 1.0"` — Create an annotated version tag
* `git push origin --tags` — Push all local tags to the remote repository

---

### Bonus: Standard Git "Comments" (Commit Message Prefixes)

If you meant the standard tags used in commit messages (**Conventional Commits**), use these:

* `feat:` — A new feature
* `fix:` — A bug fix
* `docs:` — Documentation changes only
* `style:` — Formatting, missing semicolons, whitespace (no logic change)
* `refactor:` — Restructuring code without changing behavior
* `test:` — Adding or updating tests
* `chore:` — Maintenance tasks, dependency updates, build configs