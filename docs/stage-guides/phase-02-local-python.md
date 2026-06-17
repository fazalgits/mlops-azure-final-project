# Phase 2 — Local Python Environment

## What This Phase Does

Sets up Python 3.11, a virtual environment, pinned dependencies, and a validation script so every later phase runs on a consistent machine.

## Why It Exists

Without a locked environment, "it works on my laptop" breaks CI and Azure. Phase 2 creates one standard setup for you and GitHub Actions.

## Files Created or Changed

| File | Purpose |
| ---- | ------- |
| `pyproject.toml` | Project metadata, pytest/coverage/ruff settings |
| `requirements.txt` | Runtime Python packages |
| `requirements-dev.txt` | Testing and lint tools |
| `pytest.ini` | pytest and coverage configuration |
| `config/project.yaml` | Iris dataset and path settings |
| `config/training.yaml` | Training hyperparameters and F1 ≥ 0.90 gate |
| `scripts/validate_environment.py` | Checks Python version, files, imports |
| `tests/test_environment.py` | Small config smoke tests |

## Commands

All commands assume you are in the project root:

```bash
cd ~/mlops-azure-final-project
```

### 1. Check Python 3.11

```bash
python3 --version
```

Expected: `Python 3.11.x` or newer.

### 2. Create virtual environment

```bash
python3 -m venv .venv
```

Creates an isolated `.venv/` folder (Git ignores it).

### 3. Activate virtual environment

**macOS / Linux / WSL:**

```bash
source .venv/bin/activate
```

**Windows PowerShell (if not using WSL):**

```powershell
.venv\Scripts\Activate.ps1
```

Your prompt should show `(.venv)`.

### 4. Upgrade pip and install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
```

This may take several minutes (many Azure/ML packages).

### 5. Run environment validation

```bash
python scripts/validate_environment.py
```

Expected ending: `All checks passed. Environment is ready for Phase 2+`

### 6. Run smoke tests

```bash
pytest tests/test_environment.py -v
```

Expected: `2 passed`

## Screenshot

Save terminal output showing Python version + validation success as:

`docs/screenshots/01-phase2-python-env.png`

## Common Errors

| Error | Fix |
| ----- | --- |
| `Python 3.11+ required` | Install Python 3.11; on Mac: `brew install python@3.11` |
| `pip: command not found` | Use `python -m pip` instead |
| Import errors after install | Ensure venv is activated (`which python` should point inside `.venv`) |
| Permission denied on `.venv` | Delete `.venv` and recreate |

## Security and Cost

- **No Azure resources** in this phase
- **No secrets** required yet
- Do not create `.env` until you have real Azure values (Phase 5+)

## Next Phase

Phase 3 — GitHub repository setup, branch protection, and remote push.
