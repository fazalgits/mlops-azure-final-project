"""Version datasets with DVC and optionally upload to Azure Blob Storage."""

from __future__ import annotations

import hashlib
import logging
import subprocess
from pathlib import Path

from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient

from src.data.ingest import ingest_raw_dataset
from src.data.preprocess import preprocess_dataset
from src.utils.config import get_project_config, resolve_data_path
from src.utils.env import get_env

logger = logging.getLogger(__name__)


def compute_file_hash(file_path: Path) -> str:
    """Return SHA256 hash prefix for a file (used in model tags)."""
    digest = hashlib.sha256()
    with file_path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(8192), b""):
            digest.update(chunk)
    return digest.hexdigest()[:12]


def run_dvc_repro() -> None:
    """Run DVC pipeline reproduction."""
    logger.info("Running dvc repro")
    subprocess.run(["dvc", "repro"], check=True)


def upload_file_to_blob(local_path: Path, blob_name: str | None = None) -> str:
    """Upload a local file to Azure Blob Storage.

    Returns:
        Blob URL path segment for logging.
    """
    account = get_env("AZURE_STORAGE_ACCOUNT", required=True)
    container = get_env("AZURE_STORAGE_CONTAINER", required=True)
    blob_name = blob_name or local_path.name

    credential = DefaultAzureCredential()
    service = BlobServiceClient(
        account_url=f"https://{account}.blob.core.windows.net",
        credential=credential,
    )
    blob_client = service.get_blob_client(container=container, blob=blob_name)
    with local_path.open("rb") as handle:
        blob_client.upload_blob(handle, overwrite=True)

    logger.info("Uploaded %s to blob %s/%s", local_path, container, blob_name)
    return f"{container}/{blob_name}"


def ingest_and_version(use_dvc: bool = True, upload_blob: bool = False) -> dict[str, str]:
    """Ingest, preprocess, optionally DVC-track, and optionally upload to Blob."""
    config = get_project_config()
    paths = config["paths"]
    dataset = config["dataset"]

    raw_path = ingest_raw_dataset()
    processed_path, reference_path = preprocess_dataset()

    result = {
        "raw_hash": compute_file_hash(raw_path),
        "processed_hash": compute_file_hash(processed_path),
        "reference_hash": compute_file_hash(reference_path),
    }

    if use_dvc:
        try:
            run_dvc_repro()
        except (subprocess.CalledProcessError, FileNotFoundError) as exc:
            logger.warning("DVC repro skipped or failed: %s", exc)

    if upload_blob:
        result["raw_blob"] = upload_file_to_blob(raw_path)
        result["processed_blob"] = upload_file_to_blob(processed_path)
        result["reference_blob"] = upload_file_to_blob(
            reference_path, blob_name=dataset["reference_filename"]
        )

    return result


def main() -> None:
    """CLI entry point for data ingestion and versioning."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    upload = get_env("UPLOAD_TO_BLOB", "false").lower() == "true"
    result = ingest_and_version(upload_blob=upload)
    print("Data versioning complete:")
    for key, value in result.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()
