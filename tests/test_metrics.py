import pandas as pd

from src.housing_affordability.metrics import affordability_ratio, affordability_ratio_series


def test_affordability_ratio():
    assert affordability_ratio(1200, 4000) == 30.0


def test_affordability_ratio_series():
    rent = pd.Series([1200, 1500])
    income = pd.Series([4000, 5000])
    result = affordability_ratio_series(rent, income)
    expected = pd.Series([30.0, 30.0])
    pd.testing.assert_series_equal(result, expected)
