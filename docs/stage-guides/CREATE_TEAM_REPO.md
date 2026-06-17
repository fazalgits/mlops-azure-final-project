# Create the Team GitHub Repo — Step-by-Step (Repo Owner)

**You are the Repo Owner.** Follow these steps in order. Your 3 teammates wait until you share the repo URL.

---

## Before you start

- [ ] You completed Phase 2 (`validate_environment.py` passed)
- [ ] You know your GitHub username
- [ ] You have your teammates' **GitHub usernames** (ask in chat)

---

## Part 1 — Fix git on your Mac (one time)

Your `.git` folder was incomplete. Run this in Terminal:

```bash
cd ~/mlops-azure-final-project
rm -rf .git
git init
git branch -M main
```

Expected: `Initialized empty Git repository...`

---

## Part 2 — Safety check (do NOT skip)

```bash
git status
```

**Must NOT appear in the list:**
- `.env` (secrets)
- `.venv/` (virtual environment)

**OK to commit:**
- `.env.example`
- `README.md`, `config/`, `docs/`, etc.

If `.env` appears, run:

```bash
git rm --cached .env 2>/dev/null
echo ".env" >> .gitignore
```

---

## Part 3 — First commit

```bash
git add .
git status
git commit -m "$(cat <<'EOF'
Initial team setup: Iris dataset, planning docs, Python 3.11 config.

EOF
)"
```

Expected: `X files changed...`

---

## Part 4 — Create empty repo on GitHub

```text
Run in: Browser → https://github.com/new
```

| Field | Value |
| ----- | ----- |
| Owner | Your GitHub account (or team org if you have one) |
| Repository name | `mlops-azure-final-project` |
| Description | MLOps CI/CD on Azure — Iris classification (team of 4) |
| Public / Private | Team choice (Private is fine) |
| Add README | **OFF** |
| Add .gitignore | **OFF** |
| Choose a license | **None** |

Click **Create repository**.

---

## Part 5 — Push your code

Replace `YOUR_GITHUB_USERNAME` with yours:

```bash
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/mlops-azure-final-project.git
git push -u origin main
```

**Login prompts:**
- Username = your GitHub username
- Password = **Personal Access Token** (NOT your GitHub password)

Create a token: GitHub → **Settings** → **Developer settings** → **Personal access tokens** → **Tokens (classic)** → **Generate new token** → check **`repo`** scope → copy token → paste when Terminal asks for password.

Expected: `Branch 'main' set up to track remote branch 'main'.`

---

## Part 6 — Invite your 3 teammates

```text
Run in: GitHub website → your repo
```

1. **Settings** → **Collaborators** (or **Manage access**)
2. **Add people**
3. Enter each teammate's GitHub username → **Add to repository**
4. They accept the email/GitHub notification

---

## Part 7 — Protect main branch

1. **Settings** → **Branches** → **Add branch ruleset** (or **Add rule**)
2. Branch pattern: `main`
3. Turn on:
   - **Require a pull request before merging**
   - **Require approvals** → 1 (optional but good for teams)
4. Save

---

## Part 8 — Message your team

Copy this into Discord/Teams/WhatsApp (fill in blanks):

```text
Team repo is live!

URL: https://github.com/YOUR_USERNAME/mlops-azure-final-project
Clone: git clone https://github.com/YOUR_USERNAME/mlops-azure-final-project.git

Dataset: Iris (everyone uses the same one)
Branch rule: create feature/your-name-task branches, open PR to main
Do NOT create your own separate repo.

After clone, run:
  cd mlops-azure-final-project
  python3.11 -m venv .venv
  source .venv/bin/activate
  pip install -r requirements-dev.txt
  python scripts/validate_environment.py

Work split: see docs/team-collaboration.md
```

---

## Part 9 — How teammates join

Each of the other 3 runs:

```bash
cd ~
git clone https://github.com/YOUR_USERNAME/mlops-azure-final-project.git
cd mlops-azure-final-project
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python scripts/validate_environment.py
```

Then for new work:

```bash
git checkout main
git pull origin main
git checkout -b feature/sana-preprocessing
```

---

## Troubleshooting

| Problem | Fix |
| ------- | --- |
| `Operation not permitted` on git init | Run Terminal yourself (not through restricted sandbox) |
| `remote origin already exists` | `git remote set-url origin https://github.com/...` |
| `Authentication failed` | Use Personal Access Token as password |
| Teammate can't clone | Confirm they accepted collaborator invite |
| Two repos created | Delete the extra one; use only ONE shared repo |

---

## When done

Reply in chat with your repo URL so we can mark Phase 3 complete and start Phase 4.
