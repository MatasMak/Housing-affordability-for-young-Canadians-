import pandas as pd

from src.housing_affordability.affordability import compute_affordability


def test_compute_affordability_merges_and_calculates_ratio():
    rent_df = pd.DataFrame({"year": [2020, 2021], "mean_value": [100.0, 110.0]})
    wage_df = pd.DataFrame({"year": [2020, 2021], "median_weekly_wage": [200.0, 220.0]})

    result = compute_affordability(rent_df, wage_df)

    assert list(result.columns) == ["year", "rent_value", "wage_value", "rent_to_wage_ratio"]
    assert result.loc[0, "rent_to_wage_ratio"] == 50.0
    assert result.loc[1, "rent_to_wage_ratio"] == 50.0
