"""HTTP smoke tests for staging and production API endpoints."""

from __future__ import annotations

import logging
import sys
import time

import httpx

from src.utils.config import get_deployment_config
from src.utils.env import get_env

logger = logging.getLogger(__name__)


def smoke_test(base_url: str, retries: int | None = None, timeout: int | None = None) -> dict[str, bool]:
    """Run health and predict smoke tests against a deployed API."""
    deployment = get_deployment_config()["deployment"]["smoke_test"]
    retries = retries or int(deployment["retries"])
    timeout = timeout or int(deployment["timeout_seconds"])
    base_url = base_url.rstrip("/")

    sample_payload = {
        "sepal_length": 5.1,
        "sepal_width": 3.5,
        "petal_length": 1.4,
        "petal_width": 0.2,
    }

    results = {"health": False, "predict": False, "model_info": False}

    for attempt in range(1, retries + 1):
        try:
            health = httpx.get(f"{base_url}/health", timeout=timeout)
            health.raise_for_status()
            results["health"] = health.json().get("status") == "healthy"

            predict = httpx.post(f"{base_url}/predict", json=sample_payload, timeout=timeout)
            predict.raise_for_status()
            body = predict.json()
            results["predict"] = "prediction" in body and "model_version" in body

            info = httpx.get(f"{base_url}/model-info", timeout=timeout)
            info.raise_for_status()
            results["model_info"] = "model_version" in info.json()

            if all(results.values()):
                logger.info("Smoke tests passed on attempt %s", attempt)
                return results
        except Exception as exc:
            logger.warning("Smoke test attempt %s failed: %s", attempt, exc)
            time.sleep(3)

    return results


def main() -> None:
    """CLI entry point — exits 1 if any smoke test fails."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    base_url = get_env("SMOKE_TEST_URL", required=True)
    results = smoke_test(base_url)
    print(results)
    if not all(results.values()):
        sys.exit(1)


if __name__ == "__main__":
    main()
