"""Dataset loading and validation utilities."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from military_intelligence.config import SAMPLE_DATASET_PATH, dataset_path

REQUIRED_COLUMNS = [
    "iyear",
    "country_txt",
    "region_txt",
    "city",
    "latitude",
    "longitude",
    "attacktype1_txt",
    "weaptype1_txt",
    "targtype1_txt",
    "gname",
    "success",
    "suicide",
    "nkill",
    "nwound",
]


@st.cache_data(show_spinner="Loading incident data...")
def load_data(path: str | Path | None = None) -> pd.DataFrame:
    """Load only the columns used by the dashboard and normalize numeric fields."""
    source = Path(path) if path is not None else dataset_path()
    if not source.is_file():
        raise FileNotFoundError(
            f"Dataset not found at {source}. Set GTD_DATA_PATH or add "
            "data/globalterrorismdb.csv."
        )

    try:
        encoding = "utf-8" if source.resolve() == SAMPLE_DATASET_PATH.resolve() else "latin1"
        frame = pd.read_csv(source, encoding=encoding, low_memory=False, usecols=REQUIRED_COLUMNS)
    except ValueError as exc:
        raise ValueError(
            f"{source} does not contain all required columns: {', '.join(REQUIRED_COLUMNS)}"
        ) from exc

    frame["nkill"] = pd.to_numeric(frame["nkill"], errors="coerce").fillna(0)
    frame["nwound"] = pd.to_numeric(frame["nwound"], errors="coerce").fillna(0)
    frame["iyear"] = pd.to_numeric(frame["iyear"], errors="coerce")
    return frame.dropna(subset=["iyear"]).copy()


def is_sample_data(path: str | Path | None = None) -> bool:
    """Return whether the active data source is the bundled synthetic sample."""
    source = Path(path) if path is not None else dataset_path()
    try:
        return source.resolve() == SAMPLE_DATASET_PATH.resolve()
    except OSError:
        return False


def render_data_source_notice() -> None:
    """Tell users when the dashboard is running on synthetic demo data."""
    if is_sample_data():
        st.info(
            "Demo mode: using the bundled synthetic dataset. Add "
            "`data/globalterrorismdb.csv` or set `GTD_DATA_PATH` for full analysis."
        )
