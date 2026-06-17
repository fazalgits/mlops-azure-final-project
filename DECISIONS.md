# Architecture and Project Decisions Log

Record every important decision here. Update this file at the end of each phase when a new choice is made.

## How to use this file

Each decision includes:

- **Status:** Proposed | Approved | Implemented
- **Date:** When the team agreed
- **Owner:** Person responsible
- **Rationale:** Why this choice was made

---

## D-001 — Programming language

| Field | Value |
|-------|-------|
| Status | Approved (assignment rule) |
| Decision | Python 3.11+ only for automation |
| Rationale | Assignment requires Python-only automation |
| Alternatives rejected | .NET, PowerShell-heavy scripts, Bash-heavy workflows |

---

## D-002 — ML framework

| Field | Value |
|-------|-------|
| Status | Approved |
| Decision | scikit-learn |
| Rationale | Smaller, cheaper, easier for beginners; sufficient for tabular classification demo |
| Alternatives rejected | PyTorch (valid per brief, but heavier for first pipeline) |

---

## D-003 — Dataset

| Field | Value |
|-------|-------|
| Status | **Approved** |
| Date | 2026-06-12 |
| Owner | Team |
| Decision | **Iris Flower Classification** (scikit-learn `load_iris`) |
| Alternatives rejected | Wine Quality (noisier labels), Breast Cancer Wisconsin (30 features, medical context) |
| Rationale | Simplest beginner-friendly dataset; 4 features, 3 classes, 150 rows; fast and cheap on Azure |
| API feature fields | `sepal_length`, `sepal_width`, `petal_length`, `petal_width` |
| Target | `species` (`setosa`, `versicolor`, `virginica`) |
| Blocks cleared | Phase 4 preprocessing and API schema can proceed |

---

## D-004 — Evaluation metric and quality threshold

| Field | Value |
|-------|-------|
| Status | **Approved** |
| Date | 2026-06-12 |
| Decision | **Weighted F1 score ≥ 0.90** on held-out test set |
| Rationale | Iris is multi-class with slight imbalance; weighted F1 is standard; 0.90 is achievable but allows fail-demo with bad code |
| Alternatives rejected | Accuracy alone (less informative for multi-class), ROC-AUC (harder to explain in demo) |

---

## D-005 — Data versioning method

| Field | Value |
|-------|-------|
| Status | Proposed |
| Decision | DVC with Azure Blob Storage remote |
| Rationale | Assignment default; clear dataset hash for model tags |
| Alternatives rejected | Azure ML Data Assets only (valid, but DVC is specified default) |

---

## D-006 — API framework

| Field | Value |
|-------|-------|
| Status | Approved (assignment default) |
| Decision | FastAPI |
| Endpoints | `GET /health`, `POST /predict`, `GET /model-info` |

---

## D-007 — Container registry

| Field | Value |
|-------|-------|
| Status | Proposed |
| Decision | Azure Container Registry (Basic SKU) |
| Rationale | Required for ACI/AKS image pull; Basic is cheapest tier |

---

## D-008 — Docker image tagging

| Field | Value |
|-------|-------|
| Status | Proposed |
| Decision | `mlops-model:model-v{registry_version}-{git_sha}` |
| Rationale | Supports rollback and traceability; avoids `latest`-only deployments |

---

## D-009 — Staging and production targets

| Field | Value |
|-------|-------|
| Status | Proposed |
| Staging | Azure Container Instances (1 vCPU, 1 GB RAM — smallest practical) |
| Production | Azure Kubernetes Service (minimal node pool — approve before create) |

---

## D-010 — Production approval gate

| Field | Value |
|-------|-------|
| Status | Proposed |
| Decision | GitHub Environment named `production` with required reviewers (trainer) |
| Rationale | Matches assignment; enforces trainer sign-off before AKS |

---

## D-011 — Monitoring

| Field | Value |
|-------|-------|
| Status | Proposed |
| Decision | Application Insights for API telemetry + Azure Monitor alert rules |
| Logged fields | timestamp, status, latency, model_version, prediction, errors (no secrets) |

---

## D-012 — Drift detection

| Field | Value |
|-------|-------|
| Status | Proposed |
| Tool | Evidently AI |
| Reference data | Processed training feature distribution |
| Current data | Simulated shifted inference batch for demo |
| Schedule | GitHub Actions cron (e.g. daily) via `drift-monitor.yml` |

---

## D-013 — Alert destination

| Field | Value |
|-------|-------|
| Status | Approved |
| Decision | Microsoft Teams incoming webhook |
| Alternatives | Email action via Azure Monitor (acceptable backup) |

---

## D-014 — OpenRouter use case

| Field | Value |
|-------|-------|
| Status | Proposed |
| Decision | After successful quality gate, send metrics and metadata to OpenRouter; save Markdown report to `reports/model-cards/` |
| Model choice | Small/fast model for structured summary (e.g. Mistral 7B or similar on OpenRouter) |
| Rationale | Meaningful, assignment-compliant, token-efficient |

---

## D-015 — AKS configuration (placeholder — finalize before Phase 18)

| Field | Value |
|-------|-------|
| Status | Proposed |
| Decision | Single node pool, 1 node, Standard_B2s or smallest approved by trainer |
| Notes | Delete cluster after demo; use cleanup script |

---

## D-016 — Rollback strategy

| Field | Value |
|-------|-------|
| Status | Proposed |
| Decision | Redeploy previous ACR image tag + register/previous model version from Azure ML Registry |
| Test | Phase 23 rollback rehearsal |

---

## D-017 — Primary development terminal

| Field | Value |
|-------|-------|
| Status | **Needs confirmation** |
| Assignment default | WSL Ubuntu inside VS Code on Windows 11 |
| Observed environment | macOS (Darwin) on current machine |
| Action | Confirm which OS/terminal you will use for development and demo |

---

## Decision approval checklist (Phase 1)

- [x] Dataset selected (D-003) — **Iris**
- [x] Metric and threshold confirmed (D-004) — **weighted F1 ≥ 0.90**
- [x] Architecture approved (see ARCHITECTURE.md)
- [x] Alert destination (D-013) — **Microsoft Teams webhook**
- [ ] Development OS/terminal confirmed (D-017) — macOS observed; WSL acceptable per assignment
- [ ] Trainer informed of cost plan before Azure spend
