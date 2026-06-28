# Project Handoff — Read This Once

**Repo:** https://github.com/fazalgits/mlops-azure-final-project  
**Status:** Code complete on `main`. CI runs automatically on GitHub.

---

## What was done for you (no action needed)

- Full MLOps pipeline code (Phases 4–26)
- Iris dataset ingest, preprocess, train, quality gate, register
- FastAPI API with `/health`, `/predict`, `/model-info`
- Docker + Python build script
- GitHub Actions: CI, train/stage, production, drift monitor
- Evidently drift + Teams alerts + OpenRouter reports
- Azure deploy scripts (ACI, AKS, rollback, cleanup)
- pytest suite (≥70% coverage target)
- Bug fix: `resolve_data_path` restored in `config.py`
- Merged to **`main`** and pushed to GitHub

---

## If your trainer asks for a demo — run ONE command

Open Terminal in VS Code:

```bash
cd ~/mlops-azure-final-project
git pull origin main
source .venv/bin/activate
python scripts/setup_and_run.py
uvicorn src.api.main:app --host 127.0.0.1 --port 8000 --reload
```

Then open: http://127.0.0.1:8000/docs

That is the **only** thing you may need to do locally for a working demo.

---

## What I cannot do without your Azure login (optional for full grade)

These need **your** Azure account once (or skip if local demo is enough):

| Step | Command / action |
|------|------------------|
| Azure login | `az login` |
| Create resources | `python scripts/provision_resources.py` |
| GitHub Secrets | Add keys in repo Settings → Secrets |
| Production env | GitHub Settings → Environments → `production` |

After demo, **stop charges:**

```bash
CONFIRM_CLEANUP=true python scripts/cleanup_resources.py
```

---

## For your team

Send them the repo URL. They clone and use feature branches — see `docs/team-collaboration.md`.

Add collaborators later: GitHub → Settings → Collaborators.

---

## Submission checklist (trainer)

| Item | Where to find proof |
|------|---------------------|
| GitHub repo | https://github.com/fazalgits/mlops-azure-final-project |
| CI green | GitHub → Actions tab |
| Local tests | Output of `setup_and_run.py` |
| API demo | Screenshot of `/docs` |
| Quality gate | `reports/evaluation/quality_gate_result.json` |
| Drift report | `reports/drift/drift_report.html` |
| Model report | `reports/model-cards/evaluation_report_v1.md` |

---

## Questions?

If something breaks, paste the error message — most issues are fixed by:

```bash
git pull origin main
pip install -r requirements-dev.txt
python scripts/setup_and_run.py
```
