# Team Collaboration Guide — 4 Members, 1 Repo

Use this guide when **4 people** share one GitHub repository and work on **separate branches**.

## Quick answer: what to do right now

| Step | Who | Action |
| ---- | --- | ------ |
| 1 | **One person (Repo Owner)** | Create GitHub repo + push existing local project |
| 2 | **Repo Owner** | Add the other 3 as collaborators on GitHub |
| 3 | **Other 3 members** | Clone the repo to their Mac/WSL |
| 4 | **Everyone** | Create their own feature branch — never commit directly to `main` |
| 5 | **Everyone** | Open Pull Requests to merge work into `main` |

---

## Step 1 — Pick one Repo Owner

Choose **one teammate** who will:

1. Create the GitHub repository (empty, no README from GitHub)
2. Push the code that already exists on their machine (Phase 1 + 2 files)
3. Invite the other 3 members

**Good candidates:** whoever already ran Phase 2 successfully (Python 3.11 + validation passed).

If that is **you**, follow the Phase 3 commands in `docs/stage-guides/phase-03-github-setup.md`.

---

## Step 2 — Repo Owner creates the GitHub repo

```text
Run in: GitHub website
```

1. Go to [https://github.com/new](https://github.com/new)
2. **Owner:** use a **personal account** or your **team/org account** if the course provides one
3. **Repository name:** `mlops-azure-final-project` (same for everyone)
4. **Public** or **Private** — agree as a team (Private is fine for class)
5. **Do NOT** add README, .gitignore, or license from GitHub
6. Click **Create repository**

Then on their machine:

```bash
cd ~/mlops-azure-final-project
git add .
git status   # confirm .env and .venv are NOT listed
git commit -m "Initial project setup: planning docs, Iris config, Python 3.11 env"
git branch -M main
git remote add origin https://github.com/OWNER_USERNAME/mlops-azure-final-project.git
git push -u origin main
```

Replace `OWNER_USERNAME` with the Repo Owner's GitHub username.

---

## Step 3 — Repo Owner invites the team

```text
Run in: GitHub website
```

1. Open the repo → **Settings** → **Collaborators** (or **Manage access**)
2. Click **Add people**
3. Add the other **3 GitHub usernames**
4. They accept the email/GitHub invitation

Everyone needs a free [GitHub account](https://github.com/signup).

---

## Step 4 — Other 3 members clone the repo

Each teammate runs on **their own machine**:

```bash
cd ~
git clone https://github.com/OWNER_USERNAME/mlops-azure-final-project.git
cd mlops-azure-final-project
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python scripts/validate_environment.py
```

Expected: same validation success as Phase 2.

**Do not** each create a separate GitHub repo — there must be **only one** remote repository.

---

## Step 5 — Branch strategy (how 4 people work without conflicts)

### Golden rules

1. **`main`** = stable, working code only (merge via Pull Request)
2. **Never push directly to `main`** after branch protection is on
3. **One branch per task or person** — short-lived feature branches
4. **Pull latest `main`** before starting new work

### Suggested branch naming

```text
feature/data-preprocessing      # Person A — Phase 4
feature/local-training          # Person A — Phase 6
feature/fastapi-api             # Person B — Phase 10
feature/docker-build            # Person B — Phase 11
feature/github-ci               # Person C — Phase 13
feature/aks-deploy              # Person C — Phase 18
feature/monitoring-drift        # Person D — Phases 19–21
feature/openrouter-report       # Person D — Phase 22
```

Or by name:

```text
feature/mohammed-phase4-preprocess
feature/sara-phase10-api
```

### Daily workflow (every member)

```bash
cd ~/mlops-azure-final-project
git checkout main
git pull origin main
git checkout -b feature/your-task-name
# ... edit files ...
git add .
git commit -m "Add Iris preprocessing module"
git push -u origin feature/your-task-name
```

Then on GitHub: **Pull Request** → `feature/your-task-name` → `main` → request review from a teammate.

---

## Suggested work split (matches TASKS.md)

| Member | Focus areas | Phases |
| ------ | ----------- | ------ |
| **Member 1 — Data & Training** | DVC, Blob, Azure ML, quality gate, registry | 4–9 |
| **Member 2 — API & Container** | FastAPI, Docker, pytest, ACR, ACI | 10–12, 14–16 |
| **Member 3 — CI/CD & Deploy** | GitHub Actions, production gate, AKS, rollback | 3, 13, 17–18, 23 |
| **Member 4 — Observability & LLM** | App Insights, Evidently, alerts, OpenRouter | 19–22 |

Everyone still reviews each other's Pull Requests — no solo silos.

---

## Step 6 — Protect `main` (Repo Owner, after first push)

```text
Run in: GitHub website
```

1. **Settings** → **Branches** → add rule for `main`
2. Enable **Require a pull request before merging**
3. Optional: require 1 approval from another teammate
4. Save

Full CI checks come in **Phase 13** — you can add "require status checks" then.

---

## Step 7 — Team communication checklist

Agree as a team **today**:

| Decision | Example |
| -------- | ------- |
| Repo Owner GitHub username | `@your-lead` |
| Repo URL | `https://github.com/your-lead/mlops-azure-final-project` |
| Default branch | `main` |
| Who owns Phases 4–9, 10–16, etc. | Fill in TASKS.md roster |
| Chat channel | Teams / WhatsApp / Discord for "I'm working on branch X" |

Post in team chat:

```text
Repo: https://github.com/OWNER/mlops-azure-final-project
Branch rule: feature branches only, PR to main
Member 1: data/training (Phases 4-9)
Member 2: API/Docker (Phases 10-16)
Member 3: CI/CD/AKS (Phases 13, 17-18, 23)
Member 4: monitoring/drift/LLM (Phases 19-22)
```

---

## Common team mistakes

| Mistake | Problem | Fix |
| ------- | ------- | --- |
| Two people create separate repos | Split history, can't merge | Delete extra repo; use one shared repo |
| Everyone pushes to `main` | Overwrites each other's work | Feature branches + PRs only |
| Nobody pulls before branching | Merge conflicts | Always `git pull origin main` first |
| Committing `.env` | Secrets exposed | Only `.env.example`; each person has local `.env` |
| Different Python versions | "Works on my machine" | Everyone uses **Python 3.11+** and `validate_environment.py` |

---

## If Repo Owner's laptop doesn't have the latest files

Whoever has the most complete local copy (planning docs + Phase 2 config) should be Repo Owner. Others clone after the first push.

If two people have different local files, **do not** create two repos — pick one canonical copy, push that, others clone and discard duplicates.

---

## Phase 3 completion (team)

- [ ] One GitHub repo exists (single URL shared in team chat)
- [ ] All 4 members are collaborators
- [ ] All 4 can clone and run `validate_environment.py`
- [ ] Branch protection on `main`
- [ ] TASKS.md roster filled with names
- [ ] Screenshot of GitHub repo (any member)

---

## What to reply in team chat / to your instructor

```text
Repo Owner: [GitHub username]
Repo URL: https://github.com/.../mlops-azure-final-project
Members: @user1 @user2 @user3 @user4
Branch model: feature branches → PR → main
Next: Phase 4 — Iris preprocessing (Member 1)
```
