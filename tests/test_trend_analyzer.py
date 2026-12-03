from floodwatch.trend_analyzer import assess_rise_trend
import pytest
from datetime import datetime, timedelta, timezone

from floodwatch.simulator import SensorReading
from floodwatch.trend_analyzer import calculate_rate_of_rise


def test_rate_of_rise():
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)

    readings = [
        SensorReading(
            timestamp=start,
            station_id="station-001",
            water_level_m=1.0,
            rainfall_mm_h=2.0,
        ),
        SensorReading(
            timestamp=start + timedelta(hours=1),
            station_id="station-001",
            water_level_m=2.0,
            rainfall_mm_h=3.0,
        ),
    ]

    assert calculate_rate_of_rise(readings) == pytest.approx(1.0)


def test_falling_water_level():
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)

    readings = [
        SensorReading(start, "station-001", 2.0, 2.0),
        SensorReading(start + timedelta(hours=1), "station-001", 1.5, 1.0),
    ]

    assert calculate_rate_of_rise(readings) == pytest.approx(-0.5)


def test_requires_two_readings():
    with pytest.raises(ValueError):
        calculate_rate_of_rise([])
def test_rapid_rise():
    assert assess_rise_trend(0.15) == "RAPID_RISE"


def test_slow_rise():
    assert assess_rise_trend(0.05) == "SLOW_RISE"


def test_falling_water():
    assert assess_rise_trend(-0.05) == "FALLING"


def test_stable_water():
    assert assess_rise_trend(0.0) == "STABLE"