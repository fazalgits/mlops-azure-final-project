# Phase 3 — GitHub Repository Setup

## What This Phase Does

Puts your project on GitHub so you can use pull requests, branch protection, and GitHub Actions in later phases.

## Why It Exists

The assignment requires:

- CI on pull requests
- Deployment when code merges to `main`
- A protected `production` environment for trainer approval

None of that works without a GitHub remote repository.

## Files Involved

| File / item | Purpose |
| ----------- | ------- |
| `.gitignore` | Stops secrets and `.venv` from being pushed |
| `.env.example` | Template only — safe to commit |
| GitHub repo (online) | Stores your code remotely |
| Branch protection on `main` | Blocks direct unsafe merges later |

**Not created yet:** `.github/workflows/` — that is Phase 13 (CI).

## Prerequisites

- Phase 2 complete: Python 3.11 venv, validation passed, 2 pytest passed
- A [GitHub account](https://github.com)
- Git installed (check with `git --version`)

---

## Part A — Create the repository on GitHub

```text
Run in: GitHub website (browser)
```

1. Go to [https://github.com/new](https://github.com/new)
2. **Repository name:** `mlops-azure-final-project` (or your team name)
3. **Description:** `MLOps CI/CD pipeline on Azure — Iris classification`
4. Choose **Public** (easier for class/trainer review) or **Private** if your course requires it
5. **Do NOT** check “Add a README” — you already have one locally
6. **Do NOT** add `.gitignore` or license from GitHub — we already have `.gitignore`
7. Click **Create repository**

GitHub shows a page with setup commands — keep it open.

---

## Part B — First commit and push (local)

```text
Run in: Terminal in VS Code (with .venv activated optional — git does not need venv)
```

**Step 1 — Go to project folder**

```bash
cd ~/mlops-azure-final-project
```

**Step 2 — Confirm git works**

```bash
git --version
git status
```

**Step 3 — Configure git identity (only if you have never done this on this Mac)**

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

Use the same email as your GitHub account if possible.

**Step 4 — Stage files (never stage `.env` or `.venv`)**

```bash
git add .
git status
```

**Check before committing:**

- `.env` must **NOT** appear (only `.env.example` is OK)
- `.venv/` must **NOT** appear

**Step 5 — Create first commit**

```bash
git commit -m "$(cat <<'EOF'
Initial project setup: planning docs, Iris config, and Python 3.11 environment.

EOF
)"
```

**Step 6 — Rename branch to main (if needed)**

```bash
git branch -M main
```

**Step 7 — Connect to GitHub and push**

Replace `YOUR_USERNAME` with your GitHub username:

```bash
git remote add origin https://github.com/YOUR_USERNAME/mlops-azure-final-project.git
git push -u origin main
```

If GitHub asks you to log in:

- **HTTPS:** use a [Personal Access Token](https://github.com/settings/tokens) as the password (not your GitHub password)
- **SSH:** use `git@github.com:YOUR_USERNAME/mlops-azure-final-project.git` if you have SSH keys set up

**Expected:** push succeeds and files appear on GitHub in the browser.

---

## Part C — Branch protection on `main`

```text
Run in: GitHub website
```

1. Open your repo on GitHub
2. **Settings** → **Branches** → **Add branch ruleset** (or **Add rule** on older UI)
3. **Branch name pattern:** `main`
4. Enable:
   - **Require a pull request before merging**
   - **Require status checks to pass before merging** (we will add CI in Phase 13; you can revisit then)
5. Save the rule

For now, requiring PRs before merging to `main` is enough for Phase 3.

---

## Part D — Protected `production` environment (preview)

The full **production** environment with trainer approval is configured in **Phase 17**. You do not need it yet. Optional early setup:

1. Repo → **Settings** → **Environments** → **New environment**
2. Name: `production`
3. Enable **Required reviewers** and add your trainer
4. Save

---

## How to Test It

```bash
git remote -v
git log -1 --oneline
git branch
```

Open GitHub in the browser — you should see all project files except `.venv` and `.env`.

---

## Expected Result

| Check | Expected |
| ----- | -------- |
| `git remote -v` | Shows `origin` pointing to your GitHub URL |
| GitHub repo page | Shows README, `config/`, `docs/`, etc. |
| `.env` on GitHub | **Must not exist** |
| `.venv` on GitHub | **Must not exist** |
| Branch | `main` is default |

---

## Screenshot to Take

Save as `docs/screenshots/02-phase3-github-repo.png`

Capture your GitHub repository page showing files and the latest commit on `main`.

---

## Common Errors

| Error | Fix |
| ----- | --- |
| `remote origin already exists` | Run `git remote set-url origin https://github.com/...` |
| `Authentication failed` | Use a Personal Access Token, not account password |
| `Permission denied (publickey)` | Use HTTPS URL or set up SSH keys |
| Accidentally committed `.env` | Do not push; remove from staging; see Phase 24 secret audit |
| `git commit` says nothing to commit | Run `git add .` first |

---

## Security and Cost

- **Never push `.env`** — only `.env.example`
- GitHub public repos are **free**
- No Azure cost in this phase

---

## Phase Completion Checklist

- [ ] GitHub repository created
- [ ] First commit pushed to `main`
- [ ] `.env` and `.venv` not on GitHub
- [ ] Branch protection enabled on `main`
- [ ] Screenshot saved
- [ ] Repo URL shared with team/trainer

## Next Phase

Phase 4 — Download Iris dataset and build preprocessing code.
