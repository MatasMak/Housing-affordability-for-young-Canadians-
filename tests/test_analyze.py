import pandas as pd

from src.housing_affordability.analyze import summarize_by_year


def test_summarize_by_year_groups_and_aggregates_values():
    df = pd.DataFrame(
        {
            "date": ["2020-01-01", "2020-02-01", "2021-01-01"],
            "product_group": ["Rent", "Rent", "Rent"],
            "value": [100.0, 110.0, 120.0],
        }
    )

    result = summarize_by_year(df, product_group="Rent")

    assert list(result.columns) == ["year", "mean_value"]
    assert result.loc[0, "year"] == 2020
    assert result.loc[0, "mean_value"] == 105.0
    assert result.loc[1, "year"] == 2021
    assert result.loc[1, "mean_value"] == 120.0
