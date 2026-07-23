from pathlib import Path
import sys

base_dir = Path(__file__).resolve().parent.parent
if str(base_dir) not in sys.path:
    sys.path.insert(0, str(base_dir))

from src.housing_affordability.pipeline import run_pipeline


if __name__ == "__main__":
    input_path = base_dir / "data" / "raw" / "statcan" / "18100004.csv"
    output_path = base_dir / "data" / "processed" / "statcan_rent_processed.csv"

    run_pipeline(input_path, output_path)
    print(f"Processed data saved to {output_path}")
