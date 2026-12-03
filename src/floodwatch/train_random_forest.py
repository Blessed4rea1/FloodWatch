
import joblib
import numpy as np
import pandas as pd

from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def train_random_forest():
    data_path = Path("data/processed/supervised_dataset.csv")
    model_path = Path("data/processed/random_forest_model.joblib")
    predictions_path = Path("data/processed/random_forest_predictions.csv")

    df = pd.read_csv(data_path)

    # Explicitly select inputs to prevent target leakage
    feature_columns = [
        "rainfall_mm_h",
        "water_level_m",
        "water_level_lag_1",
        "water_level_lag_2",
        "water_level_lag_3",
        "water_level_lag_4",
        "rainfall_lag_1",
        "rainfall_lag_2",
        "rainfall_lag_3",
        "rainfall_avg_4",
        "rainfall_avg_8",
    ]

    target_column = "target_water_level_m"

    X = df[feature_columns]
    y = df[target_column]

    # Chronological split: first 80% for training, final 20% for testing
    split_index = int(len(df) * 0.8)
    forecast_steps = 4

    # Purge the final four training rows so their future targets
    # cannot overlap the beginning of the test period.
    X_train = X.iloc[:split_index - forecast_steps]
    y_train = y.iloc[:split_index - forecast_steps]

    X_test = X.iloc[split_index:]
    y_test = y.iloc[split_index:]

    print(f"Training samples: {len(X_train)}")
    print(f"Testing samples: {len(X_test)}")
    print(f"Input features: {len(feature_columns)}")

    model = RandomForestRegressor(
        n_estimators=300,
        max_depth=15,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1,
    )

    print("\nTraining Random Forest...")
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    # Evaluate the model
    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)

    # Simple persistence baseline: assume water level stays unchanged
    baseline_predictions = X_test["water_level_m"]
    baseline_mae = mean_absolute_error(y_test, baseline_predictions)

    print("\nRandom Forest Results")
    print("---------------------")
    print(f"MAE:  {mae:.6f} m")
    print(f"RMSE: {rmse:.6f} m")
    print(f"R²:   {r2:.6f}")

    print("\nPersistence Baseline")
    print("--------------------")
    print(f"MAE:  {baseline_mae:.6f} m")

    # Save trained model and feature names
    model_path.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        {
            "model": model,
            "feature_columns": feature_columns,
        },
        model_path,
    )

    # Save predictions for later comparison and visualization
    results = pd.DataFrame({
        "timestamp": df["timestamp"].iloc[split_index:],
        "target_timestamp": df["target_timestamp"].iloc[split_index:],
        "actual_water_level_m": y_test.to_numpy(),
        "predicted_water_level_m": predictions,
        "baseline_water_level_m": baseline_predictions.to_numpy(),
    })

    results.to_csv(predictions_path, index=False)

    print(f"\nModel saved to: {model_path}")
    print(f"Predictions saved to: {predictions_path}")

    print("\nFeature Importance")
    importance = pd.Series(
        model.feature_importances_,
        index=feature_columns,
    ).sort_values(ascending=False)

    print(importance.to_string())


if __name__ == "__main__":
    train_random_forest()
