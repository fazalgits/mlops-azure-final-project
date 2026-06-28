"""Submit training jobs to Azure ML Compute with MLflow tracking."""

from __future__ import annotations

import logging
from pathlib import Path

from src.utils.env import get_env

logger = logging.getLogger(__name__)


def submit_azure_ml_training() -> str:
    """Submit a command job to Azure ML that runs src.training.train."""
    from azure.ai.ml import MLClient, command
    from azure.ai.ml.entities import Environment
    from azure.identity import DefaultAzureCredential

    subscription_id = get_env("AZURE_SUBSCRIPTION_ID", required=True)
    resource_group = get_env("AZURE_RESOURCE_GROUP", required=True)
    workspace_name = get_env("AZURE_ML_WORKSPACE", required=True)
    compute_name = get_env("AZURE_ML_COMPUTE", "cpu-cluster")

    ml_client = MLClient(
        DefaultAzureCredential(),
        subscription_id=subscription_id,
        resource_group_name=resource_group,
        workspace_name=workspace_name,
    )

    env = Environment(
        image="mcr.microsoft.com/azureml/openmpi4.1.0-ubuntu20.04:latest",
        conda_file={
            "name": "mlops-env",
            "channels": ["conda-forge"],
            "dependencies": ["python=3.11", "pip", {"pip": ["scikit-learn", "mlflow", "pandas", "joblib"]}],
        },
    )

    job = command(
        code=str(Path(__file__).resolve().parents[2]),
        command="python -m src.training.train",
        environment=env,
        compute=compute_name,
        experiment_name="iris-classification",
        display_name="iris-azure-train",
    )

    returned = ml_client.jobs.create_or_update(job)
    logger.info("Submitted Azure ML job: %s", returned.name)
    return returned.name


def main() -> None:
    """CLI entry point for Azure ML training submission."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    job_name = submit_azure_ml_training()
    print(f"Azure ML training job submitted: {job_name}")


if __name__ == "__main__":
    main()
