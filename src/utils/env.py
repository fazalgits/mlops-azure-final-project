"""Environment variable helpers — never hardcode secrets."""

from __future__ import annotations

import os
from typing import Optional

from dotenv import load_dotenv

load_dotenv()


def get_env(name: str, default: Optional[str] = None, required: bool = False) -> str:
    """Read an environment variable with optional default and required check."""
    value = os.getenv(name, default)
    if required and not value:
        raise EnvironmentError(f"Required environment variable not set: {name}")
    return value or ""


def get_float_env(name: str, default: float) -> float:
    """Read a float environment variable."""
    raw = os.getenv(name)
    if raw is None:
        return default
    return float(raw)
