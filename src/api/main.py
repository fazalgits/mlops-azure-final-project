"""FastAPI application for Iris model serving."""

from __future__ import annotations

import logging

from fastapi import FastAPI, HTTPException

from src.api.inference import get_model_version, load_model, load_model_metadata, predict_species
from src.api.schemas import HealthResponse, IrisFeatures, ModelInfoResponse, PredictionResponse
from src.monitoring.telemetry import init_telemetry, track_request

logger = logging.getLogger(__name__)

app = FastAPI(
    title="MLOps Iris Classifier API",
    description="Predict iris species from flower measurements",
    version="1.0.0",
)


@app.on_event("startup")
def startup() -> None:
    """Load model and telemetry on startup."""
    logging.basicConfig(level=logging.INFO)
    init_telemetry()
    try:
        load_model()
        logger.info("API startup complete. model_version=%s", get_model_version())
    except FileNotFoundError as exc:
        logger.error("Model not loaded at startup: %s", exc)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    """Liveness endpoint."""
    return HealthResponse(status="healthy", model_version=get_model_version())


@app.get("/model-info", response_model=ModelInfoResponse)
def model_info() -> ModelInfoResponse:
    """Return model version and registration tags."""
    tags = load_model_metadata()
    return ModelInfoResponse(
        model_version=tags.get("model_version", get_model_version()),
        f1_score=tags.get("f1_score"),
        dataset_hash=tags.get("dataset_hash"),
        git_commit=tags.get("git_commit"),
        environment=tags.get("environment"),
    )


@app.post("/predict", response_model=PredictionResponse)
def predict(features: IrisFeatures) -> PredictionResponse:
    """Predict iris species from four numeric features."""
    version = get_model_version()
    with track_request(version) as ctx:
        try:
            prediction = predict_species(features)
            ctx["prediction"] = prediction
            return PredictionResponse(prediction=prediction, model_version=version)
        except FileNotFoundError as exc:
            raise HTTPException(status_code=503, detail=str(exc)) from exc
        except Exception as exc:
            raise HTTPException(status_code=500, detail="Prediction failed") from exc
