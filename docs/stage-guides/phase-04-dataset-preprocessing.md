# Phase 4 — Dataset Selection and Preprocessing

## What This Phase Does

Downloads the **Iris** dataset, saves a raw CSV, cleans/validates it, and writes processed + reference CSV files your team will use for training and drift detection.

## Why It Exists

Every later step (training, API, Azure Blob, DVC) needs clean, consistent data files with the same column names.

## Files Involved

| File | Purpose |
| ---- | ------- |
| `src/data/ingest.py` | Load Iris from scikit-learn → `data/raw/iris_raw.csv` |
| `src/data/preprocess.py` | Validate and clean → `data/processed/` and `data/reference/` |
| `src/utils/config.py` | Read `config/project.yaml` |
| `tests/test_preprocessing.py` | Automated tests |
| `config/project.yaml` | Feature names and file paths |

## Commands

```text
Run in: Terminal in VS Code (activate .venv first)
```

```bash
cd ~/mlops-azure-final-project
source .venv/bin/activate
```

### Step 1 — Create a feature branch (team workflow)

```bash
git checkout main
git pull origin main
git checkout -b feature/phase4-iris-preprocessing
```

### Step 2 — Ingest raw Iris data

```bash
python -m src.data.ingest
```

Expected:

```text
INFO: Wrote 150 rows to .../data/raw/iris_raw.csv
Raw dataset saved to: .../data/raw/iris_raw.csv
```

### Step 3 — Preprocess data

```bash
python -m src.data.preprocess
```

Expected:

```text
Processed dataset saved to: .../data/processed/iris_processed.csv
Reference dataset saved to: .../data/reference/iris_reference.csv
```

### Step 4 — Run tests

```bash
pytest tests/test_preprocessing.py -v
```

Expected: `4 passed`

### Step 5 — Commit and push (Pull Request to main)

```bash
git add src/ tests/test_preprocessing.py docs/stage-guides/phase-04-dataset-preprocessing.md
git commit -m "Add Iris dataset ingestion and preprocessing"
git push -u origin feature/phase4-iris-preprocessing
```

Open a Pull Request on GitHub → merge to `main` when tests pass.

## Screenshot

Save terminal output from ingest + preprocess as:

`docs/screenshots/03-phase4-preprocessing.png`

## Common Errors

| Error | Fix |
| ----- | --- |
| `ModuleNotFoundError: src` | Run from project root with venv active |
| `Raw dataset not found` | Run `python -m src.data.ingest` first |
| `git pull` fails | Normal if teammates have not pushed yet |

## Security and Cost

- No Azure resources
- No secrets required
- Raw/processed CSV files stay local until Phase 5 (DVC + Blob)

## Next Phase

Phase 5 — Azure Blob Storage and DVC data versioning (requires Azure approval).
