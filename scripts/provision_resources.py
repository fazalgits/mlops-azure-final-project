#!/usr/bin/env python3
"""Provision minimal Azure resources for the MLOps pipeline."""

from __future__ import annotations

import logging
import subprocess
import sys

from src.utils.env import get_env

logger = logging.getLogger(__name__)


def run_az(args: list[str]) -> None:
    """Run an Azure CLI command."""
    cmd = ["az"] + args
    logger.info("Running: %s", " ".join(cmd))
    subprocess.run(cmd, check=True)


def provision() -> None:
    """Create resource group, storage, ACR, and AML workspace (minimal SKUs)."""
    resource_group = get_env("AZURE_RESOURCE_GROUP", required=True)
    location = get_env("AZURE_LOCATION", "eastus")
    storage = get_env("AZURE_STORAGE_ACCOUNT", required=True)
    acr = get_env("AZURE_CONTAINER_REGISTRY", required=True)
    workspace = get_env("AZURE_ML_WORKSPACE", required=True)
    container = get_env("AZURE_STORAGE_CONTAINER", "mlops-data")

    run_az(["group", "create", "--name", resource_group, "--location", location])
    run_az([
        "storage", "account", "create",
        "--name", storage,
        "--resource-group", resource_group,
        "--location", location,
        "--sku", "Standard_LRS",
    ])
    run_az(["storage", "container", "create", "--account-name", storage, "--name", container])
    run_az(["acr", "create", "--resource-group", resource_group, "--name", acr, "--sku", "Basic"])
    run_az([
        "ml", "workspace", "create",
        "--resource-group", resource_group,
        "--workspace-name", workspace,
        "--location", location,
    ])
    run_az([
        "ml", "compute", "create",
        "--resource-group", resource_group,
        "--workspace-name", workspace,
        "--name", get_env("AZURE_ML_COMPUTE", "cpu-cluster"),
        "--size", "Standard_DS3_v2",
        "--min-instances", "0",
        "--max-instances", "1",
        "--type", "amlcompute",
    ])
    logger.info("Azure resources provisioned in %s", resource_group)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    try:
        provision()
    except subprocess.CalledProcessError as exc:
        logger.error("Provisioning failed: %s", exc)
        sys.exit(1)


if __name__ == "__main__":
    main()
