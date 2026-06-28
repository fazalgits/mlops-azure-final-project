"""Tests for FastAPI endpoints."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import pytest
from fastapi.testclient import TestClient
from sklearn.ensemble import RandomForestClassifier

from src.api.main import app
from src.data.ingest import build_iris_dataframe


@pytest.fixture()
def client_with_model(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    frame = build_iris_dataframe()
    x = frame[["sepal_length", "sepal_width", "petal_length", "petal_width"]]
    y = frame["species"]

    model = RandomForestClassifier(n_estimators=10, random_state=42)
    model.fit(x, y)

    model_path = tmp_path / "iris_model.joblib"
    metrics_path = tmp_path / "metrics.json"
    joblib.dump(model, model_path)
    metrics_path.write_text(json.dumps({"weighted_f1": 0.98}), encoding="utf-8")

    monkeypatch.setenv("MODEL_PATH", str(model_path))
    monkeypatch.setenv("MODEL_VERSION", "test-v1")

    from src.api import inference

    inference._model = None
    inference._model_metadata = {}

    return TestClient(app)


def test_health_endpoint(client_with_model: TestClient) -> None:
    response = client_with_model.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "healthy"
    assert "model_version" in body


def test_predict_endpoint(client_with_model: TestClient) -> None:
    payload = {
        "sepal_length": 5.1,
        "sepal_width": 3.5,
        "petal_length": 1.4,
        "petal_width": 0.2,
    }
    response = client_with_model.post("/predict", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert body["prediction"] in {"setosa", "versicolor", "virginica"}
    assert body["model_version"] == "test-v1"


def test_model_info_endpoint(client_with_model: TestClient) -> None:
    response = client_with_model.get("/model-info")
    assert response.status_code == 200
    assert "model_version" in response.json()
