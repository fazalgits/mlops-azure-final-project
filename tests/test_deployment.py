"""Tests for container, deployment, monitoring, and utilities."""

from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from src.container.build_image import build_image_tag
from src.data.version_data import compute_file_hash
from src.monitoring.drift_detection import simulate_drift
from src.monitoring.send_alert import send_quality_gate_alert
from src.training.register_model import build_model_tags


def test_build_image_tag_format() -> None:
    tag = build_image_tag("3", "a1b2c3d4e5f6")
    assert tag == "model-v3-a1b2c3d"


def test_compute_file_hash_stable(tmp_path: Path) -> None:
    file_path = tmp_path / "sample.txt"
    file_path.write_text("hello", encoding="utf-8")
    assert compute_file_hash(file_path) == compute_file_hash(file_path)


def test_build_model_tags() -> None:
    tags = build_model_tags("2", 0.91, "abc123", "deadbeef", "staging")
    assert tags["model_version"] == "2"
    assert tags["f1_score"] == "0.9100"
    assert tags["dataset_hash"] == "abc123"


def test_simulate_drift_changes_values() -> None:
    frame = pd.DataFrame({"petal_length": [1.0], "petal_width": [0.5]})
    shifted = simulate_drift(frame)
    assert shifted["petal_length"].iloc[0] != 1.0


def test_send_alert_without_webhook(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TEAMS_WEBHOOK_URL", raising=False)
    result = send_quality_gate_alert({"metric_name": "f1", "metric_value": 0.5, "threshold": 0.9})
    assert result is False


def test_smoke_test_mocked() -> None:
    from src.deployment.smoke_test import smoke_test

    mock_response = MagicMock()
    mock_response.json.return_value = {"status": "healthy"}
    mock_response.raise_for_status = MagicMock()

    predict_response = MagicMock()
    predict_response.json.return_value = {"prediction": "setosa", "model_version": "1"}
    predict_response.raise_for_status = MagicMock()

    info_response = MagicMock()
    info_response.json.return_value = {"model_version": "1"}
    info_response.raise_for_status = MagicMock()

    with patch("src.deployment.smoke_test.httpx.get", side_effect=[mock_response, info_response]):
        with patch("src.deployment.smoke_test.httpx.post", return_value=predict_response):
            results = smoke_test("http://localhost:8000", retries=1)
    assert results["health"] is True
    assert results["predict"] is True
