#!/usr/bin/env python3
"""One-command setup: install deps, train model, run tests, start API."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(cmd: list[str]) -> None:
    print(f"\n>>> {' '.join(cmd)}")
    subprocess.run(cmd, cwd=ROOT, check=True)


def main() -> None:
    python = sys.executable
    run([python, "-m", "pip", "install", "-q", "-r", "requirements-dev.txt"])
    run([python, "-m", "src.data.ingest"])
    run([python, "-m", "src.data.preprocess"])
    run([python, "-m", "src.training.train"])
    run([python, "-m", "src.training.evaluate"])
    run([python, "-m", "src.training.register_model"])
    run([python, "-m", "src.llm.generate_evaluation_report"])
    run([python, "-m", "pytest", "--cov=src", "--cov-fail-under=70", "-q"])
    print("\n" + "=" * 60)
    print("SUCCESS — Project is ready.")
    print("Start API:  uvicorn src.api.main:app --host 127.0.0.1 --port 8000 --reload")
    print("Open docs:  http://127.0.0.1:8000/docs")
    print("=" * 60)
    print("\nKeep the uvicorn terminal OPEN while using Safari.")


if __name__ == "__main__":
    main()
