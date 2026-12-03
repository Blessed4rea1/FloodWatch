
import numpy as np
import pandas as pd
from pathlib import Path


def generate_historical_data(
    num_readings=10_000,
    seed=42,
):
    """Generate synthetic rainfall and water-level time series."""

    rng = np.random.default_rng(seed)

    timestamps = pd.date_range(
        start="2025-01-01",
        periods=num_readings,
        freq="15min",
    )

    rainfall = np.zeros(num_readings)
    water_level = np.zeros(num_readings)

    water_level[0] = 1.2

    # Simulate rainfall events lasting several intervals
    storm_active = False
    storm_remaining = 0
    storm_intensity = 0.0

    for i in range(num_readings):

        if not storm_active and rng.random() < 0.025:
            storm_active = True
            storm_remaining = int(rng.integers(4, 25))
            storm_intensity = rng.uniform(2.0, 15.0)

        if storm_active:
            rainfall[i] = max(
                0.0,
                storm_intensity + rng.normal(0, 2.0),
            )
            storm_remaining -= 1

            if storm_remaining <= 0:
                storm_active = False
        else:
            rainfall[i] = rng.exponential(0.15)

        if i > 0:
            # Delayed rainfall response and natural drainage
            rainfall_effect = rainfall[i] * 0.0015

            drainage_effect = (
                water_level[i - 1] - 1.2
            ) * 0.015

            water_level[i] = (
                water_level[i - 1]
                + rainfall_effect
                - drainage_effect
                + rng.normal(0, 0.004)
            )

        water_level[i] = max(
            0.1,
            water_level[i],
        )

    df = pd.DataFrame({
        "timestamp": timestamps,
        "rainfall_mm_h": rainfall,
        "water_level_m": water_level,
    })

    output_path = Path(
        "data/processed/historical_readings.csv"
    )

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    df.to_csv(output_path, index=False)

    print("Improved historical dataset generated!")
    print(f"Total readings: {len(df)}")
    print(f"Average water level: {df['water_level_m'].mean():.3f} m")
    print(f"Maximum water level: {df['water_level_m'].max():.3f} m")
    print(f"Minimum water level: {df['water_level_m'].min():.3f} m")
    print(f"Average rainfall: {df['rainfall_mm_h'].mean():.2f} mm/h")
    print(f"Saved to: {output_path}")

    return df


if __name__ == "__main__":
    generate_historical_data()
