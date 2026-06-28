"""Send alerts via Microsoft Teams webhook or log fallback."""

from __future__ import annotations

import json
import logging
from typing import Any

import httpx

from src.utils.env import get_env

logger = logging.getLogger(__name__)


def send_teams_message(title: str, body: str) -> bool:
    """Post a message to a Teams incoming webhook."""
    webhook_url = get_env("TEAMS_WEBHOOK_URL")
    if not webhook_url or "placeholder" in webhook_url:
        logger.warning("TEAMS_WEBHOOK_URL not configured — alert logged only")
        logger.info("ALERT [%s]: %s", title, body)
        return False

    payload = {
        "@type": "MessageCard",
        "@context": "http://schema.org/extensions",
        "summary": title,
        "themeColor": "FF0000",
        "title": title,
        "text": body,
    }

    response = httpx.post(webhook_url, json=payload, timeout=15.0)
    response.raise_for_status()
    logger.info("Teams alert sent: %s", title)
    return True


def send_quality_gate_alert(result: dict[str, Any]) -> bool:
    """Notify team when the model fails the quality gate."""
    title = "MLOps Quality Gate FAILED"
    body = (
        f"Model did not meet the required threshold.\n\n"
        f"Metric: {result.get('metric_name')}\n"
        f"Value: {result.get('metric_value')}\n"
        f"Threshold: {result.get('threshold')}\n"
        f"Pipeline stopped — no deployment."
    )
    return send_teams_message(title, body)


def send_drift_alert(report_summary: str) -> bool:
    """Notify team when Evidently detects data drift."""
    title = "MLOps Data Drift Detected"
    body = f"Evidently drift detection found issues:\n\n{report_summary}"
    return send_teams_message(title, body)
