"""End-to-end data pipeline for housing affordability analysis."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from .metrics import affordability_ratio_series
from .preprocess import clean_numeric_columns


def run_pipeline(input_path: str | Path, output_path: str | Path) -> pd.DataFrame:
    """Load raw data, clean it, compute affordability metrics, and save output."""
    input_path = Path(input_path)
    output_path = Path(output_path)

    df = pd.read_csv(input_path, low_memory=False)

    if {"monthly_rent", "monthly_income"}.issubset(df.columns):
        cleaned = clean_numeric_columns(df, ["monthly_rent", "monthly_income", "year"])
        cleaned["affordability_ratio"] = affordability_ratio_series(
            cleaned["monthly_rent"],
            cleaned["monthly_income"],
        )
        result = cleaned
    elif {"Products and product groups", "REF_DATE", "VALUE", "GEO"}.issubset(df.columns):
        filtered = df.copy()
        filtered["Products and product groups"] = filtered["Products and product groups"].astype(str).str.strip()
        relevant = filtered[
            filtered["Products and product groups"].str.contains("rent", case=False, na=False)
        ]
        if relevant.empty:
            raise ValueError("No rent-related series found in the supplied dataset.")

        result = (
            relevant[["REF_DATE", "GEO", "Products and product groups", "VALUE"]]
            .rename(
                columns={
                    "REF_DATE": "date",
                    "GEO": "geo",
                    "Products and product groups": "product_group",
                    "VALUE": "value",
                }
            )
            .assign(date=lambda x: pd.to_datetime(x["date"], errors="coerce"))
            .dropna(subset=["date", "value"])
            .sort_values("date")
            .reset_index(drop=True)
        )
        result["value"] = pd.to_numeric(result["value"], errors="coerce")
        result = result.dropna(subset=["value"])
    else:
        raise ValueError(
            "Unsupported data format. Expected either monthly_rent/monthly_income columns "
            "or StatCan-style housing columns."
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(output_path, index=False)
    return result
