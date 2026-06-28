"""Load YAML configuration files from the config/ directory."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_DIR = PROJECT_ROOT / "config"


def load_yaml(relative_path: str) -> dict[str, Any]:
    """Load a YAML file relative to the config/ directory.

    Args:
        relative_path: Path inside config/, e.g. ``project.yaml``.

    Returns:
        Parsed YAML content as a dictionary.

    Raises:
        FileNotFoundError: If the config file does not exist.
    """
    config_path = CONFIG_DIR / relative_path
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with config_path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def get_project_config() -> dict[str, Any]:
    """Return project and dataset settings from config/project.yaml."""
    return load_yaml("project.yaml")


def get_training_config() -> dict[str, Any]:
    """Return training settings from config/training.yaml."""
    return load_yaml("training.yaml")


def get_deployment_config() -> dict[str, Any]:
    """Return deployment settings from config/deployment.yaml."""
    return load_yaml("deployment.yaml")


def get_models_dir() -> Path:
    """Return the models output directory."""
    path = PROJECT_ROOT / "models"
    path.mkdir(parents=True, exist_ok=True)
    return path


def resolve_data_path(relative_path: str) -> Path:
    """Resolve a path relative to the repository root."""
    return PROJECT_ROOT / relative_path

