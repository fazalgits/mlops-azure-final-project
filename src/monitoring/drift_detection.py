"""Evidently AI drift detection for Iris features."""

from __future__ import annotations

import json
import logging
from pathlib import Path

import pandas as pd
from evidently.metric_preset import DataDriftPreset
from evidently.report import Report

from src.utils.config import get_project_config, resolve_data_path

logger = logging.getLogger(__name__)


def load_reference_and_current(
    reference_path: Path | None = None,
    current_path: Path | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load reference (training) and current (production/simulated) datasets."""
    config = get_project_config()
    dataset = config["dataset"]
    paths = config["paths"]
    feature_columns = dataset["feature_columns"]

    if reference_path is None:
        reference_path = resolve_data_path(paths["data_reference"]) / dataset["reference_filename"]
    if current_path is None:
        current_path = resolve_data_path(paths["data_processed"]) / dataset["processed_filename"]

    reference = pd.read_csv(reference_path)[feature_columns]
    current = pd.read_csv(current_path)[feature_columns]
    return reference, current


def simulate_drift(current: pd.DataFrame) -> pd.DataFrame:
    """Shift petal measurements to demonstrate drift for demos."""
    shifted = current.copy()
    shifted["petal_length"] = shifted["petal_length"] * 1.35 + 0.5
    shifted["petal_width"] = shifted["petal_width"] * 1.25 + 0.3
    return shifted


def run_drift_detection(
    reference_path: Path | None = None,
    current_path: Path | None = None,
    simulate: bool = False,
    output_dir: Path | None = None,
) -> dict[str, object]:
    """Generate Evidently drift report comparing reference vs current data."""
    reference, current = load_reference_and_current(reference_path, current_path)
    if simulate:
        current = simulate_drift(current)

    report = Report(metrics=[DataDriftPreset()])
    report.run(reference_data=reference, current_data=current)

    if output_dir is None:
        output_dir = resolve_data_path("reports/drift")
    output_dir.mkdir(parents=True, exist_ok=True)

    html_path = output_dir / "drift_report.html"
    json_path = output_dir / "drift_report.json"

    report.save_html(str(html_path))
    report_dict = report.as_dict()
    json_path.write_text(json.dumps(report_dict, indent=2, default=str), encoding="utf-8")

    drift_detected = _extract_drift_flag(report_dict)
    summary = f"Drift detected: {drift_detected}. Report: {html_path}"

    logger.info(summary)
    return {
        "drift_detected": drift_detected,
        "html_report": str(html_path),
        "json_report": str(json_path),
        "summary": summary,
    }


def _extract_drift_flag(report_dict: dict) -> bool:
    """Parse Evidently report JSON for dataset drift flag."""
    metrics = report_dict.get("metrics", [])
    for metric in metrics:
        if metric.get("metric") == "DatasetDriftMetric":
            result = metric.get("result", {})
            return bool(result.get("dataset_drift"))
    return False


def main() -> None:
    """CLI entry point for drift detection."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    simulate = True  # demo-friendly default
    result = run_drift_detection(simulate=simulate)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
