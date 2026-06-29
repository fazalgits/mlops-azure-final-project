"""Tests for drift detection and alerts."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

from src.monitoring.drift_detection import simulate_drift, _extract_drift_flag
from src.monitoring.send_alert import send_drift_alert, send_teams_message


def test_extract_drift_flag_true() -> None:
    report = {"metrics": [{"metric": "DatasetDriftMetric", "result": {"dataset_drift": True}}]}
    assert _extract_drift_flag(report) is True


def test_extract_drift_flag_false() -> None:
    assert _extract_drift_flag({"metrics": []}) is False


def test_send_drift_alert_logs_without_webhook(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("TEAMS_WEBHOOK_URL", raising=False)
    assert send_drift_alert("test drift") is False


def test_simulate_drift_changes_petal_columns() -> None:
    frame = pd.DataFrame({"petal_length": [1.0], "petal_width": [0.2]})
    shifted = simulate_drift(frame)
    assert shifted["petal_length"].iloc[0] != 1.0
