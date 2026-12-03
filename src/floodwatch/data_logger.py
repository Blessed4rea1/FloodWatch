import csv
from pathlib import Path


def save_readings(readings, filename="data/processed/readings.csv"):
    """Save sensor readings to a CSV file."""

    output_path = Path(filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    file_exists = output_path.exists()

    with output_path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "station_id",
                "water_level_m",
                "rainfall_mm_h",
            ])

        for reading in readings:
            writer.writerow([
                reading.timestamp.isoformat(),
                reading.station_id,
                reading.water_level_m,
                reading.rainfall_mm_h,
            ])

    return output_path