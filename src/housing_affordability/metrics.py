"""Core metrics for housing affordability analysis."""

from __future__ import annotations

import pandas as pd


def affordability_ratio(rent: float, income: float) -> float:
    """Return the rent-to-income ratio as a percentage."""
    if income <= 0:
        raise ValueError("Income must be greater than zero.")
    return (rent / income) * 100


def affordability_ratio_series(rent_series: pd.Series, income_series: pd.Series) -> pd.Series:
    """Compute affordability ratio for two aligned pandas Series."""
    return (rent_series / income_series) * 100
