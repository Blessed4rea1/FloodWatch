import pytest

from floodwatch.status_engine import determine_station_status


@pytest.mark.parametrize(
    "water_risk, trend, expected",
    [
        ("NORMAL", "STABLE", "NORMAL"),
        ("NORMAL", "SLOW_RISE", "NORMAL"),
        ("NORMAL", "RAPID_RISE", "WARNING"),
        ("WARNING", "STABLE", "WARNING"),
        ("CRITICAL", "STABLE", "CRITICAL"),
        ("CRITICAL", "RAPID_RISE", "CRITICAL"),
    ],
)
def test_station_status(water_risk, trend, expected):
    assert determine_station_status(water_risk, trend) == expected
