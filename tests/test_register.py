"""Tests for register and evaluate modules."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

import pytest

from src.training.evaluate import evaluate_quality_gate, save_evaluation_report
from src.training.register_model import build_model_tags, register_approved_model


def test_evaluate_quality_gate_messages() -> None:
    passed = evaluate_quality_gate({"weighted_f1": 0.95}, threshold=0.90)
    failed = evaluate_quality_gate({"weighted_f1": 0.50}, threshold=0.90)
    assert "PASSED" in passed.message
    assert "FAILED" in failed.message


def test_save_evaluation_report(tmp_path: Path) -> None:
    result = evaluate_quality_gate({"weighted_f1": 0.95}, threshold=0.90)
    path = save_evaluation_report(result, output_dir=tmp_path)
    assert path.exists()


def test_register_approved_model_local(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    model_path = tmp_path / "iris_model.joblib"
    processed_path = tmp_path / "iris_processed.csv"
    model_path.write_text("model", encoding="utf-8")
    processed_path.write_text("sepal_length,sepal_width,petal_length,petal_width,species\n1,1,1,1,setosa", encoding="utf-8")

    monkeypatch.setattr(
        "src.training.register_model.evaluate_quality_gate",
        lambda: evaluate_quality_gate({"weighted_f1": 0.95}, threshold=0.90),
    )
    monkeypatch.setattr(
        "src.training.register_model.resolve_data_path",
        lambda rel: tmp_path / "registry" if rel == "models/registry" else (
            processed_path if "processed" in rel else model_path
        ),
    )
    monkeypatch.setattr(
        "src.training.register_model.get_project_config",
        lambda: {
            "dataset": {"processed_filename": "iris_processed.csv"},
            "paths": {"data_processed": "data/processed"},
        },
    )
    monkeypatch.setattr("src.training.register_model.compute_file_hash", lambda p: "hash123")

    info = register_approved_model(model_version="9", use_azure=False)
    assert info["model_version"] == "9"
    assert info["tags"]["dataset_hash"] == "hash123"
