
import matplotlib

# Use a non-interactive backend that saves images to files
matplotlib.use("Agg")

import matplotlib.pyplot as plt

from floodwatch.data_analyzer import analyze_readings


def plot_water_levels():
    df = analyze_readings()

    plt.figure(figsize=(10, 5))

    plt.plot(
        df["timestamp"],
        df["water_level_m"],
        marker="o",
        label="Water Level",
    )

    plt.axhline(
        y=2.0,
        linestyle="--",
        label="Warning Threshold",
    )

    plt.axhline(
        y=3.0,
        linestyle="--",
        label="Critical Threshold",
    )

    plt.title("FloodWatch - Water Level Monitoring")
    plt.xlabel("Time")
    plt.ylabel("Water Level (m)")

    plt.xticks(rotation=45)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    output_file = "data/processed/water_level_chart.png"

    plt.savefig(output_file, dpi=150)

    plt.close()

    print(f"\nChart saved successfully: {output_file}")


if __name__ == "__main__":
    plot_water_levels()
