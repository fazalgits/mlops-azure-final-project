#!/usr/bin/env python3
"""Check drift report and send Teams alert if drift was detected."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from src.monitoring.drift_detection import run_drift_detection
from src.monitoring.send_alert import send_drift_alert


def main() -> None:
    result = run_drift_detection(simulate=True)
    if result.get("drift_detected"):
        send_drift_alert(str(result.get("summary", "Drift detected")))
        sys.exit(0)
    print("No drift detected")


if __name__ == "__main__":
    main()
