"""Tests for Iris dataset ingestion and preprocessing."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

from src.data.ingest import build_iris_dataframe, ingest_raw_dataset
from src.data.preprocess import preprocess_dataset, validate_iris_frame


def test_build_iris_dataframe_has_expected_shape() -> None:
    """Iris should have 150 rows, 4 features, and 3 species."""
    frame = build_iris_dataframe()
    assert frame.shape == (150, 5)
    assert list(frame.columns) == [
        "sepal_length",
        "sepal_width",
        "petal_length",
        "petal_width",
        "species",
    ]
    assert set(frame["species"].unique()) == {"setosa", "versicolor", "virginica"}


def test_validate_iris_frame_rejects_missing_columns() -> None:
    """Validation should fail when required columns are missing."""
    bad_frame = pd.DataFrame({"sepal_length": [1.0], "species": ["setosa"]})
    with pytest.raises(ValueError, match="Missing required columns"):
        validate_iris_frame(bad_frame)


def test_validate_iris_frame_rejects_invalid_species() -> None:
    """Validation should fail for unknown species labels."""
    frame = build_iris_dataframe().copy()
    frame.loc[0, "species"] = "unknown-flower"
    with pytest.raises(ValueError, match="Unexpected species labels"):
        validate_iris_frame(frame)


def test_ingest_and_preprocess_pipeline(tmp_path: Path) -> None:
    """End-to-end ingest and preprocess should write expected CSV files."""
    raw_path = tmp_path / "iris_raw.csv"
    processed_path = tmp_path / "iris_processed.csv"
    reference_path = tmp_path / "iris_reference.csv"

    ingest_raw_dataset(output_path=raw_path)
    preprocess_dataset(
        raw_path=raw_path,
        processed_path=processed_path,
        reference_path=reference_path,
    )

    assert raw_path.exists()
    assert processed_path.exists()
    assert reference_path.exists()

    processed = pd.read_csv(processed_path)
    assert len(processed) == 150
    assert processed["species"].nunique() == 3
