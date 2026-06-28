"""Rollback production deployment to a previous model image tag."""

from __future__ import annotations

import json
import logging
from pathlib import Path

from src.deployment.deploy_aks import deploy_aks
from src.utils.config import resolve_data_path
from src.utils.env import get_env

logger = logging.getLogger(__name__)


def list_registry_versions() -> list[dict]:
    """List locally recorded model registry versions."""
    registry_dir = resolve_data_path("models/registry")
    versions = []
    for path in sorted(registry_dir.glob("v*_registry_metadata.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        versions.append(data)
    return versions


def rollback_to_version(model_version: str | None = None, image_tag: str | None = None) -> dict:
    """Redeploy a previous ACR image tag to AKS."""
    if not image_tag:
        version = model_version or get_env("ROLLBACK_MODEL_VERSION", required=True)
        git_sha = get_env("ROLLBACK_GIT_SHA", required=True)
        from src.container.build_image import build_image_tag

        image_tag = build_image_tag(version, git_sha)

    logger.info("Rolling back to image tag: %s", image_tag)
    result = deploy_aks(image_tag)
    result["rollback"] = True
    result["rolled_back_to"] = image_tag
    return result


def main() -> None:
    """CLI entry point."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    info = rollback_to_version(image_tag=get_env("DEPLOY_IMAGE_TAG"))
    print(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
