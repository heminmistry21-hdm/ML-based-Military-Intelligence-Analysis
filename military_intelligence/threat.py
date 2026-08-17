"""Transparent impact-based threat classification."""

from __future__ import annotations


def classify_threat(fatalities: float, injuries: float) -> str:
    """Classify reported human impact using the dashboard's documented thresholds."""
    impact = max(0, fatalities) + max(0, injuries)
    if impact <= 2:
        return "LOW"
    if impact <= 10:
        return "MEDIUM"
    return "HIGH"

