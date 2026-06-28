"""Tests for OpenRouter report generation."""

from __future__ import annotations

from unittest.mock import patch

from src.llm.generate_evaluation_report import _fallback_report, build_evaluation_prompt


def test_build_evaluation_prompt_contains_metrics() -> None:
    metadata = {
        "model_version": "1",
        "f1_score": 0.95,
        "baseline_f1": 0.90,
        "quality_gate_result": "PASSED",
        "dataset_hash": "abc123",
        "training_params": {"n_estimators": 100},
        "warnings": "None",
    }
    prompt = build_evaluation_prompt(metadata)
    assert "0.95" in prompt
    assert "PASSED" in prompt


def test_fallback_report_offline() -> None:
    text = _fallback_report({"model_version": "1", "f1_score": 0.95, "quality_gate_result": "PASSED", "dataset_hash": "x"})
    assert "Offline Fallback" in text
    assert "0.95" in text
