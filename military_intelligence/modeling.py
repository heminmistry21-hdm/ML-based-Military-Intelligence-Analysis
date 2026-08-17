"""Training and persistence helpers for attack-type prediction."""

from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OrdinalEncoder

CATEGORICAL_FEATURES = [
    "country_txt",
    "region_txt",
    "weaptype1_txt",
    "targtype1_txt",
    "gname",
]
NUMERIC_FEATURES = ["success", "suicide", "nkill", "nwound"]
FEATURES = CATEGORICAL_FEATURES + NUMERIC_FEATURES
TARGET = "attacktype1_txt"


def train_attack_model(
    data: pd.DataFrame,
    *,
    estimators: int = 100,
    max_depth: int | None = 18,
    random_state: int = 42,
) -> dict:
    """Train a bounded random forest and return a serializable model bundle."""
    training = data[FEATURES + [TARGET]].dropna().copy()
    if len(training) < 20 or training[TARGET].nunique() < 2:
        raise ValueError("At least 20 complete rows across two attack types are required.")

    x = training[FEATURES]
    y = training[TARGET]
    stratify = y if y.value_counts().min() >= 2 else None
    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=random_state,
        stratify=stratify,
    )

    category_encoder = OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1)
    preprocess = ColumnTransformer(
        [("categories", category_encoder, CATEGORICAL_FEATURES)], remainder="passthrough"
    )
    pipeline = Pipeline(
        [
            ("preprocess", preprocess),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=estimators,
                    max_depth=max_depth,
                    min_samples_leaf=2,
                    class_weight="balanced_subsample",
                    random_state=random_state,
                    n_jobs=1,
                ),
            ),
        ]
    )
    pipeline.fit(x_train, y_train)
    accuracy = accuracy_score(y_test, pipeline.predict(x_test))
    return {
        "model": pipeline,
        "features": FEATURES,
        "accuracy": float(accuracy),
        "training_rows": len(training),
    }


def save_model_bundle(bundle: dict, destination: str | Path) -> Path:
    """Persist a model bundle with compression."""
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(bundle, path, compress=3)
    return path


def load_model_bundle(source: str | Path) -> dict:
    """Load a trusted, locally produced model bundle."""
    return joblib.load(Path(source))
