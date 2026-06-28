# Demo and Deadline Runbook

Use this when you are short on time before the **July 1** deadline.

## What is already built (in the repo)

| Phase | Status | Key files |
| ----- | ------ | --------- |
| 1–3 Planning + GitHub | Done by you | Planning docs, repo live |
| 4 Preprocessing | Code ready | `src/data/ingest.py`, `preprocess.py` |
| 5 DVC | Config ready | `dvc.yaml`, `src/data/version_data.py` |
| 6 Local training | Code ready | `src/training/train.py` |
| 7 Azure ML | Code ready | `src/training/azure_train.py` |
| 8 Quality gate | Code ready | `src/training/evaluate.py` |
| 9 Model registry | Code ready | `src/training/register_model.py` |
| 10 FastAPI | Code ready | `src/api/main.py` |
| 11 Docker | Code ready | `Dockerfile`, `src/container/build_image.py` |
| 12 Tests ≥70% | Code ready | `tests/` |
| 13 CI | Workflow ready | `.github/workflows/ci.yml` |
| 14–18 Deploy | Scripts ready | `src/deployment/*` |
| 19–22 Monitor/drift/LLM | Code ready | `src/monitoring/*`, `src/llm/*` |
| 23 Rollback | Code ready | `src/deployment/rollback.py` |
| 26 Cleanup | Script ready | `scripts/cleanup_resources.py` |

## 30-minute local demo (no Azure cost)

```bash
cd ~/mlops-azure-final-project
source .venv/bin/activate
pip install -r requirements-dev.txt

python scripts/run_local_pipeline.py
pytest --cov=src --cov-fail-under=70

# Start API locally
uvicorn src.api.main:app --reload --port 8000
```

Open http://127.0.0.1:8000/docs and test `/health`, `/predict`, `/model-info`.

Sample predict body:

```json
{
  "sepal_length": 5.1,
  "sepal_width": 3.5,
  "petal_length": 1.4,
  "petal_width": 0.2
}
```

## Push everything to GitHub (5 minutes)

```bash
git checkout main
git pull origin main
git checkout -b feature/full-pipeline
git add .
git status   # confirm no .env or .venv
git commit -m "Complete MLOps pipeline: training, API, CI/CD, monitoring"
git push -u origin feature/full-pipeline
```

Open Pull Request → merge to `main` → CI runs automatically.

## Azure setup (one-time, ~45 min)

### 1. Copy environment template

```bash
cp .env.example .env
# Edit .env with real values — never commit .env
```

### 2. Provision Azure resources (creates charges)

```bash
az login
python scripts/provision_resources.py
```

### 3. Configure DVC remote (after storage exists)

```bash
dvc init
dvc remote add -d azure blob://mlops-data --connection-string "$AZURE_STORAGE_CONNECTION_STRING"
dvc repro
dvc push
```

### 4. GitHub Secrets (Settings → Secrets → Actions)

| Secret | Purpose |
| ------ | ------- |
| `AZURE_CLIENT_ID` | Service principal |
| `AZURE_TENANT_ID` | Azure AD tenant |
| `AZURE_SUBSCRIPTION_ID` | Subscription |
| `AZURE_CONTAINER_REGISTRY` | ACR name (no .azurecr.io) |
| `ACR_PASSWORD` | ACR admin password |
| `OPENROUTER_API_KEY` | LLM reports |
| `TEAMS_WEBHOOK_URL` | Alerts |
| `STAGING_URL` | ACI URL after first deploy |
| `PRODUCTION_URL` | AKS URL after prod deploy |
| `APPLICATIONINSIGHTS_CONNECTION_STRING` | Monitoring |

### 5. GitHub production environment

Settings → Environments → New → name: `production` → Required reviewers: trainer

## After deadline — cleanup (stop charges)

```bash
CONFIRM_CLEANUP=true python scripts/cleanup_resources.py
```

## Screenshots checklist

See `DEMO_PLAN.md` for filenames. Minimum for submission:

1. Green GitHub Actions CI
2. `pytest` coverage ≥70%
3. FastAPI Swagger `/predict`
4. Quality gate PASSED output
5. Model registry tags (local or Azure portal)
6. Evidently drift report in `reports/drift/`
7. Empty resource group after cleanup

## Credential audit before submit

```bash
git log -p | grep -i "password\|secret\|api_key" || echo "No obvious secrets in history"
```

If `.env` was ever committed, rotate all keys immediately.
