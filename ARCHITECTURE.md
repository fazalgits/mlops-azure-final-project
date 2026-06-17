# Architecture — MLOps CI/CD Pipeline on Azure

## One-paragraph summary

Developers push code to GitHub. Pull requests run automated tests. Merged changes on `main` trigger a Python-driven pipeline that versions data in Azure Blob Storage (via DVC), trains a scikit-learn model on Azure ML Compute with MLflow logging, evaluates the model against an F1 threshold, registers passing models in Azure ML Model Registry, builds a Docker image with FastAPI using the Docker SDK for Python, pushes to Azure Container Registry, deploys to Azure Container Instances for staging smoke tests, waits for trainer approval via a protected GitHub `production` environment, then deploys the **same tested image** to Azure Kubernetes Service. Application Insights and Azure Monitor collect API telemetry; Evidently AI detects data drift on a schedule; OpenRouter generates a Markdown evaluation report after a successful quality gate.

## Architecture diagram (logical)

```text
Developer
    │
    ▼
GitHub feature branch
    │
    ▼
Pull request ──► GitHub Actions CI (pytest, coverage ≥70%, lint)
    │
    ▼
Merge to main
    │
    ▼
Python data ingestion script
    │
    ├──► Azure Blob Storage
    └──► DVC remote (same storage account)
    │
    ▼
Azure ML Compute training job
    │
    ├──► MLflow (params, metrics, artifacts)
    └──► Evaluation quality gate
              │
              ├── FAIL ──► stop pipeline + notify (Teams/email)
              └── PASS ──► Model Registry + OpenRouter report
    │
    ▼
FastAPI inference app
    │
    ▼
Python Docker build (Docker SDK)
    │
    ▼
Azure Container Registry (tag: model-v{version}-{git-sha})
    │
    ▼
Azure Container Instances (staging)
    │
    ▼
Automated staging smoke tests
    │
    ▼
Protected GitHub Environment: production (trainer approval)
    │
    ▼
Azure Kubernetes Service (production) — same image tag as staging
    │
    ├──► Application Insights + Azure Monitor
    ├──► Evidently drift detection (scheduled)
    └──► Alert on drift (Teams webhook or email)
```

## Component responsibilities

| Component | Role |
|-----------|------|
| GitHub | Source control, CI/CD orchestration, secrets, production approval gate |
| Azure Blob Storage | Raw/processed/reference datasets, DVC remote |
| DVC | Dataset versioning and reproducibility |
| Azure ML Workspace | Training jobs, compute, model registry, MLflow integration |
| MLflow | Experiment tracking (parameters, metrics, artifacts) |
| FastAPI | REST API: `/health`, `/predict`, `/model-info` |
| Docker + ACR | Portable model serving image |
| ACI | Cheap, short-lived staging endpoint |
| AKS | Production deployment with rollback support |
| Application Insights | Request logs, latency, errors, custom properties |
| Evidently AI | Compare reference vs current data for drift |
| OpenRouter | Generate human-readable evaluation report after gate pass |

## Workflow split (GitHub Actions)

| Workflow file | Trigger | Purpose |
|---------------|---------|---------|
| `ci.yml` | Pull request | Tests, coverage, lint — block bad merges |
| `train-and-stage.yml` | Push to `main` | Train, evaluate, register, build, push, deploy ACI, smoke test |
| `production-deploy.yml` | Manual / approved deploy to `production` env | Deploy same image to AKS |
| `drift-monitor.yml` | Schedule (cron) | Run Evidently, upload report, alert if drift |

## Configuration strategy

- **`config/project.yaml`** — project name, Azure resource name placeholders, paths
- **`config/training.yaml`** — model type, hyperparameters, metric, threshold
- **`config/deployment.yaml`** — ACI/AKS sizing, image naming, smoke test URLs
- **Environment variables / GitHub Secrets** — all credentials and subscription details
- **`.env.example`** — local placeholder names only (never commit real `.env`)

## Security boundaries

- Service principal used by GitHub Actions (least privilege: contributor on resource group)
- Secrets in GitHub Secrets and/or Azure Key Vault — never in source code
- Production deploy requires GitHub Environment protection + trainer approval
- Logs must not contain secrets or unnecessary PII

## Rollback strategy

1. Model Registry keeps prior model versions tagged with metrics and dataset hash.
2. Docker images tagged with `model-v{version}-{git-sha}` — never rely on `latest` alone.
3. AKS deployment Python script supports redeploying a previous image tag.
4. Document rollback steps in `docs/stage-guides/` and test in Phase 23.

## Proposed simplifications (still assignment-compliant)

| Choice | Reason |
|--------|--------|
| scikit-learn RandomForest or LogisticRegression | Faster, cheaper, easier to test than PyTorch for first pipeline |
| DVC with Azure Blob remote | Matches default; simpler audit trail than dual versioning |
| Single Azure resource group | Easier cleanup and IAM for student project |
| ACI staging before AKS | Validates image cheaply before cluster cost |
| Teams webhook for alerts | Simple HTTP POST; email optional alternative |
| OpenRouter report only on PASS | Meaningful, avoids wasting tokens on failed runs |

## Architecture changes requiring approval

No changes proposed yet. If we later switch dataset, metric, or drift schedule method, we will update this file and `DECISIONS.md` before coding.
