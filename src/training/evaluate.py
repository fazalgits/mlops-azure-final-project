"""Model quality gate evaluation and failure notifications."""

from __future__ import annotations

import json
import logging
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from src.monitoring.send_alert import send_quality_gate_alert
from src.utils.config import get_training_config, resolve_data_path
from src.utils.env import get_float_env

logger = logging.getLogger(__name__)


@dataclass
class EvaluationResult:
    """Result of a quality gate check."""

    passed: bool
    metric_name: str
    metric_value: float
    threshold: float
    message: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "passed": self.passed,
            "metric_name": self.metric_name,
            "metric_value": self.metric_value,
            "threshold": self.threshold,
            "message": self.message,
        }


def load_metrics(metrics_path: Path | None = None) -> dict[str, Any]:
    """Load metrics JSON produced by training."""
    if metrics_path is None:
        metrics_path = resolve_data_path("models/metrics.json")
    if not metrics_path.exists():
        raise FileNotFoundError(f"Metrics file not found: {metrics_path}")
    return json.loads(metrics_path.read_text(encoding="utf-8"))


def evaluate_quality_gate(
    metrics: dict[str, Any] | None = None,
    threshold: float | None = None,
) -> EvaluationResult:
    """Compare model F1 score against the configured quality gate."""
    training_config = get_training_config()
    eval_cfg = training_config["evaluation"]

    if metrics is None:
        metrics = load_metrics()
    if threshold is None:
        threshold = get_float_env(
            "QUALITY_GATE_F1_THRESHOLD",
            float(eval_cfg["quality_gate_threshold"]),
        )

    metric_name = eval_cfg.get("primary_metric", "weighted_f1")
    metric_value = float(metrics.get("weighted_f1", 0.0))
    passed = metric_value >= threshold

    if passed:
        message = (
            f"Required F1 score: {threshold:.2f}\n"
            f"New model F1 score: {metric_value:.2f}\n"
            f"Result: PASSED\n"
            f"Action: Register model and continue deployment"
        )
    else:
        message = (
            f"Required F1 score: {threshold:.2f}\n"
            f"New model F1 score: {metric_value:.2f}\n"
            f"Result: FAILED\n"
            f"Action: Stop deployment and send notification"
        )

    return EvaluationResult(
        passed=passed,
        metric_name=metric_name,
        metric_value=metric_value,
        threshold=threshold,
        message=message,
    )


def save_evaluation_report(result: EvaluationResult, output_dir: Path | None = None) -> Path:
    """Write evaluation result to reports/evaluation/."""
    if output_dir is None:
        output_dir = resolve_data_path("reports/evaluation")
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "quality_gate_result.json"
    report_path.write_text(json.dumps(result.to_dict(), indent=2), encoding="utf-8")
    return report_path


def run_quality_gate(notify_on_failure: bool = True) -> EvaluationResult:
    """Run evaluation gate; notify and exit non-zero on failure."""
    result = evaluate_quality_gate()
    save_evaluation_report(result)
    print(result.message)

    if not result.passed and notify_on_failure:
        send_quality_gate_alert(result.to_dict())

    return result


def main() -> None:
    """CLI entry point — exits with code 1 if quality gate fails."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    result = run_quality_gate()
    if not result.passed:
        sys.exit(1)


if __name__ == "__main__":
    main()
