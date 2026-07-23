"""Data cleaning helpers for the housing affordability project."""

from __future__ import annotations

import pandas as pd


def clean_numeric_columns(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Convert selected columns to numeric values and return a copy."""
    cleaned = df.copy()
    for column in columns:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")
    return cleaned
