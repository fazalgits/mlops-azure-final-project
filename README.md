# MLOps CI/CD Pipeline on Azure

End-to-end machine learning operations pipeline on **Python 3.11**, **Microsoft Azure**, and **GitHub Actions** — Iris flower classification.

**Repository:** https://github.com/fazalgits/mlops-azure-final-project

## Quick start (local, 10 minutes)

```bash
cd ~/mlops-azure-final-project
source .venv/bin/activate
pip install -r requirements-dev.txt
python scripts/run_local_pipeline.py
pytest --cov=src --cov-fail-under=70
uvicorn src.api.main:app --reload --port 8000
```

Open http://127.0.0.1:8000/docs

**Full deadline runbook:** [docs/demo-guide.md](docs/demo-guide.md)

## Pipeline overview

```text
PR → CI (pytest, ruff, coverage ≥70%)
main → ingest → preprocess → train → quality gate (F1 ≥ 0.90)
     → register model → OpenRouter report → Docker build → ACR
     → ACI staging → smoke tests → production approval → AKS
Evidently drift (scheduled) → Teams alert
```

## Dataset (Iris)

| Field | Value |
|-------|-------|
| Features | sepal_length, sepal_width, petal_length, petal_width |
| Target | species (setosa, versicolor, virginica) |
| Metric | Weighted F1 ≥ **0.90** |

## Project structure

```text
src/data/          ingest, preprocess, version (DVC + Blob)
src/training/      train, evaluate, register, azure_train
src/api/           FastAPI /health /predict /model-info
src/container/     Docker build (Python SDK)
src/deployment/    ACI, AKS, smoke tests, rollback
src/monitoring/    App Insights, Evidently drift, Teams alerts
src/llm/           OpenRouter evaluation reports
.github/workflows/ ci.yml, train-and-stage.yml, production-deploy.yml, drift-monitor.yml
scripts/           validate, provision, cleanup, run_local_pipeline
tests/             pytest suite (≥70% coverage target)
```

## Requirements evidence

| Requirement | File / resource | Status |
| ----------- | --------------- | ------ |
| Data ingestion | `src/data/ingest.py` | Implemented |
| DVC versioning | `dvc.yaml`, `version_data.py` | Config ready |
| Azure ML training | `src/training/azure_train.py` | Script ready |
| MLflow tracking | `src/training/train.py` | Implemented |
| Quality gate | `src/training/evaluate.py` | Implemented |
| Failure notification | `src/monitoring/send_alert.py` | Implemented |
| Model registry | `src/training/register_model.py` | Implemented |
| FastAPI | `src/api/main.py` | Implemented |
| Docker Python build | `src/container/build_image.py` | Implemented |
| pytest ≥70% | `tests/` | Implemented |
| PR CI | `.github/workflows/ci.yml` | Implemented |
| Main CD | `train-and-stage.yml` | Implemented |
| Production gate | `production-deploy.yml` + `production` env | Config ready |
| ACI / AKS | `deploy_aci.py`, `deploy_aks.py` | Scripts ready |
| App Insights | `src/monitoring/telemetry.py` | Implemented |
| Evidently drift | `src/monitoring/drift_detection.py` | Implemented |
| OpenRouter | `src/llm/generate_evaluation_report.py` | Implemented |
| Rollback | `src/deployment/rollback.py` | Implemented |
| Cleanup | `scripts/cleanup_resources.py` | Implemented |

## Azure secrets (GitHub Actions)

Never commit `.env`. Use GitHub Secrets — see [docs/demo-guide.md](docs/demo-guide.md).

## Team workflow

See [docs/team-collaboration.md](docs/team-collaboration.md).

## Security

- Copy `.env.example` → `.env` locally only
- Scan Git history before submit: `git log -p | grep -i secret`

## Cleanup

```bash
CONFIRM_CLEANUP=true python scripts/cleanup_resources.py
```
