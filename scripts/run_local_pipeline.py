#!/usr/bin/env python3
"""Run the full local MLOps pipeline (no Azure required)."""

from __future__ import annotations

import json
import logging
import subprocess
import sys

logger = logging.getLogger(__name__)

STEPS = [
    ("Ingest data", [sys.executable, "-m", "src.data.ingest"]),
    ("Preprocess data", [sys.executable, "-m", "src.data.preprocess"]),
    ("Train model", [sys.executable, "-m", "src.training.train"]),
    ("Quality gate", [sys.executable, "-m", "src.training.evaluate"]),
    ("Register model", [sys.executable, "-m", "src.training.register_model"]),
    ("OpenRouter report", [sys.executable, "-m", "src.llm.generate_evaluation_report"]),
    ("Drift detection demo", [sys.executable, "-m", "src.monitoring.drift_detection"]),
]


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    for name, cmd in STEPS:
        logger.info("=== %s ===", name)
        subprocess.run(cmd, check=True)
    print("\nLocal pipeline completed successfully.")


if __name__ == "__main__":
    main()
