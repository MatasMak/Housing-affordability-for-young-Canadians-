from pathlib import Path

import pandas as pd

from src.housing_affordability.pipeline import run_pipeline


def test_run_pipeline_creates_processed_output(tmp_path):
    input_path = tmp_path / "input.csv"
    output_path = tmp_path / "processed.csv"

    pd.DataFrame(
        {
            "city": ["Toronto", "Vancouver"],
            "year": [2022, 2022],
            "monthly_rent": [1800, 2200],
            "monthly_income": [5000, 6000],
        }
    ).to_csv(input_path, index=False)

    result = run_pipeline(input_path, output_path)

    assert output_path.exists()
    assert "affordability_ratio" in result.columns
    assert result.loc[0, "affordability_ratio"] == 36.0
    assert result.loc[1, "affordability_ratio"] == 36.666666666666664
