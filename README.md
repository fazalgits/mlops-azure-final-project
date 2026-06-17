# MLOps CI/CD Pipeline on Azure

End-to-end machine learning operations pipeline built in **Python 3.11** on **Microsoft Azure** for the DevOps Batch MLOps surprise project.

## Five-sentence project summary

1. You will store and version a small tabular dataset in Azure Blob Storage using DVC, then train a scikit-learn classification model locally and in Azure ML with MLflow tracking.
2. Every training run is checked by an automated quality gate (for example, minimum F1 score); if the model is not good enough, the pipeline stops and sends a notification.
3. Approved models are registered in Azure ML, packaged as a FastAPI app inside Docker, and pushed to Azure Container Registry using Python automation.
4. GitHub Actions runs tests on pull requests, deploys to Azure Container Instances for staging, waits for trainer approval, then deploys the same image to Azure Kubernetes Service for production.
5. In production, Application Insights and Evidently AI monitor the API and detect data drift, while OpenRouter generates a Markdown evaluation report after a successful training gate.

## Current phase

**Phase 3 — GitHub repository setup** (create remote repo, push code, protect `main`)

## Repository status

| Item | Status |
|------|--------|
| Git initialized | Yes |
| Python 3.11 venv | **Done** (3.11.15 verified) |
| Environment validation | **Passed** |
| pytest smoke tests | **2 passed** |
| GitHub remote | Not configured yet |
| Azure resources | Not created |
| Dataset chosen | **Iris (approved)** |
| Metric / threshold | **Weighted F1 ≥ 0.90** |
| Architecture approved | Yes |
| Alert destination | Microsoft Teams webhook |

## Project location

```text
/Users/mohammedabdulfazal/mlops-azure-final-project
```

## Planning documents

| File | Purpose |
|------|---------|
| [PROJECT_PLAN.md](PROJECT_PLAN.md) | Timeline, phases, scope |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System design and workflows |
| [DECISIONS.md](DECISIONS.md) | Decision log (dataset, metric, etc.) |
| [TASKS.md](TASKS.md) | Task board and ownership |
| [RISK_REGISTER.md](RISK_REGISTER.md) | Risks and mitigations |
| [COST_PLAN.md](COST_PLAN.md) | Azure cost control |
| [DEMO_PLAN.md](DEMO_PLAN.md) | Final demo script |

## Requirements evidence table (living document)

Update **Status** and **Screenshot** as phases complete.

| Requirement | File or Azure resource | Test performed | Screenshot | Status |
| ----------- | ---------------------- | -------------- | ---------- | ------ |
| Data ingestion to Blob | `src/data/ingest.py` | TBD | TBD | Not started |
| DVC data versioning | `dvc.yaml`, Blob remote | TBD | TBD | Not started |
| Azure ML training | AML workspace + compute | TBD | TBD | Not started |
| MLflow tracking | AML experiments | TBD | TBD | Not started |
| Quality gate | `src/training/evaluate.py` | TBD | TBD | Not started |
| Failure notification | `src/monitoring/send_alert.py` | TBD | TBD | Not started |
| Model registry | `src/training/register_model.py` | TBD | TBD | Not started |
| FastAPI service | `src/api/main.py` | TBD | TBD | Not started |
| Docker Python build | `src/container/build_image.py` | TBD | TBD | Not started |
| pytest ≥70% | `tests/`, CI workflow | TBD | TBD | Not started |
| PR CI | `.github/workflows/ci.yml` | TBD | TBD | Not started |
| Main train/stage workflow | `.github/workflows/train-and-stage.yml` | TBD | TBD | Not started |
| ACR | Azure Container Registry | TBD | TBD | Not started |
| ACI staging | Azure Container Instances | TBD | TBD | Not started |
| Staging smoke tests | `src/deployment/smoke_test.py` | TBD | TBD | Not started |
| Production approval | GitHub `production` environment | TBD | TBD | Not started |
| AKS production | AKS cluster | TBD | TBD | Not started |
| Application Insights | App Insights resource | TBD | TBD | Not started |
| Evidently drift | `src/monitoring/drift_detection.py` | TBD | TBD | Not started |
| Alert on drift | Teams webhook / Monitor alert | TBD | TBD | Not started |
| OpenRouter report | `src/llm/generate_evaluation_report.py` | TBD | TBD | Not started |
| Rollback | `src/deployment/rollback.py` | TBD | TBD | Not started |
| Documentation | `docs/` | TBD | TBD | In progress |
| Azure cleanup | `scripts/cleanup_resources.py` | TBD | TBD | Not started |

## Dataset (approved)

| Field | Value |
|-------|-------|
| **Dataset** | Iris Flower Classification |
| **Features** | sepal_length, sepal_width, petal_length, petal_width |
| **Target** | species (setosa, versicolor, virginica) |
| **Metric** | Weighted F1 score |
| **Quality gate** | ≥ 0.90 |

## Security reminder

- Copy `.env.example` to `.env` locally only — never commit `.env`
- Before submission, scan Git history for accidental secrets (instructions in Phase 24)

## Next step

Follow [docs/stage-guides/phase-03-github-setup.md](docs/stage-guides/phase-03-github-setup.md):

1. Create a GitHub repository
2. Make your first commit and push to `main`
3. Enable branch protection on `main`
4. Reply with your repo URL (or any errors)
