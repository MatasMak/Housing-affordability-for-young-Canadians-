"""Helpers for creating simple project figures."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def save_yearly_trend_chart(df: pd.DataFrame, output_path: str | Path, title: str = "Yearly trend") -> Path:
    """Create and save a simple line chart for yearly mean values."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if "year" not in df.columns or "mean_value" not in df.columns:
        raise ValueError("Expected columns 'year' and 'mean_value' in the input data.")

    plt.figure(figsize=(7, 4))
    plt.plot(df["year"], df["mean_value"], marker="o")
    plt.title(title)
    plt.xlabel("Year")
    plt.ylabel("Mean value")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    return output_path


def save_affordability_chart(df: pd.DataFrame, output_path: str | Path, title: str = "Affordability") -> Path:
    """Create and save a simple line chart for rent-to-wage ratio over time."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if "year" not in df.columns or "rent_to_wage_ratio" not in df.columns:
        raise ValueError("Expected columns 'year' and 'rent_to_wage_ratio' in the input data.")

    plt.figure(figsize=(7, 4))
    plt.plot(df["year"], df["rent_to_wage_ratio"], marker="o", color="tab:green")
    plt.title(title)
    plt.xlabel("Year")
    plt.ylabel("Rent-to-wage ratio (%)")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    return output_path


def save_comparison_chart(rent_df: pd.DataFrame, wage_df: pd.DataFrame, output_path: str | Path) -> Path:
    """Create a comparison chart showing rent and wage trends on different scales."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if {"year", "mean_value"} - set(rent_df.columns) or {"year", "mean_value"} - set(wage_df.columns):
        raise ValueError("Both inputs must contain 'year' and 'mean_value' columns.")

    fig, ax1 = plt.subplots(figsize=(8, 4.5))
    color_rent = "tab:blue"
    color_wage = "tab:orange"

    ax1.plot(rent_df["year"], rent_df["mean_value"], marker="o", color=color_rent, label="Rent")
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Rent value", color=color_rent)
    ax1.tick_params(axis="y", labelcolor=color_rent)

    ax2 = ax1.twinx()
    ax2.plot(wage_df["year"], wage_df["mean_value"], marker="s", color=color_wage, label="Wage")
    ax2.set_ylabel("Wage value", color=color_wage)
    ax2.tick_params(axis="y", labelcolor=color_wage)

    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
    return output_path
