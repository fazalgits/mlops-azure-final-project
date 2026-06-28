"""Application Insights telemetry helpers."""

from __future__ import annotations

import logging
import time
from contextlib import contextmanager
from typing import Any, Generator

from src.utils.env import get_env

logger = logging.getLogger(__name__)

_telemetry_initialized = False


def init_telemetry() -> None:
    """Configure Azure Monitor OpenTelemetry when connection string is set."""
    global _telemetry_initialized
    if _telemetry_initialized:
        return

    connection_string = get_env("APPLICATIONINSIGHTS_CONNECTION_STRING")
    if not connection_string or "placeholder" in connection_string:
        logger.info("Application Insights not configured — using local logging")
        return

    try:
        from azure.monitor.opentelemetry import configure_azure_monitor

        configure_azure_monitor(connection_string=connection_string)
        _telemetry_initialized = True
        logger.info("Application Insights telemetry initialized")
    except Exception as exc:
        logger.warning("Could not initialize Application Insights: %s", exc)


@contextmanager
def track_request(model_version: str) -> Generator[dict[str, Any], None, None]:
    """Context manager to log request latency and outcome."""
    context: dict[str, Any] = {"model_version": model_version, "status": "ok"}
    start = time.perf_counter()
    try:
        yield context
    except Exception as exc:
        context["status"] = "error"
        context["error"] = str(exc)
        raise
    finally:
        context["latency_ms"] = round((time.perf_counter() - start) * 1000, 2)
        logger.info(
            "request model_version=%s status=%s latency_ms=%s prediction=%s",
            context.get("model_version"),
            context.get("status"),
            context.get("latency_ms"),
            context.get("prediction"),
        )
