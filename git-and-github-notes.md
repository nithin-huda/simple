# Git & GitHub — The One-Shot Course for 1% Developers

> This is not a "list of commands" tutorial. This is how real developers actually use Git and GitHub every single day. By the end, you will understand **why** every tool exists, **which problem** it solves, and **exactly which 20 commands** carry 99.9% of real work. Everything else, you can look up when you need it (and you rarely will).

---

## How to Read These Notes

- Every section starts with the **problem** that existed, then the **tool** invented to solve it. If you understand the problem, you will never forget the command.
- Commands are shown for both **macOS/Linux** and **Windows**. Where they differ, both are given.
- The 🔥 marks the commands you will actually use in your career. The ⚠️ marks the ones that cause real-world accidents.
- At the end there is a **cheat sheet** and a **"what I actually used in my entire career" list**. Print it.

---

# PART 1 — THE WORLD BEFORE GIT (Why Any of This Exists)

## The Core Problem: "Save As Final v2 Final REAL final.docx"

Before version control, developers managed code history manually. This is what it looked like:

```
project_folder/
├── main.py
├── main_backup.py
├── main_backup_2.py
├── main_final.py
├── main_final_WORKING.py
├── main_final_DONT_DELETE.py
└── main_final_v3_shyam_edited.py
```

Three real problems with this:

1. **No history.** You delete 50 lines today. Next week you need them back. Gone forever.
2. **No collaboration.** Two people edit `main.py`. One emails the file. The other overwrites it. One person's work vanishes.
3. **No "why".** You see a weird line of code. Who wrote it? When? Why? No answer.

## The First Attempts (and why they weren't enough)

| Era | Tool | Model | The problem it still had |
|-----|------|-------|--------------------------|
| 1980s–90s | **Manual copies / RCS** | One file at a time, local | No teamwork, no project-wide history |
| 2000s | **CVS, SVN (Subversion)** | **Centralized** — one server holds history | If the server is down, nobody can commit. If it dies, history can be lost. Every action needs network. |
| 2005 → today | **Git** | **Distributed** — everyone has the full history | Fixed all of the above |

### Why Git was born (the real story)

Git was created in **2005 by Linus Torvalds** (the creator of Linux) in about **10 days**. The Linux kernel team had been using a commercial tool called BitKeeper for free. That free access was revoked. Thousands of developers across the world needed to collaborate on one massive codebase with no central server they all trusted.

So Linus built a tool with three non-negotiable goals:

1. **Distributed** — every developer has the *entire* history on their own machine. No single point of failure.
2. **Fast** — branching and committing must be instant, because he'd be doing it thousands of times.
3. **Data integrity** — it must be *impossible* to silently corrupt history. (This is why Git uses SHA hashes — every commit is cryptographically fingerprinted.)

> **The one line to remember:** Git is a *distributed version control system*. "Distributed" means your laptop has a complete, independent copy of the entire project history. You can commit, branch, and view history with your Wi-Fi off on a plane. That single design decision is why Git won.

---

# PART 2 — GIT vs GITHUB (The Question Everyone Gets Wrong)

This confuses almost everyone when they start. Here is the clean mental model:

| | **Git** | **GitHub** |
|---|---------|------------|
| What is it? | The **version control system** (the software/tool) | A **website/platform** that hosts Git repositories |
| Where does it run? | On your computer (local) | In the cloud (github.com) |
| Who made it? | Linus Torvalds, 2005 | A company (2008), now owned by **Microsoft** |
| Can you use one without the other? | Yes — Git works 100% offline, alone | GitHub needs Git underneath |
| Analogy | Git is the **engine** | GitHub is the **car dealership + garage + showroom** built around the engine |

### The simplest analogy that makes it click

- **Git** is like the ability to take photos and keep a photo album of your project's history. It lives in your camera (your laptop).
- **GitHub** is like **Google Photos / Instagram** — a place online to *store, share, and collaborate* on those albums with other people.

You can take photos with no internet (Git). But to share them with the world and let others comment, you upload to the cloud (GitHub).

### "So is GitHub just Git with a website?"

GitHub started as "Git + a nice website to host repos." But over 17 years, teams kept hitting new problems, and GitHub added a feature for each one:

| Problem teams hit | Feature GitHub added |
|-------------------|----------------------|
| "How do I propose a change for review before it goes live?" | **Pull Requests** |
| "How do we track bugs and tasks?" | **Issues** |
| "How do we automatically test every change?" | **GitHub Actions** (CI/CD) |
| "How do we know if a dependency has a security hole?" | **Dependabot** |
| "How do we scan code for secrets we accidentally committed?" | **Secret scanning / push protection** |
| "Can AI help me write code?" | **GitHub Copilot** |
| "Can AI do whole tasks for me?" | **Copilot agents / Agentic Workflows** (2026) |

**Key insight:** Git is small and stable. GitHub is a growing *platform* of features, each one built to solve a specific collaboration or automation problem. When you learn a GitHub feature, always ask "what problem is this for?" — that's how you know when to reach for it.

---

# PART 3 — GIT vs GITHUB vs GITLAB vs BITBUCKET (Do They Build Their Own Thing?)

A question students always ask: *"Bitbucket, GitLab — are they using Git internally, or did they build their own thing?"*

**Answer: They ALL use Git internally. The exact same Git.** Git is open source and free. Nobody rebuilt version control. What they built is the *platform around* Git — the website, the collaboration tools, the CI/CD, the permissions.

```
                    ┌─────────────────────────────────┐
                    │         GIT (the engine)         │
                    │  commits, branches, merges, SHAs │
                    │   open source, same everywhere   │
                    └─────────────────────────────────┘
                                    ▲
            ┌───────────────────────┼───────────────────────┐
            │                       │                       │
      ┌─────┴─────┐           ┌─────┴─────┐           ┌─────┴──────┐
      │  GitHub   │           │  GitLab   │           │ Bitbucket  │
      │ Microsoft │           │ GitLab Inc│           │ Atlassian  │
      └───────────┘           └───────────┘           └────────────┘
   Community, open-source,   All-in-one DevOps,     Tight Jira +
   Copilot, biggest          CI/CD + security,      Confluence
   ecosystem                 self-host friendly     integration
```

| Platform | Owner | Best for | Standout feature |
|----------|-------|----------|------------------|
| **GitHub** | Microsoft | Open source, biggest community, hiring familiarity, AI (Copilot) | Largest ecosystem, 400M+ repos |
| **GitLab** | GitLab Inc. | All-in-one DevOps, teams that want to self-host | Built-in CI/CD + security scanning in one UI |
| **Bitbucket** | Atlassian | Teams already living in Jira & Confluence | Deep Jira integration |
| **Azure DevOps** | Microsoft | Enterprises in the Microsoft stack | Tight Azure integration |

> **The career takeaway:** Learn **Git** deeply. It transfers everywhere. The *platform* (GitHub/GitLab/Bitbucket) is just a skin — the buttons are named differently (GitHub says "Pull Request," GitLab says "Merge Request," but it's the same thing). Because they all use plain Git underneath, **moving your code between them is trivial** — the commits and branches migrate perfectly.

---

# PART 4 — INSTALLING & FIRST-TIME SETUP (Mac & Windows)

## Install Git

**macOS:**
```bash
# Option 1: comes with Xcode Command Line Tools
xcode-select --install

# Option 2: Homebrew (recommended, gets latest version)
brew install git
```

**Windows:**
- Download **Git for Windows** from https://git-scm.com/download/win
- This installs **Git Bash** — a terminal that gives you the same Unix-style commands as Mac/Linux. **Use Git Bash, not CMD or PowerShell**, so every command in this course works identically for you.

**Verify (both):**
```bash
git --version
```

## The one-time identity setup (do this once per machine)

Every commit records *who* made it. Set this once:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

> ⚠️ Use the **same email that is on your GitHub account**, otherwise your commits won't link to your profile (no green squares on your contribution graph).

Set a few professional defaults:

```bash
git config --global init.defaultBranch main        # new repos start on 'main' not 'master'
git config --global pull.rebase false               # merge on pull (safe default for beginners)
git config --global core.editor "code --wait"       # use VS Code for commit messages
```

Check all your settings:
```bash
git config --list
```

---

# PART 5 — THE MENTAL MODEL: THE THREE (actually FOUR) AREAS

This is the single most important diagram in all of Git. If you understand this, 90% of Git stops being confusing.

```
   WORKING          STAGING AREA         LOCAL REPO            REMOTE (GitHub)
   DIRECTORY        (the "Index")        (.git folder)
   ───────          ────────────         ───────────            ──────────────
   your actual  ──▶  "I want THESE   ──▶  permanent        ──▶   the cloud copy
   files on         changes in my        snapshot in            everyone shares
   disk             next snapshot"        your history

      │  git add  ────────▶ │  git commit ──────▶ │  git push ──────────▶ │
      │                     │                     │                       │
      │  ◀── git restore ───│                     │  ◀──── git pull ──────│
```

| Area | What it is | How you got here |
|------|-----------|------------------|
| **Working Directory** | The files you see and edit in your folder right now | You just edited a file |
| **Staging Area (Index)** | A "shopping cart" — the exact changes you've selected for your next commit | `git add` |
| **Local Repository** | Your committed history, saved permanently in the hidden `.git` folder | `git commit` |
| **Remote (GitHub)** | The shared copy in the cloud | `git push` |

### Why the staging area exists (the part everyone questions)

Beginners ask: *"Why do I have to `git add` AND `git commit`? Why two steps?"*

Because in real work, you edit **many files at once** but those edits belong to **different logical changes**. The staging area lets you commit them separately and cleanly:

```
You edited:  login.py  (fixed a bug)
             navbar.css (unrelated styling tweak)
             README.md  (unrelated docs)

Bad:   git add .   →  one commit:  "fixed stuff"      ← useless history
Good:  git add login.py  →  commit "fix: login crash on empty password"
       git add navbar.css README.md → commit "chore: tidy navbar + docs"
```

The staging area is what lets you build **clean, meaningful, reviewable commits** instead of dumping everything into one messy snapshot. That's the professional habit.

---

# PART 6 — THE DAILY CORE LOOP (The 7 Commands You'll Use Forever)

This is 95% of your actual day. Memorize this loop.

```bash
git status                 # 🔥 What's changed? What's staged? Run this constantly.
git add <file>             # 🔥 Stage a specific file
git add .                  # 🔥 Stage everything changed in current folder
git commit -m "message"    # 🔥 Save a snapshot to local history
git push                   # 🔥 Upload your commits to GitHub
git pull                   # 🔥 Download others' commits from GitHub
git log --oneline          # 🔥 See history, compactly
```

### A realistic session, start to finish

```bash
# 1. See what you changed
git status

# 2. Review the actual line-by-line changes (do this before every commit!)
git diff

# 3. Stage the files you want in this snapshot
git add src/login.py

# 4. Commit with a clear message
git commit -m "fix: handle empty password without crashing"

# 5. Get any new work your teammates pushed (before you push)
git pull

# 6. Send your work up
git push
```

> 🔥 **Pro habit:** Run `git status` before and after almost everything. It's free, it's instant, and it tells you exactly where you are. New developers who get confused in Git are almost always developers who stopped reading `git status`.

---

# PART 7 — STARTING A PROJECT (Two Scenarios)

### Scenario A: Brand new project on your machine

```bash
mkdir my-project
cd my-project
git init                        # creates the hidden .git folder — now it's a Git repo
# ... create files ...
git add .
git commit -m "initial commit"
# Now connect it to a new empty GitHub repo you created on the website:
git remote add origin git@github.com:yourname/my-project.git
git branch -M main
git push -u origin main         # -u links your local 'main' to the remote 'main' (do this once)
```

After that first `git push -u`, you can just type `git push` and `git pull` forever.

### Scenario B: You already have a GitHub repo and want it on your machine

This is the most common thing you'll do when joining a team.

```bash
git clone git@github.com:company/their-project.git
cd their-project
# That's it. You now have the full project + its entire history.
```

> **`clone` vs `pull` — a common confusion:**
> - `git clone` = download a repo for the **first time** (you don't have it yet). You do this *once*.
> - `git pull` = **update** a repo you already have with new changes. You do this *all the time*.

---

# PART 8 — BRANCHES (The Superpower, Explained Simply)

## The problem branches solve

The `main` branch is your **stable, working code** — the version that's live or shippable. If you edit `main` directly to build a new feature, and it's half-broken, your whole project is now broken. And if a teammate needs to ship an urgent fix, they're stuck behind your mess.

**A branch is a safe, parallel copy where you can experiment and build without touching `main`.** When it's done and tested, you merge it back.

```
                    feature/login (your work-in-progress)
                   ●───●───●
                  /         \
main  ●───●───●──●───────────●───●     ← main stays stable the whole time
                             ↑
                        merged back in when done
```

## Branch commands

```bash
git branch                          # list all branches (* = where you are)
git branch feature/login            # create a branch
git switch feature/login            # 🔥 switch to it (modern command)
git switch -c feature/login         # 🔥 create AND switch in one step
git switch main                     # go back to main
git branch -d feature/login         # delete a branch (after it's merged)
```

> **Note on `checkout` vs `switch`:** You'll see older tutorials use `git checkout feature/login`. That still works. But `checkout` is overloaded (it does too many unrelated things), so modern Git split it into `git switch` (for branches) and `git restore` (for files). Learn `switch` — it's clearer and it's the current standard.

## Industry standard: how to NAME your branches

This matters more than beginners think. On a team, bad branch names cause chaos. The industry standard is **`type/short-description`**, lowercase, hyphen-separated:

| Prefix | For | Example |
|--------|-----|---------|
| `feature/` or `feat/` | A new feature | `feature/add-google-login` |
| `fix/` or `bugfix/` | A normal bug fix | `fix/cart-total-rounding` |
| `hotfix/` | An **urgent** production fix | `hotfix/payment-crash` |
| `release/` | Preparing a release | `release/v2.1.0` |
| `chore/` | Non-code tasks (deps, config) | `chore/update-dependencies` |
| `docs/` | Documentation only | `docs/api-readme` |
| `refactor/` | Restructuring, no behavior change | `refactor/auth-module` |

**Rules of good branch names (common sense that juniors miss):**
- Lowercase, use hyphens, no spaces (`feature/add-login`, never `Feature/Add Login`).
- Short but descriptive. Someone should read it and know what you're doing.
- If your team uses a ticketing system (Jira), include the ticket ID: `feature/PROJ-123-add-login`.
- `main`, `master`, and `develop` are **trunk branches** — they get NO prefix.

> **Modern note (2026):** AI coding tools now create their own branch prefixes automatically — you'll see `copilot/`, `cursor/`, `claude/`, `codex/`, and a generic `ai/`. If you let an AI agent make a change, it lands on a branch like `copilot/fix-header-bug`. Good to recognize when you see them.

---

# PART 9 — MERGING, AND THE `merge` vs `rebase` vs `pull` CONFUSION

This is where most people get stuck. Let's untangle it with the actual problems.

## `git merge` — combine two branches

Your `feature/login` is done. You want its work inside `main`:

```bash
git switch main            # go to the branch you want to merge INTO
git pull                   # make sure main is up to date first
git merge feature/login    # bring feature/login's changes into main
```

Merge creates a **merge commit** that ties the two histories together. Your history honestly shows "these two lines of work came together here."

## `git pull` — what it ACTUALLY is

Here's a secret that makes everything click: **`git pull` is just two commands in one.**

```
git pull   =   git fetch   +   git merge
               (download        (combine them into
                others' work)    your current branch)
```

- `git fetch` = "download the new commits from GitHub, but **don't** change my files yet. Just let me see what's new."
- `git merge` = "now actually combine those downloaded changes into my branch."
- `git pull` = do both at once (the convenient everyday command).

> ⚠️ Why pros sometimes `fetch` first instead of `pull`: `fetch` lets you *look* at what changed before you merge it in. `pull` merges immediately. When you're nervous about what teammates did, `git fetch` then `git log origin/main` to inspect, then merge.

## `git merge` vs `git rebase` — the big one

Both combine branches. The difference is **what your history looks like afterward.**

**MERGE** keeps the true, branching history (with a merge commit):
```
main     ●───●───────────●  ← merge commit
              \         /
feature        ●───●───●
```

**REBASE** rewrites your feature commits to sit on top of the latest main, making history a straight line:
```
main     ●───●───●───●'──●'──●'   ← looks like it was always linear
                     (your commits, replayed on top)
```

| | **Merge** | **Rebase** |
|---|-----------|------------|
| History | True, shows the branch | Clean, linear, "tidy" |
| Merge commits | Yes | No |
| Safe on shared branches? | ✅ Yes | ⚠️ **NO** — never rebase a branch others are using |
| When to use | Default. Bringing a feature into main | Updating *your own* feature branch with latest main, before a PR |

> **The golden rule of rebase:** *Never rebase commits that other people already have.* Rebase **rewrites history** (new commit IDs). If you rebase a shared branch, everyone else's copy breaks. Rule of thumb: rebase your **private, local, not-yet-pushed** work to keep it clean. Merge everything else.

**The one practical use of rebase you'll actually need:** keeping your feature branch current.
```bash
git switch feature/login
git fetch origin
git rebase origin/main      # replay my feature commits on top of the latest main
```
This keeps your PR clean and avoids ugly "merge main into feature" commits.

---

# PART 10 — MERGE CONFLICTS (The Thing Everyone Fears, Demystified)

## When do conflicts happen?

A conflict happens when **two people change the same lines of the same file**, and Git can't decide which version is right. It's not an error — it's Git being honest and asking you to choose.

> **Important:** Conflicts are NORMAL. Every professional deals with them weekly. They are not a sign you did something wrong.

## What a conflict looks like

When you merge or pull and there's a conflict, Git edits the file and puts markers in it:

```
<<<<<<< HEAD
total = price * 1.18      # YOUR version (the branch you're on)
=======
total = price * 1.20      # THEIR version (the branch coming in)
>>>>>>> feature/tax-update

```

- `<<<<<<< HEAD` → your current branch's version is above.
- `=======` → the divider.
- `>>>>>>> feature/tax-update` → the incoming branch's version is below.

## How to resolve it (the exact steps)

1. Open the file. **Delete the markers** (`<<<<<<<`, `=======`, `>>>>>>>`) and the versions you don't want. Keep the final, correct code.
2. ```bash
   git add <the-file>        # mark it as resolved
   git commit                # finish the merge (if you were merging)
   ```
   Or `git rebase --continue` if you were rebasing.

To bail out and start over:
```bash
git merge --abort          # cancel the merge, go back to before
git rebase --abort         # cancel the rebase
```

> 🔥 **Real-world tip:** Modern editors (VS Code, Cursor) show conflicts with clickable **"Accept Current / Accept Incoming / Accept Both"** buttons. You almost never edit markers by hand anymore. But you must understand what they mean so you choose correctly — don't just click "Accept Both" and hope.

## How to AVOID most conflicts (the pro habit)

- **Pull often.** `git pull` at the start of every day and before you push. The longer your branch drifts from `main`, the worse the conflict.
- **Keep branches short-lived.** A branch that lives for 3 days conflicts far less than one that lives 3 weeks.
- **Keep changes small and focused.** Big sprawling changes touch more files = more collisions.

---

# PART 11 — STASH (The Underrated Daily Lifesaver)

## The exact problem it solves

You're halfway through editing `login.py`. It's messy, not ready to commit. Suddenly your boss says *"drop everything, there's a critical bug on main, fix it now."*

You can't commit your half-done mess. You can't switch branches with dirty uncommitted changes (Git may block you). What do you do?

**`git stash`** = "put my current unfinished changes on a shelf, give me a clean working directory, and I'll grab them back later."

```bash
git stash                    # 🔥 shelf your changes; working dir is now clean
# ... now switch branches, fix the urgent bug, push it ...
git switch feature/login     # come back to your work
git stash pop                # 🔥 bring your shelved changes back and remove from shelf
```

More stash commands:
```bash
git stash list               # see everything you've shelved
git stash save "wip: login half done"   # stash with a label
git stash apply              # bring back changes but KEEP a copy on the shelf
git stash drop               # delete a stash
git stash clear              # delete ALL stashes
```

> **`pop` vs `apply`:** `pop` restores *and removes* from the shelf. `apply` restores but *leaves a copy* on the shelf (useful if you want the same changes on two branches).

> **In daily life:** You'll use stash a few times a week. It's the "I need to context-switch RIGHT NOW" button. Not glamorous, but constantly useful.

---

# PART 12 — CHERRY-PICK (Grab One Specific Commit)

## What "cherry-pick" literally means

Imagine a tree full of commits. **Cherry-picking** = reaching in and plucking **one specific commit** (one cherry) and applying it to your current branch — without taking the whole branch.

## The problem it solves

A teammate fixed a critical bug on their `feature/reports` branch. That whole branch isn't ready to merge — it has 20 other unfinished commits. But you need *just that one bug-fix commit* on `main` right now.

```bash
git log --oneline              # find the commit's ID (hash), e.g. 9f3c2a1
git switch main
git cherry-pick 9f3c2a1        # apply ONLY that commit to main
```

Common real uses:
- **Hotfixes:** pull one urgent fix into a release branch without the unfinished work around it.
- **"Oops, committed to the wrong branch":** cherry-pick it onto the right branch, then remove it from the wrong one.

> ⚠️ Use it sparingly. Cherry-picking the *same* fix into multiple branches creates duplicate commits (different IDs, same change), which can get confusing. It's a precision tool, not an everyday one.

---

# PART 13 — UNDOING THINGS (The Safety Net You'll Be Grateful For)

Everyone messes up. Here's how to recover from the common mistakes, from gentlest to most powerful.

| I want to... | Command | Danger |
|--------------|---------|--------|
| Unstage a file (keep my edits) | `git restore --staged <file>` | Safe |
| Throw away edits to a file (⚠️ unrecoverable) | `git restore <file>` | ⚠️ Loses work |
| Fix my last commit message | `git commit --amend` | Safe if not pushed |
| Add a forgotten file to the last commit | `git add file && git commit --amend --no-edit` | Safe if not pushed |
| Undo last commit, **keep** the changes staged | `git reset --soft HEAD~1` | Safe-ish |
| Undo last commit, keep changes unstaged | `git reset HEAD~1` | Safe-ish |
| Undo last commit, **destroy** the changes | `git reset --hard HEAD~1` | ⚠️⚠️ Destroys work |
| Undo a commit that's **already pushed/shared** | `git revert <hash>` | ✅ Safe for teams |

### `reset` vs `revert` — critical team distinction

- **`git revert`** creates a *new* commit that undoes an old one. History is preserved. **Safe to use on shared/pushed commits** because it doesn't rewrite history. **This is what you use on `main`.**
- **`git reset`** *moves history backward* — it rewrites it. **Only safe for your local, un-pushed commits.** Never `reset` something others already have.

> 🔥 **The ultimate undo:** `git reflog`. Git keeps a log of *everywhere* your HEAD has been, even "deleted" commits, for ~30 days. If you think you lost a commit forever, `git reflog` usually finds it. It has saved countless careers. Remember it exists.

---

# PART 14 — THE PULL REQUEST (PR) WORKFLOW: HOW REAL TEAMS SHIP CODE

This is the single most important *collaboration* concept, and it's a **GitHub feature, not a Git command.**

## The problem

On a team of 10, you cannot have everyone pushing straight to `main`. One bad push breaks everyone. You need a way to **propose** a change, have it **reviewed**, run **automated tests**, and only then merge it.

That's a **Pull Request (PR)** — "I'm requesting that you pull my branch into main. Please review it first."

> (GitLab calls this a **Merge Request**. Same exact thing, different name.)

## The full real-world flow (memorize this — it's your daily job)

```bash
# 1. Start fresh from the latest main
git switch main
git pull

# 2. Create your feature branch
git switch -c feature/add-search

# 3. Do your work: edit, add, commit (as many commits as you like)
git add .
git commit -m "feat: add search bar component"
git commit -m "feat: wire search to API"

# 4. Push your branch to GitHub
git push -u origin feature/add-search
```

5. **On GitHub.com**, click **"Compare & pull request."** Write a title and description (what & why). Click **Create pull request.**
6. **Automated checks run** (GitHub Actions — tests, linting). Teammates **review** and comment.
7. You address feedback: make more commits, `git push` again — the PR updates automatically.
8. Once approved and checks pass → click **Merge pull request.**
9. Delete the branch (GitHub offers a button). Locally:
   ```bash
   git switch main
   git pull
   git branch -d feature/add-search
   ```

## Scenario: many people working on the SAME feature branch

Sometimes two of you share one branch, `feature/checkout`. This is where discipline matters:

```bash
# ALWAYS pull before you start and before you push
git switch feature/checkout
git pull                        # get your teammate's latest work FIRST

# ... do your work, commit ...

git pull                        # pull AGAIN right before pushing (they may have pushed meanwhile)
git push
```

> 🔥 **The rule that prevents 90% of team pain:** *Pull before you push.* If you push without pulling first and someone else pushed in the meantime, Git rejects your push ("rejected — fetch first"). Just `git pull`, resolve any conflict, then `git push`.

---

# PART 15 — COMMIT MESSAGES: THE INDUSTRY STANDARD (Conventional Commits)

Your commit messages are read by future-you, your teammates, and increasingly by automated tools. The industry standard is **Conventional Commits**:

```
<type>(optional scope): <short description>
```

| Type | Meaning | Example |
|------|---------|---------|
| `feat` | A new feature | `feat: add password reset flow` |
| `fix` | A bug fix | `fix: prevent crash on empty cart` |
| `docs` | Documentation only | `docs: update API examples in README` |
| `refactor` | Code change, no behavior change | `refactor: extract auth into service` |
| `test` | Adding/fixing tests | `test: cover edge cases in parser` |
| `chore` | Maintenance, deps, config | `chore: bump dependencies` |
| `style` | Formatting, whitespace | `style: run prettier` |

**With scope:** `fix(auth): handle expired tokens`
**Breaking change:** `feat(api)!: rename user endpoint` (the `!` signals it breaks compatibility)

### Rules of a good commit message

- **Present tense, imperative mood:** "add login" not "added login" or "adds login." (Read it as "This commit will *add login*.")
- Keep the first line **under ~50 characters**. Add details in the body if needed.
- One commit = one logical change. Don't bundle a bug fix with a new feature.

**Why bother?** Because tools can read these messages to **auto-generate changelogs and version numbers** (`feat` → minor version bump, `fix` → patch bump). And because `git log --oneline` becomes a readable story of the project instead of 200 lines of "update" and "fix stuff."

---

# PART 16 — THE `.gitignore` FILE (Keep Junk Out of Git)

Some files should **never** go into Git: secrets, dependencies, build output, OS clutter. You list them in a `.gitignore` file at the repo root:

```gitignore
# Secrets — NEVER commit these
.env
*.key
credentials.json

# Dependencies (can be re-downloaded, huge, pointless to track)
node_modules/
venv/
__pycache__/
*.pyc

# Build output
dist/
build/

# OS / editor junk
.DS_Store          # macOS
Thumbs.db          # Windows
.vscode/
```

> ⚠️ **The #1 security mistake juniors make:** committing a `.env` file or an API key. Once it's pushed to GitHub, assume it's **compromised forever** (bots scan public repos within seconds). Add secrets to `.gitignore` *before* your first commit. GitHub's **push protection** will now try to block known secret formats — but don't rely on it. (If you do leak one: rotate/revoke the key immediately — removing it from history is not enough.)

---

# PART 17 — SIGNING IN & USING MULTIPLE GITHUB ACCOUNTS ON ONE MACHINE

## Creating an account & your first sign-in

1. Go to **github.com** → Sign up. Use a professional username (recruiters see it — `shyam-dev` beats `xX_coolguy_Xx`).
2. Verify your email. Turn on **2FA (two-factor authentication)** — GitHub now requires it for contributors.

## HTTPS vs SSH — how your machine proves it's you

When you `push`, GitHub must verify it's really you. Two ways:

| | **HTTPS** | **SSH** |
|---|-----------|---------|
| URL looks like | `https://github.com/user/repo.git` | `git@github.com:user/repo.git` |
| Auth method | Personal Access Token (PAT) — a password-like string | A key pair on your machine |
| Setup | Easier to start | A bit more setup, but **set-and-forget** |
| Recommended for | Quick start / occasional use | **Daily developers** |

> Note: GitHub **no longer accepts your account password** for Git operations over HTTPS. You must use a **Personal Access Token** (Settings → Developer settings → Personal access tokens) or SSH. For daily work, SSH is the smoother choice.

## Setting up SSH (the professional default)

```bash
# 1. Generate a key
ssh-keygen -t ed25519 -C "you@example.com"
# press Enter to accept default location, set a passphrase

# 2. Copy the PUBLIC key
# macOS:
pbcopy < ~/.ssh/id_ed25519.pub
# Windows (Git Bash):
cat ~/.ssh/id_ed25519.pub | clip

# 3. On GitHub.com → Settings → SSH and GPG keys → New SSH key → paste → Save

# 4. Test it
ssh -T git@github.com      # should say "Hi <username>! You've successfully authenticated"
```

## The real-world problem: TWO accounts on ONE machine (personal + work)

Almost every developer eventually has a **personal** GitHub and a **work** GitHub on the same laptop. If you don't set this up right, you get the classic bugs: work commits authored under your personal name, or `Permission denied` because Git used the wrong key.

> **Why you can't just reuse one key:** GitHub rejects an SSH key that's already registered on another account. **One key per account** — no way around it.

The clean, modern setup has **four small pieces**:

### Piece 1 — One SSH key per account
```bash
ssh-keygen -t ed25519 -C "personal@gmail.com" -f ~/.ssh/id_personal
ssh-keygen -t ed25519 -C "you@company.com"   -f ~/.ssh/id_work
```
Add each **public** key (`.pub`) to its matching GitHub account.

### Piece 2 — An SSH "host alias" per key (in `~/.ssh/config`)

Create/edit `~/.ssh/config`:
```sshconfig
# Personal account
Host github-personal
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_personal
    IdentitiesOnly yes

# Work account
Host github-work
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_work
    IdentitiesOnly yes
```
`github-personal` and `github-work` aren't real servers — they both point to `github.com`, but each carries a **different key**. `IdentitiesOnly yes` is **critical** — without it, SSH offers every key and may authenticate as the wrong account.

### Piece 3 — Use the right alias when you clone
```bash
# A personal repo:
git clone git@github-personal:yourname/personal-project.git

# A work repo:
git clone git@github-work:company/work-project.git
```
(Note we replaced `github.com` with our alias.)

### Piece 4 — Auto-switch your commit identity by folder (`includeIf`)

So personal commits are authored as "you personal" and work commits as "you work" — automatically, based on which folder the repo is in.

Keep repos in separate folders:
```
~/personal/   ← all personal repos here
~/work/       ← all work repos here
```

In your main `~/.gitconfig`:
```gitconfig
[includeIf "gitdir:~/personal/"]
    path = ~/.gitconfig-personal

[includeIf "gitdir:~/work/"]
    path = ~/.gitconfig-work
```

Create `~/.gitconfig-personal`:
```gitconfig
[user]
    name = Your Name
    email = personal@gmail.com
```

Create `~/.gitconfig-work`:
```gitconfig
[user]
    name = Your Name
    email = you@company.com
```

Now **verify** inside any repo:
```bash
git config user.email      # shows the right email based on the folder
```

> **That's the whole trick:** one key per account, one SSH alias per key, the right alias when you clone, and `includeIf` to auto-pick your identity by folder. Set it up once and Git silently does the right thing forever.

---

# PART 18 — GITHUB ACTIONS (Automation / CI/CD)

## The problem it solves

Every time someone pushes code, you want to **automatically**: run the tests, check the code style, maybe build the app, maybe deploy it. Doing this by hand every time is slow and people forget. **GitHub Actions** runs these tasks automatically on GitHub's servers whenever something happens in your repo (a push, a PR, a schedule).

This is **CI/CD**:
- **CI (Continuous Integration):** automatically test/build every change so bugs are caught *immediately*, not days later.
- **CD (Continuous Deployment):** automatically ship passing code to production.

## How it works (the mental model)

- You put a **workflow** file (YAML) in `.github/workflows/`.
- A workflow has **triggers** ("on push to main"), and **jobs** made of **steps**.
- When the trigger fires, GitHub spins up a fresh virtual machine ("runner"), runs your steps, and reports ✅ or ❌ right on your PR.

## A real, minimal example — run Python tests on every push

Create `.github/workflows/tests.yml`:
```yaml
name: Run Tests

on:
  push:
    branches: [ main ]
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4          # get the code
      - uses: actions/setup-python@v5      # install Python
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: pytest                         # run the tests
```

Now every push and every PR automatically runs your tests. If they fail, GitHub blocks the merge and shows a red ❌. This is the backbone of professional software — **no human has to remember to run the tests.**

## What you actually need to know as a learner

You don't need to *write* complex Actions early in your career. You need to:
1. **Recognize** the green ✅ / red ❌ checks on a PR and know they come from Actions.
2. **Read the logs** when a check fails (click the ❌ → see which step broke).
3. Know that `.github/workflows/*.yml` is where this lives.

Writing advanced pipelines comes later. Reading and understanding them is day-one knowledge.

---

# PART 19 — WHAT'S NEW IN GITHUB (2025–2026): THE AI SHIFT

GitHub in 2026 is rapidly becoming an **AI-assisted and increasingly agentic** platform. You should know these exist, because interviewers and teams now talk about them:

- **GitHub Copilot** — AI autocomplete and chat inside your editor. Standard tooling now; most teams use it.
- **Copilot coding agent / `copilot/` branches** — You can assign an **issue to Copilot** and it will open a PR with an attempted fix on its own `copilot/...` branch, which you then review like any human PR.
- **GitHub Agentic Workflows (public preview, 2026)** — Write automation in **plain-English Markdown**; GitHub compiles it into Actions YAML. Used for auto-triaging issues, analyzing CI failures, updating docs. Runs sandboxed, read-only by default, with safety checks on any output.
- **Dynamic workflows in Copilot CLI/app (2026)** — Code-defined, multi-agent orchestration (parallel steps, checkpoints, subagents) for complex repeatable tasks.
- **Agent sessions in VS Code (2026)** — Schedule recurring agent tasks, let an agent handle review feedback / failed checks / merge conflicts ("agent merge"), create PRs directly from an agent session.
- **Security built in** — **Dependabot** (flags vulnerable dependencies), **secret scanning + push protection** (blocks you from pushing an API key), **CodeQL** (scans code for vulnerabilities, free on public repos).

> **The honest career take:** AI writes more and more of the *code*. That makes understanding **Git, review, and systems** *more* valuable, not less — because someone has to review the AI's PR, resolve its conflicts, understand why a change is safe, and own the architecture. AI generates diffs. Engineers own history, correctness, and systems. That's the 1% skill.

---

# PART 20 — THE TRUTH ABOUT "ALL THE GIT COMMANDS"

Git has **hundreds** of commands and thousands of flags. The official reference is here: **https://git-scm.com/docs**

**You do not need to memorize them. Trying to is a waste of your time.**

Here is the honest reality from real careers: **the same ~20 commands do 99.9% of all work.** This is the complete list of what you actually use, day in and day out, for years:

```bash
# ── Setup (once) ──
git config --global user.name "..."
git config --global user.email "..."

# ── Start a project ──
git init
git clone <url>

# ── The daily loop (90% of everything) ──
git status
git add <file> / git add .
git commit -m "message"
git push
git pull
git log --oneline
git diff

# ── Branching (your daily collaboration) ──
git switch -c <branch>
git switch <branch>
git branch -d <branch>
git merge <branch>

# ── Occasional but important ──
git stash / git stash pop
git rebase <branch>
git cherry-pick <hash>
git revert <hash>
git reset --soft HEAD~1
git remote -v

# ── The "oh no" recovery ──
git reflog
```

That's it. **That's the whole job.** Everything else, you look up the one time in two years you need it. Depth in these 20 beats shallow knowledge of 200.

---

# APPENDIX A — MASTER CHEAT SHEET (Print This)

```bash
# IDENTITY (once per machine)
git config --global user.name "Name"
git config --global user.email "email"

# CREATE / GET A REPO
git init                          # new repo here
git clone <url>                   # copy an existing repo (first time only)

# DAILY LOOP
git status                        # what changed?
git diff                          # see the actual line changes
git add <file> | git add .        # stage changes
git commit -m "feat: ..."         # snapshot
git pull                          # get teammates' work (do BEFORE push)
git push                          # upload your work
git log --oneline --graph         # view history

# BRANCHES
git switch -c feature/x           # create + switch
git switch main                   # change branch
git branch                        # list
git branch -d feature/x           # delete (after merge)
git merge feature/x               # combine into current branch

# UPDATE YOUR BRANCH WITH MAIN
git fetch origin
git rebase origin/main            # (your own branch only)

# STASH (shelf unfinished work)
git stash                         # shelf it
git stash pop                     # bring it back

# CHERRY-PICK (one commit)
git cherry-pick <hash>

# UNDO
git restore <file>                # discard file edits (careful!)
git restore --staged <file>       # unstage
git commit --amend                # fix last commit
git reset --soft HEAD~1           # undo last commit, keep changes
git revert <hash>                 # safe undo for pushed commits
git reflog                        # find "lost" commits (lifesaver)

# REMOTES
git remote -v                     # list remotes
git remote add origin <url>       # connect to GitHub
```

---

# APPENDIX B — MAC vs WINDOWS COMMAND DIFFERENCES

**Great news: `git` commands are identical on every OS.** The differences are only in the surrounding *shell* commands.

| Task | macOS / Linux | Windows (Git Bash) | Windows (PowerShell) |
|------|---------------|--------------------|-----------------------|
| List files | `ls` | `ls` | `dir` or `ls` |
| Make folder | `mkdir x` | `mkdir x` | `mkdir x` |
| Change folder | `cd x` | `cd x` | `cd x` |
| Clear screen | `clear` | `clear` | `cls` |
| Copy SSH key | `pbcopy < ~/.ssh/id_ed25519.pub` | `cat ~/.ssh/id_ed25519.pub \| clip` | `Get-Content ~/.ssh/id_ed25519.pub \| clip` |
| Show file | `cat file` | `cat file` | `cat file` |
| Current path | `pwd` | `pwd` | `pwd` |

> 🔥 **Recommendation for Windows users:** Install **Git for Windows** and use **Git Bash** as your terminal. Then every single command in this course — Git *and* shell — works exactly as written for Mac/Linux. One less thing to think about.

---

# APPENDIX C — THE PROFESSIONAL MINDSET (Insights That Separate the 1%)

1. **Commit small and often.** A commit is a save point. Many small, meaningful commits beat one giant "did everything" commit. Future-you debugging at 2am will thank you.

2. **Write commit messages for a stranger.** The stranger is you, in six months, with no memory of today. "fix" tells that person nothing. "fix: prevent duplicate orders on double-click" is gold.

3. **`main` is sacred.** It should always be in a working, shippable state. Never experiment directly on it. Branch, test, PR, merge.

4. **Pull before you push. Pull before you start.** This single habit prevents the majority of conflicts and "rejected push" errors.

5. **Never force-push to a shared branch.** `git push --force` on `main` or a shared branch can erase other people's work. If you ever truly need force (on *your own* branch), use `git push --force-with-lease`, which refuses if someone else pushed.

6. **Your Git history is your professional reputation.** Clean branches, clear commits, and good PR descriptions are how teammates judge your craft. It's visible, permanent, and read by everyone — including interviewers who look at your GitHub.

7. **When lost, run `git status` and `git log --oneline`.** They tell you exactly where you are. 99% of "I'm stuck in Git" is "I didn't read what Git was telling me."

8. **Understand before you AI.** Copilot and agents will write commits and open PRs. You are the engineer who *reviews, understands, and owns* them. Never merge something you don't understand just because an AI wrote it.

---

> **You now know more practical Git than most developers with 3 years of experience.** Not because you memorized commands — because you understand the *problems* each tool solves. That's the difference between knowing Git and *using* Git like a professional.
