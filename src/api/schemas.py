"""Pydantic schemas for the Iris prediction API."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class IrisFeatures(BaseModel):
    """Input features for Iris species prediction."""

    sepal_length: float = Field(..., ge=0, description="Sepal length in cm")
    sepal_width: float = Field(..., ge=0, description="Sepal width in cm")
    petal_length: float = Field(..., ge=0, description="Petal length in cm")
    petal_width: float = Field(..., ge=0, description="Petal width in cm")


class PredictionResponse(BaseModel):
    """Prediction response with model version."""

    model_config = ConfigDict(protected_namespaces=())

    prediction: str
    model_version: str


class HealthResponse(BaseModel):
    """Health check response."""

    model_config = ConfigDict(protected_namespaces=())

    status: str
    model_version: str


class ModelInfoResponse(BaseModel):
    """Model metadata response."""

    model_config = ConfigDict(protected_namespaces=())

    model_version: str
    f1_score: str | None = None
    dataset_hash: str | None = None
    git_commit: str | None = None
    environment: str | None = None
