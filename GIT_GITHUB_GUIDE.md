# Session 6 — Git & GitHub Cheat Sheet

A companion to the Streamlit apps in this folder. Follow it top-to-bottom
the first time; after that, only the **"Ongoing Workflow"** section matters.

---

## Why version control?

Instead of `project_final_v2_ACTUALLY_final.py`, Git remembers **every
snapshot** of your project. Each snapshot is a **commit** — like a save
point in a video game. You can go back to any of them, see exactly what
changed and when, and let multiple people work without overwriting each
other.

- **Git** = the tool on your computer that tracks changes.
- **GitHub** = a website that stores your Git repositories online.

They're different things that are used together.

---

## One-time setup (do this once per computer)

```bash
git --version                                   # check Git is installed
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"   # use your GitHub email
```

---

## The three states of a file

| State | Meaning |
|-------|---------|
| **Working directory** | You edited it, but Git doesn't know yet. |
| **Staging area** | You marked it "ready for the next commit" (`git add`). |
| **Committed** | Saved as a snapshot in history (`git commit`). |

Two steps (add → commit) let you choose *which* changes go into a commit.

---

## The core workflow

```bash
git status                       # see what changed
git add .                        # stage everything (the . means "all files")
git commit -m "Describe what you changed"
```

Full first-time example inside a project folder:

```bash
cd path/to/session6              # go into the project
git init                         # start tracking this folder (creates hidden .git)
git status                       # shows files as "Untracked"
git add .                        # stage them all
git commit -m "Initial commit: Streamlit session 6 apps"
```

Make more changes later? Repeat:

```bash
git add .
git commit -m "Add input validation to report card"
```

---

## Viewing history

```bash
git log             # full history with author, date, message
git log --oneline   # compact one-line-per-commit view
```

---

## Push to GitHub (first time)

1. On **github.com**, click **New** repository. Name it e.g. `streamlit-session6`.
2. Make it **public**. Do **NOT** add a README/.gitignore/license
   (we already have a local project).
3. Connect your local repo and push:

```bash
git remote add origin https://github.com/YOURNAME/streamlit-session6.git
git branch -M main               # rename branch to "main" if it's "master"
git push -u origin main          # -u remembers this so future pushes are just "git push"
```

**Authentication:** when asked for a password, use a **Personal Access
Token**, not your real password.
GitHub → Settings → Developer settings → Personal access tokens →
Tokens (classic) → Generate new token → check the **repo** scope → copy it
immediately (you won't see it again) → paste it as the password.

---

## Ongoing workflow (your daily 3 commands)

```bash
git add .
git commit -m "Description of changes"
git push
```

Run these at the end of every coding session. Code always backed up.

---

## Writing good commit messages

Convention: present tense, completing *"If applied, this commit will..."*

| Bad | Good |
|-----|------|
| `stuff` | `Add BMI category logic` |
| `fixed it` | `Fix crash when height is zero` |
| `changes` | `Improve sidebar layout for mobile` |

---

## Cloning (download a project from GitHub)

```bash
git clone https://github.com/someuser/some-repo.git
```

Creates a folder with the project and its full history.
