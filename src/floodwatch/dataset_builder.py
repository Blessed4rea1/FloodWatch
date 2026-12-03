
import pandas as pd
from pathlib import Path


def build_supervised_dataset(
    input_file="data/processed/historical_readings.csv",
    output_file="data/processed/supervised_dataset.csv",
    forecast_steps=4,
):
    """Build features for predicting water level one hour ahead."""

    df = pd.read_csv(input_file)
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # Water-level history
    for lag in range(1, 5):
        df[f"water_level_lag_{lag}"] = (
            df["water_level_m"].shift(lag)
        )

    # Rainfall history
    for lag in range(1, 4):
        df[f"rainfall_lag_{lag}"] = (
            df["rainfall_mm_h"].shift(lag)
        )

    # Recent rainfall averages
    df["rainfall_avg_4"] = (
        df["rainfall_mm_h"]
        .rolling(window=4)
        .mean()
    )

    df["rainfall_avg_8"] = (
        df["rainfall_mm_h"]
        .rolling(window=8)
        .mean()
    )

    # Future water level: four intervals = one hour
    df["target_water_level_m"] = (
        df["water_level_m"].shift(-forecast_steps)
    )

    df["target_timestamp"] = (
        df["timestamp"].shift(-forecast_steps)
    )

    # Remove rows without sufficient historical or future data
    df = df.dropna().reset_index(drop=True)

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)

    print("Supervised dataset created successfully!")
    print(f"Total samples: {len(df)}")
    print(f"Forecast horizon: {forecast_steps * 15} minutes")
    print(f"Number of columns: {len(df.columns)}")
    print(f"Saved to: {output_path}")

    print("\nDataset preview:")
    print(df.head().to_string(index=False))

    return df


if __name__ == "__main__":
    build_supervised_dataset()
