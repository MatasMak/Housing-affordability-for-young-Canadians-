"""Simple plotting helpers for affordability analysis."""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd


def plot_affordability(series: pd.Series, title: str = "Affordability") -> None:
    """Create a simple line plot for a single series."""
    series.plot(kind="line", title=title)
    plt.tight_layout()
    plt.show()
