#!/usr/bin/env python3
"""Delete Azure resources to stop charges after the project/demo."""

from __future__ import annotations

import logging
import subprocess
import sys

from src.utils.env import get_env

logger = logging.getLogger(__name__)


def cleanup() -> None:
    """Delete the entire resource group (fastest cleanup)."""
    resource_group = get_env("AZURE_RESOURCE_GROUP", required=True)
    confirm = get_env("CONFIRM_CLEANUP", "false").lower()
    if confirm != "true":
        raise RuntimeError(
            "Set CONFIRM_CLEANUP=true to delete resources. "
            f"This will delete resource group: {resource_group}"
        )

    cmd = ["az", "group", "delete", "--name", resource_group, "--yes", "--no-wait"]
    logger.info("Running: %s", " ".join(cmd))
    subprocess.run(cmd, check=True)
    logger.info("Cleanup initiated for %s", resource_group)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    try:
        cleanup()
    except (subprocess.CalledProcessError, RuntimeError) as exc:
        logger.error("Cleanup failed: %s", exc)
        sys.exit(1)


if __name__ == "__main__":
    main()
