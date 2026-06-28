"""Model loading and inference logic."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import joblib
import numpy as np

from src.api.schemas import IrisFeatures
from src.utils.config import resolve_data_path
from src.utils.env import get_env

logger = logging.getLogger(__name__)

_model = None
_model_metadata: dict[str, Any] = {}


def get_model_path() -> Path:
    """Resolve path to the serialized model file."""
    override = get_env("MODEL_PATH")
    if override:
        return Path(override)
    return resolve_data_path("models/iris_model.joblib")


def load_model() -> Any:
    """Load sklearn model once and cache in memory."""
    global _model
    if _model is None:
        path = get_model_path()
        if not path.exists():
            raise FileNotFoundError(f"Model not found at {path}. Run training first.")
        _model = joblib.load(path)
        logger.info("Loaded model from %s", path)
    return _model


def load_model_metadata() -> dict[str, Any]:
    """Load model registry tags from local metadata if available."""
    global _model_metadata
    if _model_metadata:
        return _model_metadata

    registry_dir = resolve_data_path("models/registry")
    if registry_dir.exists():
        files = sorted(registry_dir.glob("v*_registry_metadata.json"), reverse=True)
        if files:
            _model_metadata = json.loads(files[0].read_text(encoding="utf-8")).get("tags", {})
            return _model_metadata

    metrics_path = resolve_data_path("models/metrics.json")
    f1_score = None
    if metrics_path.exists():
        f1_score = json.loads(metrics_path.read_text(encoding="utf-8")).get("weighted_f1")

    _model_metadata = {
        "model_version": get_env("MODEL_VERSION", "1"),
        "f1_score": f"{f1_score:.4f}" if f1_score else None,
        "dataset_hash": get_env("DATASET_HASH", "unknown"),
        "git_commit": get_env("GIT_COMMIT_SHA", "local"),
        "environment": get_env("DEPLOY_ENV", "local"),
    }
    return _model_metadata


def predict_species(features: IrisFeatures) -> str:
    """Run inference and return predicted species label."""
    model = load_model()
    sample = np.array(
        [[features.sepal_length, features.sepal_width, features.petal_length, features.petal_width]]
    )
    prediction = model.predict(sample)[0]
    return str(prediction)


def get_model_version() -> str:
    """Return current model version string."""
    return load_model_metadata().get("model_version", get_env("MODEL_VERSION", "1"))
