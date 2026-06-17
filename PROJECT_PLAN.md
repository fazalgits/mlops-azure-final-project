# Project Plan — MLOps CI/CD Pipeline on Azure

## Project name

**Build a Real-World MLOps CI/CD Pipeline on Azure**

## Timeline (from assignment brief)

| Week | Dates | Focus |
|------|-------|-------|
| Week 1 | 15 Jun – 21 Jun 2026 | Foundation, data, training, quality gate, model registry |
| Week 2 | 22 Jun – 28 Jun 2026 | Container, CI/CD, ACI staging, trainer sign-off, AKS, OpenRouter |
| Week 3 | 29 Jun – 6 Jul 2026 | Monitoring, drift, alerts, docs, rehearsal, final demo |

**Final submission and live demo:** Sunday, 6 July 2026

## Goal

Build a fully automated Python MLOps pipeline on Azure that trains a model, blocks bad models, deploys a tested API, monitors production traffic, detects drift, and generates an LLM evaluation report — with no manual deployment steps.

## Scope (30 required outcomes)

The pipeline must satisfy all outcomes listed in the master prompt, including:

- Data ingestion and versioning (DVC + Azure Blob)
- Azure ML training with MLflow tracking
- Automated quality gate with notifications
- Model registry with rollback support
- FastAPI + Docker + ACR
- GitHub Actions CI/CD with protected production environment
- ACI staging and AKS production
- Application Insights, Evidently drift, alerting
- OpenRouter evaluation report generation
- Documentation, demo evidence, and cleanup

## Phase roadmap (26 phases)

| Phase | Name | Azure cost? |
|-------|------|-------------|
| 1 | Planning and architecture | No |
| 2 | Local Python environment | No |
| 3 | GitHub repository setup | No |
| 4 | Dataset selection and preprocessing | No |
| 5 | Azure Blob Storage and data versioning | Low |
| 6 | Local model training | No |
| 7 | Azure ML training and MLflow | Medium |
| 8 | Model evaluation quality gate | No |
| 9 | Model registration and versioning | Low |
| 10 | FastAPI model-serving application | No |
| 11 | Docker containerization | No (local) |
| 12 | pytest tests and 70% coverage | No |
| 13 | GitHub Actions CI | No |
| 14 | Azure Container Registry | Low |
| 15 | ACI staging deployment | Medium |
| 16 | Staging API testing | Low |
| 17 | Trainer approval gate | No |
| 18 | AKS production deployment | **High** |
| 19 | Application Insights and Azure Monitor | Low–Medium |
| 20 | Evidently drift detection | No–Low |
| 21 | Alerting | No |
| 22 | OpenRouter integration | API usage |
| 23 | Rollback testing | Medium |
| 24 | Documentation and screenshots | No |
| 25 | Final demo rehearsal | Medium |
| 26 | Azure resource cleanup | Stops charges |

## Current status

- **Repository:** Initialized at `/Users/mohammedabdulfazal/mlops-azure-final-project`
- **Application code:** Not started (Phase 1 only)
- **Dataset:** Pending your decision
- **Azure resources:** Not created yet

## Operating environment note

The assignment defaults assume **Windows 11 + WSL Ubuntu + Docker Desktop (WSL backend)**.

Your current machine appears to be **macOS**. Most commands still work on macOS, but we will label commands for WSL when that is your primary terminal. Confirm which environment you will use for the graded demo.

## Approval gates before implementation

1. **Dataset choice** — required before Phase 4
2. **Architecture confirmation** — required before Phase 2
3. **Azure paid resources** — explicit approval before each costly resource (especially AKS, AML compute, ACI)

## Success criteria

- All 10 assignment pipeline stages functional end-to-end
- pytest coverage ≥ 70%
- No hardcoded secrets in Git history
- Live demo on 6 July 2026 with CI trigger, API call, drift alert, and OpenRouter report
- Trainer sign-off before AKS production deploy
- Cleanup script removes billable resources
