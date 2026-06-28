"""Tests for quality gate evaluation."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from src.training.evaluate import EvaluationResult, evaluate_quality_gate, run_quality_gate


def test_evaluate_quality_gate_pass() -> None:
    result = evaluate_quality_gate(metrics={"weighted_f1": 0.95}, threshold=0.90)
    assert result.passed is True
    assert "PASSED" in result.message


def test_evaluate_quality_gate_fail() -> None:
    result = evaluate_quality_gate(metrics={"weighted_f1": 0.70}, threshold=0.90)
    assert result.passed is False
    assert "FAILED" in result.message


def test_run_quality_gate_writes_report(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "src.training.evaluate.load_metrics",
        lambda metrics_path=None: {"weighted_f1": 0.95},
    )
    monkeypatch.setattr(
        "src.training.evaluate.save_evaluation_report",
        lambda result, output_dir=None: tmp_path / "report.json",
    )
    result = run_quality_gate(notify_on_failure=False)
    assert isinstance(result, EvaluationResult)
    assert result.passed
