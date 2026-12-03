
import pandas as pd


def analyze_readings(filename="data/processed/readings.csv"):
    """Load and summarize recorded flood sensor readings."""

    df = pd.read_csv(filename)

    df["timestamp"] = pd.to_datetime(df["timestamp"])

    print("\n--- FloodWatch Data Analysis ---")

    print(f"Total readings: {len(df)}")

    print(
        f"Average water level: "
        f"{df['water_level_m'].mean():.3f} m"
    )

    print(
        f"Maximum water level: "
        f"{df['water_level_m'].max():.3f} m"
    )

    print(
        f"Average rainfall: "
        f"{df['rainfall_mm_h'].mean():.2f} mm/h"
    )

    print(
        f"Maximum rainfall: "
        f"{df['rainfall_mm_h'].max():.2f} mm/h"
    )

    return df


if __name__ == "__main__":
    analyze_readings()
