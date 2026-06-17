#!/usr/bin/env python3
"""Validate local Python environment for the MLOps Azure project."""

from __future__ import annotations

import importlib
import platform
import sys
from pathlib import Path

MIN_PYTHON = (3, 11)

REQUIRED_PACKAGES = [
    "numpy",
    "pandas",
    "sklearn",
    "yaml",
    "dotenv",
    "fastapi",
    "pytest",
]

REQUIRED_PATHS = [
    "config/project.yaml",
    "config/training.yaml",
    "requirements.txt",
    "requirements-dev.txt",
    "pytest.ini",
    "pyproject.toml",
]


def check_python_version() -> None:
    """Ensure Python 3.11 or newer is active."""
    current = sys.version_info[:3]
    if current[:2] < MIN_PYTHON:
        raise SystemExit(
            f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ required; "
            f"found {platform.python_version()}"
        )
    print(f"[OK] Python version: {platform.python_version()}")


def check_project_root() -> Path:
    """Confirm the script is run from the repository root."""
    root = Path(__file__).resolve().parent.parent
    if not (root / "README.md").exists():
        raise SystemExit(
            "Run this script from the project root:\n"
            "  python scripts/validate_environment.py"
        )
    print(f"[OK] Project root: {root}")
    return root


def check_required_files(root: Path) -> None:
    """Verify key configuration files exist."""
    missing = [path for path in REQUIRED_PATHS if not (root / path).exists()]
    if missing:
        raise SystemExit("Missing required files:\n  - " + "\n  - ".join(missing))
    print(f"[OK] Required files present ({len(REQUIRED_PATHS)} checked)")


def check_imports() -> None:
    """Verify core packages can be imported."""
    failed: list[str] = []
    for package in REQUIRED_PACKAGES:
        try:
            importlib.import_module(package)
            print(f"[OK] Import: {package}")
        except ImportError:
            failed.append(package)

    if failed:
        raise SystemExit(
            "Missing Python packages:\n  - "
            + "\n  - ".join(failed)
            + "\n\nInstall with:\n  pip install -r requirements-dev.txt"
        )


def check_dataset_config(root: Path) -> None:
    """Confirm Iris dataset is configured."""
    import yaml

    config_path = root / "config" / "project.yaml"
    with config_path.open(encoding="utf-8") as handle:
        config = yaml.safe_load(handle)

    dataset_name = config.get("dataset", {}).get("name")
    if dataset_name != "iris":
        raise SystemExit(f"Expected dataset 'iris' in config/project.yaml; found {dataset_name!r}")
    print("[OK] Dataset configured: iris")


def main() -> None:
    """Run all environment checks."""
    print("Validating MLOps Azure local environment...\n")
    check_python_version()
    root = check_project_root()
    check_required_files(root)
    check_imports()
    check_dataset_config(root)
    print("\nAll checks passed. Environment is ready for Phase 2+")


if __name__ == "__main__":
    main()
