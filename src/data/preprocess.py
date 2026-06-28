"""Clean and validate the Iris dataset for training and drift monitoring."""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

from src.utils.config import get_project_config, resolve_data_path

logger = logging.getLogger(__name__)


def validate_iris_frame(frame: pd.DataFrame) -> pd.DataFrame:
    """Validate Iris data schema, types, and allowed species labels.

    Args:
        frame: Input DataFrame with Iris features and target.

    Returns:
        Validated DataFrame with rows sorted for reproducibility.

    Raises:
        ValueError: If required columns are missing or values are invalid.
    """
    config = get_project_config()
    dataset = config["dataset"]
    feature_columns: list[str] = dataset["feature_columns"]
    target_column: str = dataset["target_column"]
    class_labels: list[str] = dataset["class_labels"]

    required_columns = feature_columns + [target_column]
    missing = [column for column in required_columns if column not in frame.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    cleaned = frame[required_columns].copy()
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    if cleaned.isnull().any().any():
        raise ValueError("Null values are not allowed in the Iris dataset")

    for column in feature_columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="raise")

    invalid_species = set(cleaned[target_column]) - set(class_labels)
    if invalid_species:
        raise ValueError(f"Unexpected species labels found: {sorted(invalid_species)}")

    cleaned[target_column] = cleaned[target_column].astype("category")
    return cleaned.sort_values(by=feature_columns).reset_index(drop=True)


def preprocess_dataset(
    raw_path: Path | None = None,
    processed_path: Path | None = None,
    reference_path: Path | None = None,
) -> tuple[Path, Path]:
    """Read raw Iris CSV, validate it, and write processed + reference files.

    The reference file is used later by Evidently drift detection as the
    baseline distribution of training features.

    Args:
        raw_path: Optional path to the raw CSV.
        processed_path: Optional path for processed output.
        reference_path: Optional path for reference output.

    Returns:
        Tuple of (processed_path, reference_path).
    """
    config = get_project_config()
    dataset = config["dataset"]
    paths = config["paths"]

    if raw_path is None:
        raw_path = resolve_data_path(paths["data_raw"]) / dataset["raw_filename"]
    if processed_path is None:
        processed_path = resolve_data_path(paths["data_processed"]) / dataset["processed_filename"]
    if reference_path is None:
        reference_path = resolve_data_path(paths["data_reference"]) / dataset["reference_filename"]

    if not raw_path.exists():
        raise FileNotFoundError(
            f"Raw dataset not found at {raw_path}. Run: python -m src.data.ingest"
        )

    logger.info("Reading raw dataset from %s", raw_path)
    raw_frame = pd.read_csv(raw_path)
    processed_frame = validate_iris_frame(raw_frame)

    processed_path.parent.mkdir(parents=True, exist_ok=True)
    reference_path.parent.mkdir(parents=True, exist_ok=True)

    processed_frame.to_csv(processed_path, index=False)
    processed_frame.to_csv(reference_path, index=False)

    logger.info("Wrote processed dataset to %s", processed_path)
    logger.info("Wrote reference dataset to %s", reference_path)
    return processed_path, reference_path


def main() -> None:
    """CLI entry point for preprocessing."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    processed_path, reference_path = preprocess_dataset()
    print(f"Processed dataset saved to: {processed_path}")
    print(f"Reference dataset saved to: {reference_path}")


if __name__ == "__main__":
    main()
