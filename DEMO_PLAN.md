# Demo Plan — Final Presentation (6 July 2026)

## Demo length (suggested)

20–25 minutes presentation + 10 minutes Q&A

## Audience

Trainer + evaluators expecting live end-to-end MLOps proof

---

## Pre-demo checklist (night before)

- [ ] All Azure resources running that demo needs (ACI or AKS, App Insights)
- [ ] GitHub Secrets configured (no expired SP secret)
- [ ] `main` branch green
- [ ] Shifted drift data file ready to inject
- [ ] Teams webhook channel open on screen
- [ ] OpenRouter key valid and token budget remaining
- [ ] Backup screenshots if live steps fail (R-09)
- [ ] Cleanup scheduled within 24 hours after demo

---

## Live demo script (in order)

### 1. Introduce architecture (2 min)

- Show `docs/architecture/` diagram
- Explain: PR → CI → train → gate → register → Docker → ACI → approve → AKS → monitor → drift → LLM report

### 2. Trigger CI from a commit (3 min)

- Make a small visible change (e.g. comment in training config)
- Push to feature branch → open PR
- Show pytest + coverage ≥ 70% passing
- Merge to `main`

### 3. Main pipeline — train and gate (5 min)

- Show GitHub Actions `train-and-stage.yml` running
- Show MLflow metrics in Azure ML studio
- Explain quality gate with numbers, e.g.:

```text
Required F1: 0.85
Actual F1: 0.91
Result: PASSED
```

- If time: show a **failed** run recording (screenshot or pre-recorded) where pipeline stopped

### 4. Model registry and OpenRouter report (2 min)

- Show registered model tags: version, F1, dataset hash, git commit
- Open generated Markdown report in `reports/model-cards/`

### 5. Staging deployment (3 min)

- Show ACR image tag `model-v3-a1b2c3d` (example)
- Show ACI staging URL
- Call `GET /health` and `POST /predict` with real feature payload

### 6. Production approval gate (1 min)

- Show GitHub `production` environment waiting for trainer reviewer
- Trainer approves → `production-deploy.yml` runs

### 7. AKS production (3 min)

- Show same image tag deployed to AKS (not a rebuild)
- Hit production `/predict`
- Show `GET /model-info`

### 8. Monitoring (2 min)

- Azure Monitor / Application Insights: request count, latency, failures
- Run a saved KQL query live

### 9. Drift detection and alert (3 min)

- Run drift workflow or show scheduled run
- Open Evidently HTML report in `reports/drift/`
- Inject or load shifted data → show Teams alert firing

### 10. Rollback (2 min — if time)

- Redeploy previous image tag
- Confirm `/model-info` shows older version

### 11. Close (1 min)

- Lessons learned
- Mention cleanup plan and cost control

---

## Who speaks (example split)

| Section | Speaker |
|---------|---------|
| Architecture | Dev A |
| CI / quality gate | Dev B |
| Deploy ACI/AKS | Dev C |
| Monitoring / drift / OpenRouter | Dev D |

---

## Backup plan if live Azure fails

1. Walk through GitHub Actions logs from last green run
2. Show screenshots in `docs/screenshots/`
3. Call locally hosted FastAPI with same model artifact
4. Explain blocker and recovery steps honestly

---

## Q&A preparation

Be ready to explain:

- Why F1 and chosen threshold
- How secrets are stored
- What happens when quality gate fails
- How rollback works
- How drift is detected
- Why OpenRouter adds value (not hello-world)
- How to delete all Azure resources

---

## Post-demo actions

1. Run cleanup script (Phase 26)
2. Export final evidence table to README
3. Tag Git release `demo-2026-07-06` (optional)
