# Phase 1 — Planning and Architecture

## What this phase covers

Planning only. No training code, no Azure deployments, no secrets.

## Deliverables created

- `PROJECT_PLAN.md`
- `ARCHITECTURE.md`
- `DECISIONS.md`
- `TASKS.md`
- `RISK_REGISTER.md`
- `COST_PLAN.md`
- `DEMO_PLAN.md`
- Repository folder skeleton
- `.gitignore`, `.env.example`, this guide

## Dataset comparison (choose one)

### Option A — Breast Cancer Wisconsin (Diagnostic) ⭐ Recommended

| Topic | Detail |
|-------|--------|
| **What it predicts** | Malignant (cancer) vs benign tumor |
| **Input features** | 30 numeric measurements from fine needle aspirate (e.g. radius, texture, perimeter) |
| **Target** | `target`: 0 = malignant, 1 = benign (sklearn convention — we will document clearly) |
| **Recommended metric** | **F1 score** (binary classification) |
| **Recommended threshold** | **F1 ≥ 0.85** on stratified test split |
| **Advantages** | Small (~569 rows), no missing values, loads via `sklearn.datasets.load_breast_cancer`, trains in seconds, easy API payload (30 floats), strong MLOps demo without distraction |
| **Possible problems** | Medical context — avoid logging patient-like identifiers (not an issue here); class balance is moderate (~63% benign) |

---

### Option B — Wine Quality (White Wine, UCI)

| Topic | Detail |
|-------|--------|
| **What it predicts** | Whether wine is **good** (quality score ≥ 7) vs not good (< 7) |
| **Input features** | Fixed acidity, volatile acidity, citric acid, residual sugar, chlorides, etc. (11 features) |
| **Target** | Binary `good_wine`: 0 or 1 |
| **Recommended metric** | **F1 score** |
| **Recommended threshold** | **F1 ≥ 0.75** (harder due to imbalance) |
| **Advantages** | Realistic tabular data, easy to explain to non-medical audience, good for drift demos (shift acidity distribution) |
| **Possible problems** | Must download CSV; original target is 0–10 — requires binarization step; class imbalance |

---

### Option C — Bank Marketing (UCI)

| Topic | Detail |
|-------|--------|
| **What it predicts** | Will the client subscribe to a term deposit? (`yes` / `no`) |
| **Input features** | Mixed numeric + categorical (age, job, marital, duration, campaign, etc.) |
| **Target** | `subscribed`: 0 or 1 |
| **Recommended metric** | **F1 score** (not accuracy — dataset is imbalanced) |
| **Recommended threshold** | **F1 ≥ 0.60** |
| **Advantages** | Very realistic business ML problem; impressive story for demo |
| **Possible problems** | Needs encoding for categoricals (more preprocessing code); imbalance makes high F1 harder; more columns = longer API schema |

---

## Recommendation

**Breast Cancer Wisconsin** — fastest path to a working, compliant pipeline with fewer preprocessing bugs while still looking professional.

## Screenshot for Phase 1

Save to `docs/screenshots/phase-01-repo-structure.png`:

- VS Code Explorer showing top-level folders and planning files

Optional: `phase-01-decisions-pending.png` showing `DECISIONS.md` D-003 pending.

## Phase 1 completion criteria

- [x] Planning documents created
- [x] Repository skeleton created
- [ ] Dataset approved (D-003)
- [ ] Architecture approved
- [ ] Development OS confirmed (D-017)
