"""Tests for inference helpers."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import pytest
from sklearn.ensemble import RandomForestClassifier

from src.api.inference import get_model_version, load_model, predict_species
from src.api.schemas import IrisFeatures
from src.data.ingest import build_iris_dataframe


def test_predict_species(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    frame = build_iris_dataframe()
    x = frame[["sepal_length", "sepal_width", "petal_length", "petal_width"]]
    y = frame["species"]
    model = RandomForestClassifier(n_estimators=10, random_state=42)
    model.fit(x, y)

    model_path = tmp_path / "model.joblib"
    joblib.dump(model, model_path)
    monkeypatch.setenv("MODEL_PATH", str(model_path))

    from src.api import inference

    inference._model = None

    features = IrisFeatures(
        sepal_length=5.1, sepal_width=3.5, petal_length=1.4, petal_width=0.2
    )
    assert predict_species(features) == "setosa"


def test_get_model_version_default(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MODEL_VERSION", "42")
    from src.api import inference
    from src.utils import config as config_module

    registry_dir = tmp_path / "registry"
    registry_dir.mkdir()
    monkeypatch.setattr(
        inference,
        "resolve_data_path",
        lambda rel: registry_dir if rel == "models/registry" else config_module.PROJECT_ROOT / rel,
    )
    inference._model_metadata = {}
    assert get_model_version() == "42"
