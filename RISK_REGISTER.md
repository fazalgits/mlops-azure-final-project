# Risk Register — MLOps Azure Final Project

| ID | Risk | Probability | Impact | Prevention | Recovery plan |
|----|------|-------------|--------|------------|---------------|
| R-01 | Azure costs exceed student budget | Medium | High | Use smallest SKUs; delete ACI/AML compute after use; cleanup script; COST_PLAN.md approvals | Run `scripts/cleanup_resources.py`; delete resource group in portal |
| R-02 | Secret committed to Git | Medium | Critical | `.gitignore`, `.env.example` only, pre-commit review, GitHub secret scanning | Rotate credentials immediately; rewrite history only with trainer guidance; invalidate old secrets |
| R-03 | Quality gate bypassed manually | Low | High | CI enforces gate; no override in workflow; branch protection | Revert deploy; document incident; fix workflow |
| R-04 | AKS deployment blocks team (complexity) | Medium | High | Delay AKS until Phase 18; rehearse on ACI; trainer sign-off | Fall back to documented rollback; request trainer architecture review |
| R-05 | GitHub Actions Azure auth fails | Medium | Medium | Test service principal locally with `az login`; document secret names | Regenerate SP secret; update GitHub Secrets |
| R-06 | DVC remote misconfigured | Medium | Medium | Test `dvc push/pull` early in Phase 5 | Reconfigure remote; re-upload dataset |
| R-07 | Test coverage below 70% | Medium | Medium | Write tests alongside code; check coverage in CI from Phase 12 | Add targeted tests for uncovered modules |
| R-08 | OpenRouter token limit exhausted | Medium | Low | Short prompts; generate report only on pass; cache templates | Switch to smaller model; reduce report frequency |
| R-09 | Drift demo fails live | Medium | Medium | Pre-generate shifted data; rehearse alert in Phase 25 | Show last successful Evidently HTML report + alert screenshot |
| R-10 | macOS vs WSL environment mismatch | Medium | Medium | Confirm primary OS in D-017; document paths for both if needed | Standardize on WSL for team demo machine |
| R-11 | Trainer unavailable for production approval | Low | High | Schedule sign-off early Week 2; use GitHub Environment reviewers | Demo staging-only path; document blocked prod deploy |
| R-12 | Model performs below threshold repeatedly | Medium | Medium | Tune hyperparameters in `config/training.yaml`; verify preprocessing | Lower threshold only with trainer written approval (document in DECISIONS.md) |
| R-13 | Docker Desktop not running in WSL | Medium | Medium | Phase 2 validates Docker; document startup steps | Restart Docker Desktop; verify `docker info` in WSL |
| R-14 | Incomplete documentation at submission | Medium | Medium | Update docs each phase; TASKS.md screenshot column | Phase 24 dedicated doc sprint |
| R-15 | Team member absent near demo date | Medium | High | Cross-train stages; shared README; recorded rehearsal | Redistribute tasks in TASKS.md |

---

## Risk review schedule

- **Weekly standup:** review open risks
- **Before Azure spend:** review R-01
- **Before AKS (Phase 18):** review R-04, R-11
- **Before final demo:** review R-09, R-14
