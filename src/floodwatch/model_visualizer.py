
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np


INPUT_FILE = "data/processed/model_comparison.csv"
OUTPUT_DIR = Path("data/processed")


def calculate_metrics(actual, predicted):
    """Calculate regression evaluation metrics."""
    return {
        "MAE": mean_absolute_error(actual, predicted),
        "RMSE": np.sqrt(mean_squared_error(actual, predicted)),
        "R2": r2_score(actual, predicted),
    }


def create_performance_chart(df):
    """Compare model performance using MAE, RMSE and R²."""

    actual = df["actual_water_level_m_rf"]

    results = {
        "Random Forest": calculate_metrics(
            actual, df["predicted_water_level_m_rf"]
        ),
        "LSTM": calculate_metrics(
            actual, df["predicted_water_level_m_lstm"]
        ),
        "Persistence": calculate_metrics(
            actual, df["baseline_water_level_m_rf"]
        ),
    }

    metrics = ["MAE", "RMSE", "R2"]
    titles = [
        "Mean Absolute Error (m)",
        "Root Mean Squared Error (m)",
        "R² Score",
    ]

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    for ax, metric, title in zip(axes, metrics, titles):
        models = list(results.keys())
        values = [results[model][metric] for model in models]

        bars = ax.bar(models, values)
        ax.set_title(title)
        ax.set_ylabel("Score")
        ax.tick_params(axis="x", rotation=15)
        ax.grid(axis="y", alpha=0.3)

        for bar, value in zip(bars, values):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                f"{value:.4f}",
                ha="center",
                va="bottom",
                fontsize=9,
            )

    fig.suptitle(
        "FloodWatch: Model Performance Comparison",
        fontsize=15,
    )
    fig.tight_layout()

    output = OUTPUT_DIR / "model_performance_comparison.png"
    fig.savefig(output, dpi=300, bbox_inches="tight")
    plt.close(fig)

    print(f"Performance chart saved to: {output}")


def create_prediction_chart(df):
    """Plot actual and predicted water levels over time."""

    # Display the first 300 test samples for readability.
    sample = df.head(300).copy()
    sample["target_timestamp"] = pd.to_datetime(
        sample["target_timestamp"]
    )

    plt.figure(figsize=(15, 6))

    plt.plot(
        sample["target_timestamp"],
        sample["actual_water_level_m_rf"],
        label="Actual water level",
        linewidth=2,
    )

    plt.plot(
        sample["target_timestamp"],
        sample["predicted_water_level_m_rf"],
        label="Random Forest prediction",
        linestyle="--",
    )

    plt.plot(
        sample["target_timestamp"],
        sample["predicted_water_level_m_lstm"],
        label="LSTM prediction",
        linestyle=":",
    )

    plt.plot(
        sample["target_timestamp"],
        sample["baseline_water_level_m_rf"],
        label="Persistence baseline",
        linestyle="-.",
        alpha=0.8,
    )

    plt.title("FloodWatch: Water-Level Forecast Comparison")
    plt.xlabel("Forecast timestamp")
    plt.ylabel("Water level (m)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.xticks(rotation=30)
    plt.tight_layout()

    output = OUTPUT_DIR / "model_prediction_comparison.png"
    plt.savefig(output, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Prediction chart saved to: {output}")


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(INPUT_FILE)

    create_performance_chart(df)
    create_prediction_chart(df)

    print("\nBoth visualization charts were generated successfully.")


if __name__ == "__main__":
    main()
