"""Tests for training module."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import pandas as pd
import pytest

from src.data.ingest import ingest_raw_dataset
from src.data.preprocess import preprocess_dataset
from src.training.train import build_model, load_processed_data, train_model


@pytest.fixture()
def trained_artifacts(tmp_path: Path) -> dict:
    raw = tmp_path / "iris_raw.csv"
    processed = tmp_path / "iris_processed.csv"
    reference = tmp_path / "iris_reference.csv"
    model_path = tmp_path / "model.joblib"
    metrics_path = tmp_path / "metrics.json"

    ingest_raw_dataset(output_path=raw)
    preprocess_dataset(raw_path=raw, processed_path=processed, reference_path=reference)
    metrics = train_model(
        processed_path=processed,
        model_output=model_path,
        metrics_output=metrics_path,
    )
    return {
        "model_path": model_path,
        "metrics_path": metrics_path,
        "metrics": metrics,
        "processed": processed,
    }


def test_build_model_returns_random_forest() -> None:
    from sklearn.ensemble import RandomForestClassifier

    from src.utils.config import get_training_config

    model = build_model(get_training_config())
    assert isinstance(model, RandomForestClassifier)


def test_train_model_meets_quality_threshold(trained_artifacts: dict) -> None:
    assert trained_artifacts["metrics"]["weighted_f1"] >= 0.90


def test_train_model_writes_artifacts(trained_artifacts: dict) -> None:
    assert trained_artifacts["model_path"].exists()
    assert trained_artifacts["metrics_path"].exists()
    model = joblib.load(trained_artifacts["model_path"])
    assert hasattr(model, "predict")


def test_load_processed_data_shape(trained_artifacts: dict) -> None:
    x, y = load_processed_data(trained_artifacts["processed"])
    assert len(x) == 150
    assert len(y) == 150
