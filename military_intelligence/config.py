"""Project paths and environment-based configuration."""

from __future__ import annotations

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
MODEL_DIR = PROJECT_ROOT / "models"
SAMPLE_DATASET_PATH = DATA_DIR / "sample_globalterrorismdb.csv"
DEFAULT_DATASET_PATH = DATA_DIR / "globalterrorismdb.csv"
DEFAULT_MODEL_PATH = MODEL_DIR / "attack_prediction_bundle.joblib"


def dataset_path() -> Path:
    """Return the configured full dataset, or the bundled sample as a fallback."""
    configured = os.getenv("GTD_DATA_PATH", "").strip()
    if configured:
        return Path(configured).expanduser()
    if DEFAULT_DATASET_PATH.exists():
        return DEFAULT_DATASET_PATH
    return SAMPLE_DATASET_PATH


def model_path() -> Path:
    """Return the configured attack-model bundle path."""
    configured = os.getenv("ATTACK_MODEL_PATH", "").strip()
    return Path(configured).expanduser() if configured else DEFAULT_MODEL_PATH

