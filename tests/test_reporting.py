import pandas as pd

from src.housing_affordability.reporting import (
    save_affordability_chart,
    save_comparison_chart,
    save_yearly_trend_chart,
)


def test_save_yearly_trend_chart_creates_file(tmp_path):
    df = pd.DataFrame({"year": [2020, 2021], "mean_value": [100.0, 110.0]})
    output_path = tmp_path / "trend.png"

    result = save_yearly_trend_chart(df, output_path)

    assert result.exists()
    assert result.suffix == ".png"


def test_save_affordability_chart_creates_file(tmp_path):
    df = pd.DataFrame({"year": [2020, 2021], "rent_to_wage_ratio": [50.0, 48.0]})
    output_path = tmp_path / "affordability.png"

    result = save_affordability_chart(df, output_path)

    assert result.exists()
    assert result.suffix == ".png"


def test_save_comparison_chart_creates_file(tmp_path):
    rent_df = pd.DataFrame({"year": [2020, 2021], "mean_value": [100.0, 110.0]})
    wage_df = pd.DataFrame({"year": [2020, 2021], "mean_value": [200.0, 220.0]})
    output_path = tmp_path / "comparison.png"

    result = save_comparison_chart(rent_df, wage_df, output_path)

    assert result.exists()
    assert result.suffix == ".png"
