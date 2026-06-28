"""Build Docker images using the Docker SDK for Python."""

from __future__ import annotations

import logging
from pathlib import Path

import docker

from src.utils.config import get_deployment_config
from src.utils.env import get_env

logger = logging.getLogger(__name__)


def build_image_tag(model_version: str, git_sha: str) -> str:
    """Build image tag following model-v{version}-{sha} convention."""
    deployment = get_deployment_config()
    tag_format = deployment["registry"]["tag_format"]
    return tag_format.format(version=model_version, git_sha=git_sha[:7])


def build_docker_image(
    model_version: str | None = None,
    git_sha: str | None = None,
    push: bool = False,
) -> str:
    """Build the API Docker image locally (and optionally push to ACR)."""
    version = model_version or get_env("MODEL_VERSION", "1")
    sha = git_sha or get_env("GIT_COMMIT_SHA", "localdev")
    deployment = get_deployment_config()
    image_name = deployment["deployment"]["image_name"]
    tag = build_image_tag(version, sha)
    local_tag = f"{image_name}:{tag}"

    client = docker.from_env()
    project_root = Path(__file__).resolve().parents[2]

    logger.info("Building Docker image %s from %s", local_tag, project_root)
    image, logs = client.images.build(path=str(project_root), tag=local_tag, rm=True)
    for entry in logs:
        if "stream" in entry:
            logger.debug(entry["stream"].strip())

    if push:
        registry = get_env("AZURE_CONTAINER_REGISTRY", required=True)
        remote_tag = f"{registry}.azurecr.io/{local_tag}"
        image.tag(remote_tag)
        client.images.push(remote_tag)
        logger.info("Pushed image to %s", remote_tag)
        return remote_tag

    logger.info("Built image: %s", local_tag)
    return local_tag


def main() -> None:
    """CLI entry point."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    push = get_env("PUSH_TO_ACR", "false").lower() == "true"
    tag = build_docker_image(push=push)
    print(f"Docker image ready: {tag}")


if __name__ == "__main__":
    main()
