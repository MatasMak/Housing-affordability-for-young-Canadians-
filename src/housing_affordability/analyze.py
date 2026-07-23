"""Simple analysis helpers for the housing affordability project."""

from __future__ import annotations

import pandas as pd


def summarize_by_year(df: pd.DataFrame, product_group: str) -> pd.DataFrame:
    """Return yearly average values for a selected product group."""
    filtered = df[df["product_group"].astype(str).str.contains(product_group, case=False, na=False)].copy()
    filtered["year"] = pd.to_datetime(filtered["date"]).dt.year
    return (
        filtered.groupby("year", as_index=False)["value"]
        .mean()
        .rename(columns={"value": "mean_value"})
        .sort_values("year")
        .reset_index(drop=True)
    )
