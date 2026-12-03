
import pandas as pd
import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)


def compare_models():
    rf = pd.read_csv(
        "data/processed/random_forest_predictions.csv"
    )

    lstm = pd.read_csv(
        "data/processed/lstm_predictions.csv"
    )

    # Match predictions for exactly the same target timestamps
    comparison = pd.merge(
        rf,
        lstm,
        on="target_timestamp",
        suffixes=("_rf", "_lstm"),
    )

    if comparison.empty:
        raise ValueError("No matching prediction timestamps found.")

    # Check that both models have the same actual target
    actual_difference = (
        comparison["actual_water_level_m_rf"]
        - comparison["actual_water_level_m_lstm"]
    ).abs().max()

    if actual_difference > 1e-5:
        raise ValueError("Actual target values do not match.")

    actual = comparison["actual_water_level_m_rf"]

    models = {
        "Random Forest": comparison[
            "predicted_water_level_m_rf"
        ],
        "LSTM": comparison[
            "predicted_water_level_m_lstm"
        ],
        "Persistence Baseline": comparison[
            "baseline_water_level_m_rf"
        ],
    }

    print(f"Matched test samples: {len(comparison)}")

    print("\nModel Comparison")
    print("=" * 65)

    for name, predictions in models.items():
        mae = mean_absolute_error(actual, predictions)
        rmse = np.sqrt(
            mean_squared_error(actual, predictions)
        )
        r2 = r2_score(actual, predictions)

        print(f"\n{name}")
        print(f"MAE:  {mae:.6f} m")
        print(f"RMSE: {rmse:.6f} m")
        print(f"R²:   {r2:.6f}")

    comparison.to_csv(
        "data/processed/model_comparison.csv",
        index=False,
    )

    print("\nComparison saved to:")
    print("data/processed/model_comparison.csv")


if __name__ == "__main__":
    compare_models()
