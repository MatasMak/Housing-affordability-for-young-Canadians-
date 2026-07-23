"""Helpers for combining rent and wage data into affordability measures."""

from __future__ import annotations

import pandas as pd


def compute_affordability(rent_df: pd.DataFrame, wage_df: pd.DataFrame) -> pd.DataFrame:
    """Merge rent and wage data and compute a simple rent-to-wage ratio."""
    rent_summary = rent_df.rename(columns={"year": "year", "mean_value": "rent_value"})
    wage_summary = wage_df.rename(columns={"year": "year", "median_weekly_wage": "wage_value"})

    merged = rent_summary.merge(wage_summary, on="year", how="inner")
    merged["rent_to_wage_ratio"] = (merged["rent_value"] / merged["wage_value"]) * 100
    return merged.sort_values("year").reset_index(drop=True)
