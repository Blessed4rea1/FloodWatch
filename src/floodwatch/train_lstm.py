
import joblib
import numpy as np
import pandas as pd
import tensorflow as tf

from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Input, LSTM, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau


def train_lstm():
    tf.keras.utils.set_random_seed(42)

    data_path = Path("data/processed/historical_readings.csv")
    output_dir = Path("data/processed")

    model_path = output_dir / "lstm_model.keras"
    scaler_path = output_dir / "lstm_scaler.joblib"
    predictions_path = output_dir / "lstm_predictions.csv"

    df = pd.read_csv(data_path)

    feature_columns = [
        "rainfall_mm_h",
        "water_level_m",
    ]

    sequence_length = 16
    forecast_steps = 4

    features = df[feature_columns].to_numpy(dtype=np.float32)
    water_levels = df["water_level_m"].to_numpy(dtype=np.float32)

    split_index = int(len(df) * 0.8)

    # Scale inputs using training data only
    feature_scaler = StandardScaler()
    feature_scaler.fit(features[:split_index])

    scaled_features = feature_scaler.transform(features).astype(np.float32)

    X_train, y_train = [], []
    X_test, y_test = [], []
    test_timestamps, test_baseline = [], []

    for end_index in range(sequence_length - 1, len(df) - forecast_steps):

        target_index = end_index + forecast_steps

        sequence = scaled_features[
            end_index - sequence_length + 1:end_index + 1
        ]

        target = water_levels[target_index]

        if target_index < split_index:
            X_train.append(sequence)
            y_train.append(target)
        else:
            X_test.append(sequence)
            y_test.append(target)
            test_timestamps.append(df["timestamp"].iloc[target_index])
            test_baseline.append(water_levels[end_index])

    X_train = np.asarray(X_train, dtype=np.float32)
    y_train = np.asarray(y_train, dtype=np.float32)

    X_test = np.asarray(X_test, dtype=np.float32)
    y_test = np.asarray(y_test, dtype=np.float32)

    test_baseline = np.asarray(test_baseline, dtype=np.float32)

    # Chronological training/validation split
    validation_index = int(len(X_train) * 0.9)

    X_fit = X_train[:validation_index]
    X_val = X_train[validation_index:]

    y_fit = y_train[:validation_index]
    y_val = y_train[validation_index:]

    # Scale target using the fitting subset only
    target_scaler = StandardScaler()
    y_fit_scaled = target_scaler.fit_transform(
        y_fit.reshape(-1, 1)
    ).flatten()

    y_val_scaled = target_scaler.transform(
        y_val.reshape(-1, 1)
    ).flatten()

    print(f"Training sequences: {len(X_fit)}")
    print(f"Validation sequences: {len(X_val)}")
    print(f"Testing sequences: {len(X_test)}")

    model = Sequential([
        Input(shape=(sequence_length, len(feature_columns))),
        LSTM(32),
        Dropout(0.1),
        Dense(16, activation="relu"),
        Dense(1),
    ])

    model.compile(
        optimizer=tf.keras.optimizers.Adam(
            learning_rate=0.0005
        ),
        loss="mean_squared_error",
        metrics=["mean_absolute_error"],
    )

    callbacks = [
        EarlyStopping(
            monitor="val_loss",
            patience=8,
            restore_best_weights=True,
        ),
        ReduceLROnPlateau(
            monitor="val_loss",
            factor=0.5,
            patience=3,
            min_lr=0.00001,
        ),
    ]

    print("\nTraining improved LSTM...")

    model.fit(
        X_fit,
        y_fit_scaled,
        validation_data=(X_val, y_val_scaled),
        epochs=50,
        batch_size=32,
        callbacks=callbacks,
        shuffle=False,
        verbose=1,
    )

    scaled_predictions = model.predict(X_test, verbose=0)

    predictions = target_scaler.inverse_transform(
        scaled_predictions
    ).flatten()

    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)

    baseline_mae = mean_absolute_error(y_test, test_baseline)

    print("\nImproved LSTM Results")
    print("---------------------")
    print(f"MAE:  {mae:.6f} m")
    print(f"RMSE: {rmse:.6f} m")
    print(f"R²:   {r2:.6f}")

    print("\nPersistence Baseline")
    print("--------------------")
    print(f"MAE:  {baseline_mae:.6f} m")

    output_dir.mkdir(parents=True, exist_ok=True)

    model.save(model_path)

    joblib.dump(
        {
            "feature_scaler": feature_scaler,
            "target_scaler": target_scaler,
            "feature_columns": feature_columns,
            "sequence_length": sequence_length,
            "forecast_steps": forecast_steps,
        },
        scaler_path,
    )

    results = pd.DataFrame({
        "target_timestamp": test_timestamps,
        "actual_water_level_m": y_test,
        "predicted_water_level_m": predictions,
        "baseline_water_level_m": test_baseline,
    })

    results.to_csv(predictions_path, index=False)

    print(f"\nModel saved to: {model_path}")
    print(f"Scalers saved to: {scaler_path}")
    print(f"Predictions saved to: {predictions_path}")


if __name__ == "__main__":
    train_lstm()
