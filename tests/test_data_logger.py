import csv

from floodwatch.data_logger import save_readings
from floodwatch.simulator import generate_readings


def test_save_readings_creates_csv(tmp_path):
    readings = generate_readings(count=3)

    output_file = tmp_path / "readings.csv"

    save_readings(readings, output_file)

    assert output_file.exists()

    with output_file.open(
        newline="",
        encoding="utf-8"
    ) as file:
        rows = list(csv.reader(file))

    assert len(rows) == 4
    assert rows[0] == [
        "timestamp",
        "station_id",
        "water_level_m",
        "rainfall_mm_h",
    ]


def test_save_readings_appends_data(tmp_path):
    readings = generate_readings(count=2)

    output_file = tmp_path / "readings.csv"

    save_readings(readings, output_file)
    save_readings(readings, output_file)

    with output_file.open(
        newline="",
        encoding="utf-8"
    ) as file:
        rows = list(csv.reader(file))

    assert len(rows) == 5