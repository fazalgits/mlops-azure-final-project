"""Model training for Iris classification."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import joblib
import mlflow
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split

from src.utils.config import get_models_dir, get_project_config, get_training_config, resolve_data_path

logger = logging.getLogger(__name__)

MODEL_FILENAME = "iris_model.joblib"
METRICS_FILENAME = "metrics.json"


def load_processed_data(processed_path: Path | None = None) -> tuple[pd.DataFrame, pd.Series]:
    """Load processed Iris CSV and split features from target."""
    config = get_project_config()
    dataset = config["dataset"]
    paths = config["paths"]

    if processed_path is None:
        processed_path = resolve_data_path(paths["data_processed"]) / dataset["processed_filename"]

    frame = pd.read_csv(processed_path)
    features = frame[dataset["feature_columns"]]
    target = frame[dataset["target_column"]]
    return features, target


def build_model(training_config: dict[str, Any]) -> RandomForestClassifier:
    """Create a scikit-learn RandomForest from config."""
    train_cfg = training_config["training"]
    return RandomForestClassifier(
        n_estimators=int(train_cfg["n_estimators"]),
        max_depth=train_cfg.get("max_depth"),
        random_state=int(train_cfg["random_state"]),
    )


def train_model(
    processed_path: Path | None = None,
    model_output: Path | None = None,
    metrics_output: Path | None = None,
) -> dict[str, Any]:
    """Train RandomForest on Iris and save model + metrics."""
    training_config = get_training_config()
    train_cfg = training_config["training"]
    mlflow_cfg = training_config.get("mlflow", {})

    features, target = load_processed_data(processed_path)
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=float(train_cfg["test_size"]),
        random_state=int(train_cfg["random_state"]),
        stratify=target,
    )

    model = build_model(training_config)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    weighted_f1 = float(f1_score(y_test, predictions, average="weighted"))

    models_dir = get_models_dir()
    if model_output is None:
        model_output = models_dir / MODEL_FILENAME
    if metrics_output is None:
        metrics_output = models_dir / METRICS_FILENAME

    joblib.dump(model, model_output)

    metrics = {
        "weighted_f1": weighted_f1,
        "train_rows": len(x_train),
        "test_rows": len(x_test),
        "model_type": train_cfg["model_type"],
        "model_path": str(model_output),
    }
    metrics_output.write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    mlflow.set_experiment(mlflow_cfg.get("experiment_name", "iris-classification"))
    with mlflow.start_run(run_name="local-train"):
        mlflow.log_param("n_estimators", train_cfg["n_estimators"])
        mlflow.log_param("test_size", train_cfg["test_size"])
        mlflow.log_metric("weighted_f1", weighted_f1)
        mlflow.sklearn.log_model(model, artifact_path="model")

    logger.info("Training complete. weighted_f1=%.4f model=%s", weighted_f1, model_output)
    return metrics


def main() -> None:
    """CLI entry point for local training."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    metrics = train_model()
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
