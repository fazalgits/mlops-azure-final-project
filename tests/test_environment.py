"""Smoke tests for project configuration (Phase 2)."""

from __future__ import annotations

from pathlib import Path

import yaml


def test_project_yaml_exists_and_names_iris() -> None:
    """Project config should exist and define the Iris dataset."""
    config_path = Path("config/project.yaml")
    assert config_path.exists(), "config/project.yaml is missing"

    with config_path.open(encoding="utf-8") as handle:
        config = yaml.safe_load(handle)

    assert config["dataset"]["name"] == "iris"
    assert len(config["dataset"]["feature_columns"]) == 4


def test_training_yaml_quality_gate_threshold() -> None:
    """Training config should define the approved F1 threshold."""
    config_path = Path("config/training.yaml")
    assert config_path.exists(), "config/training.yaml is missing"

    with config_path.open(encoding="utf-8") as handle:
        config = yaml.safe_load(handle)

    assert config["evaluation"]["quality_gate_threshold"] == 0.90
