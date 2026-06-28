"""Download the Iris dataset and save it as a raw CSV file."""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd
from sklearn.datasets import load_iris

from src.utils.config import get_project_config, resolve_data_path

logger = logging.getLogger(__name__)


def build_iris_dataframe() -> pd.DataFrame:
    """Load Iris from scikit-learn and return a labeled DataFrame.

    Returns:
        DataFrame with four feature columns and a ``species`` target column.
    """
    config = get_project_config()
    dataset = config["dataset"]
    feature_columns: list[str] = dataset["feature_columns"]
    target_column: str = dataset["target_column"]
    class_labels: list[str] = dataset["class_labels"]

    iris = load_iris()
    frame = pd.DataFrame(iris.data, columns=feature_columns)
    frame[target_column] = [class_labels[value] for value in iris.target]
    return frame


def ingest_raw_dataset(output_path: Path | None = None) -> Path:
    """Save the Iris dataset to data/raw/ as CSV.

    Args:
        output_path: Optional override for the output CSV path.

    Returns:
        Path to the written raw CSV file.
    """
    config = get_project_config()
    dataset = config["dataset"]
    paths = config["paths"]

    if output_path is None:
        output_path = resolve_data_path(paths["data_raw"]) / dataset["raw_filename"]

    output_path.parent.mkdir(parents=True, exist_ok=True)
    frame = build_iris_dataframe()
    frame.to_csv(output_path, index=False)

    logger.info("Wrote %s rows to %s", len(frame), output_path)
    return output_path


def main() -> None:
    """CLI entry point for raw data ingestion."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    path = ingest_raw_dataset()
    print(f"Raw dataset saved to: {path}")


if __name__ == "__main__":
    main()
