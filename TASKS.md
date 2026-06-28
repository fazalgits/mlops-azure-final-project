# Task Board — MLOps Azure Final Project

Update status at the end of each phase: `Not Started` | `In Progress` | `Blocked` | `Done`

## Team roster (fill in names and GitHub usernames)

| Name | GitHub username | Role | Primary stages |
|------|-----------------|------|----------------|
| _Member 1_ | @___ | Data & training | Phases 4–9 |
| _Member 2_ | @___ | API & container | Phases 10–12, 14–16 |
| _Member 3_ | @___ | CI/CD & deploy | Phases 3, 13, 17–18, 23 |
| _Member 4_ | @___ | Observability & LLM | Phases 19–22 |
| Trainer | — | Mentor / approver | Architecture review, production gate |

**Collaboration guide:** [docs/team-collaboration.md](docs/team-collaboration.md)

---

## Phase tasks

| ID | Task | Owner | Status | Depends on | Completion proof | Screenshot? |
|----|------|-------|--------|------------|------------------|-------------|
| T-01 | Phase 1 planning docs complete | Team | Done | — | All PM files in repo | No |
| T-02 | Dataset decision recorded in DECISIONS.md | Team | Done | T-01 | D-003 Iris approved | No |
| T-03 | Architecture approved by team + trainer | Team | Done | T-01 | DECISIONS.md checklist | Optional |
| T-04 | Local Python 3.11 venv working | Team | Done | Phase 2 | `validate_environment.py` + 2 pytest passed | Yes |
| T-05 | GitHub repo + branch protection | Team | Done | Phase 3 | https://github.com/fazalgits/mlops-azure-final-project | Yes |
| T-06 | Dataset download + preprocess locally | Team | In Progress | Phase 4 | `data/processed/iris_processed.csv` | Yes |
| T-07 | DVC + Azure Blob remote | TBD | Not Started | Phase 5 | `dvc push` success | Yes |
| T-08 | Local training baseline | TBD | Not Started | Phase 6 | Local model artifact + metrics | Yes |
| T-09 | Azure ML training + MLflow | TBD | Not Started | Phase 7 | AML run ID + MLflow metrics | Yes |
| T-10 | Quality gate script | TBD | Not Started | Phase 8 | Pass/fail demo output | Yes |
| T-11 | Model registry registration | TBD | Not Started | Phase 9 | Model v1 in AML registry | Yes |
| T-12 | FastAPI local serve | TBD | Not Started | Phase 10 | `/health` JSON response | Yes |
| T-13 | Docker build via Python | TBD | Not Started | Phase 11 | Image in local Docker | Yes |
| T-14 | pytest ≥70% coverage | TBD | Not Started | Phase 12 | Coverage report HTML | Yes |
| T-15 | PR CI workflow green | TBD | Not Started | Phase 13 | Green PR check | Yes |
| T-16 | ACR created + image pushed | TBD | Not Started | Phase 14 | ACR repository tag visible | Yes |
| T-17 | ACI staging deploy | TBD | Not Started | Phase 15 | Staging URL responds | Yes |
| T-18 | Staging smoke tests in CI | TBD | Not Started | Phase 16 | Workflow step green | Yes |
| T-19 | Production environment + trainer approval | Trainer | Not Started | Phase 17 | GitHub env config | Yes |
| T-20 | AKS production deploy | TBD | Not Started | Phase 18 | Prod URL responds | Yes |
| T-21 | Application Insights live | TBD | Not Started | Phase 19 | Portal queries show requests | Yes |
| T-22 | Evidently drift report | TBD | Not Started | Phase 20 | HTML report in `reports/drift/` | Yes |
| T-23 | Alert demonstrated | TBD | Not Started | Phase 21 | Teams/email alert captured | Yes |
| T-24 | OpenRouter evaluation report | TBD | Not Started | Phase 22 | Markdown in `reports/model-cards/` | Yes |
| T-25 | Rollback tested | TBD | Not Started | Phase 23 | Previous version redeployed | Yes |
| T-26 | Full documentation pack | TBD | Not Started | Phase 24 | All stage guides complete | Yes |
| T-27 | Demo rehearsal with trainer | Team | Not Started | Phase 25 | Checklist signed | Yes |
| T-28 | Azure cleanup executed | TBD | Not Started | Phase 26 | `cleanup_resources.py` log | Yes |

---

## Suggested work split (3–4 developers)

| Developer focus | Owns phases | Skills built |
|-----------------|-------------|--------------|
| **Data & training** | 4–9 | DVC, Blob, Azure ML, MLflow, quality gate |
| **API & container** | 10–12, 14–16 | FastAPI, Docker SDK, pytest, ACR, ACI |
| **CI/CD & deploy** | 3, 13, 17–18, 23 | GitHub Actions, AKS Python client, rollback |
| **Observability & LLM** | 19–22 | App Insights, Evidently, alerts, OpenRouter |

One person should still review another's PR — no single-person silos.

---

## Kanban columns (for Azure Boards / Trello)

`Backlog` → `Ready` → `In Progress` → `In Review` → `Done`

Copy tasks T-01 through T-28 into your board.
