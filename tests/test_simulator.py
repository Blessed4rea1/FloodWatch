
import pytest

from floodwatch.simulator import generate_readings


def test_simulator_generates_correct_number_of_readings():
    readings = generate_readings(count=24)
    assert len(readings) == 24


def test_simulator_generates_non_negative_values():
    readings = generate_readings()

    for reading in readings:
        assert reading.water_level_m >= 0
        assert reading.rainfall_mm_h >= 0


def test_simulator_uses_correct_station_id():
    readings = generate_readings(station_id="station-001")

    for reading in readings:
        assert reading.station_id == "station-001"


def test_readings_are_15_minutes_apart():
    readings = generate_readings(count=3)

    difference = readings[1].timestamp - readings[0].timestamp

    assert difference.total_seconds() == 900


def test_invalid_count_is_rejected():
    with pytest.raises(ValueError):
        generate_readings(count=0)
