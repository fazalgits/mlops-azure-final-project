"""Additional tests for coverage and utility modules."""

from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from src.data.version_data import compute_file_hash, ingest_and_version
from src.monitoring.telemetry import init_telemetry, track_request
from src.training.register_model import build_model_tags, register_model_local
from src.utils.config import get_deployment_config, get_project_config, get_training_config, resolve_data_path
from src.utils.env import get_env, get_float_env


def test_config_loaders() -> None:
    assert get_project_config()["dataset"]["name"] == "iris"
    assert get_training_config()["evaluation"]["quality_gate_threshold"] == 0.90
    assert get_deployment_config()["deployment"]["image_name"] == "mlops-model"


def test_resolve_data_path() -> None:
    path = resolve_data_path("data/raw")
    assert path.name == "raw"


def test_env_helpers(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TEST_FLOAT", "0.85")
    assert get_float_env("TEST_FLOAT", 0.5) == 0.85
    assert get_float_env("MISSING_FLOAT", 0.9) == 0.9
    monkeypatch.setenv("TEST_VAR", "hello")
    assert get_env("TEST_VAR") == "hello"


def test_register_model_local(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    model_path = tmp_path / "model.joblib"
    model_path.write_text("fake", encoding="utf-8")
    registry_dir = tmp_path / "registry"
    monkeypatch.setattr(
        "src.training.register_model.resolve_data_path",
        lambda rel: registry_dir if rel == "models/registry" else tmp_path / rel.name,
    )
    tags = build_model_tags("1", 0.95, "abc", "sha1", "staging")
    output = register_model_local("1", tags, model_path)
    assert output.exists()
    data = json.loads(output.read_text(encoding="utf-8"))
    assert data["tags"]["model_version"] == "1"


def test_ingest_and_version_without_dvc(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "src.data.version_data.ingest_raw_dataset",
        lambda output_path=None: tmp_path / "raw.csv",
    )
    monkeypatch.setattr(
        "src.data.version_data.preprocess_dataset",
        lambda **kwargs: (tmp_path / "proc.csv", tmp_path / "ref.csv"),
    )
    for name in ("raw.csv", "proc.csv", "ref.csv"):
        (tmp_path / name).write_text("data", encoding="utf-8")

    result = ingest_and_version(use_dvc=False, upload_blob=False)
    assert "raw_hash" in result
    assert "processed_hash" in result


def test_init_telemetry_no_connection_string(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("APPLICATIONINSIGHTS_CONNECTION_STRING", raising=False)
    init_telemetry()


def test_track_request_context() -> None:
    with track_request("v1") as ctx:
        ctx["prediction"] = "setosa"
    assert ctx["status"] == "ok"
    assert "latency_ms" in ctx


def test_build_image_tag() -> None:
    from src.container.build_image import build_image_tag

    assert build_image_tag("2", "abcdef1") == "model-v2-abcdef1"
