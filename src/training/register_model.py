"""Register approved models in Azure ML Model Registry (or local metadata fallback)."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

from src.data.version_data import compute_file_hash
from src.training.evaluate import EvaluationResult, evaluate_quality_gate
from src.utils.config import get_project_config, resolve_data_path
from src.utils.env import get_env

logger = logging.getLogger(__name__)

REGISTRY_METADATA_FILE = "registry_metadata.json"


def build_model_tags(
    model_version: str,
    f1_score: float,
    dataset_hash: str,
    git_commit: str,
    environment: str = "staging",
) -> dict[str, str]:
    """Build standard model registration tags."""
    return {
        "model_version": model_version,
        "f1_score": f"{f1_score:.4f}",
        "dataset_hash": dataset_hash,
        "git_commit": git_commit,
        "environment": environment,
    }


def register_model_local(
    model_version: str,
    tags: dict[str, str],
    model_path: Path,
) -> Path:
    """Save registration metadata locally when Azure ML is unavailable."""
    registry_dir = resolve_data_path("models/registry")
    registry_dir.mkdir(parents=True, exist_ok=True)

    metadata = {
        "model_version": model_version,
        "model_path": str(model_path),
        "tags": tags,
    }
    output = registry_dir / f"v{model_version}_{REGISTRY_METADATA_FILE}"
    output.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    logger.info("Registered model metadata locally: %s", output)
    return output


def register_model_azure(
    model_version: str,
    tags: dict[str, str],
    model_path: Path,
) -> str:
    """Register model in Azure ML Model Registry."""
    from azure.ai.ml import MLClient
    from azure.ai.ml.entities import Model
    from azure.identity import DefaultAzureCredential

    subscription_id = get_env("AZURE_SUBSCRIPTION_ID", required=True)
    resource_group = get_env("AZURE_RESOURCE_GROUP", required=True)
    workspace_name = get_env("AZURE_ML_WORKSPACE", required=True)

    ml_client = MLClient(
        DefaultAzureCredential(),
        subscription_id=subscription_id,
        resource_group_name=resource_group,
        workspace_name=workspace_name,
    )

    model = Model(
        path=str(model_path),
        name="iris-classifier",
        version=model_version,
        tags=tags,
        description="Iris species classifier",
    )
    registered = ml_client.models.create_or_update(model)
    logger.info("Registered model in Azure ML: %s v%s", registered.name, registered.version)
    return str(registered.version)


def register_approved_model(
    model_version: str | None = None,
    use_azure: bool = False,
) -> dict[str, Any]:
    """Register model after quality gate passes."""
    result: EvaluationResult = evaluate_quality_gate()
    if not result.passed:
        raise RuntimeError("Cannot register model — quality gate failed")

    config = get_project_config()
    dataset = config["dataset"]
    processed_path = resolve_data_path(config["paths"]["data_processed"]) / dataset["processed_filename"]
    model_path = resolve_data_path("models/iris_model.joblib")

    version = model_version or get_env("MODEL_VERSION", "1")
    git_commit = get_env("GIT_COMMIT_SHA", "local")
    dataset_hash = compute_file_hash(processed_path)

    tags = build_model_tags(
        model_version=version,
        f1_score=result.metric_value,
        dataset_hash=dataset_hash,
        git_commit=git_commit,
    )

    register_model_local(version, tags, model_path)

    azure_version = None
    if use_azure or get_env("REGISTER_IN_AZURE", "false").lower() == "true":
        azure_version = register_model_azure(version, tags, model_path)

    return {
        "model_version": version,
        "tags": tags,
        "azure_version": azure_version,
        "f1_score": result.metric_value,
    }


def main() -> None:
    """CLI entry point for model registration."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    info = register_approved_model(use_azure=get_env("REGISTER_IN_AZURE", "false").lower() == "true")
    print(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
