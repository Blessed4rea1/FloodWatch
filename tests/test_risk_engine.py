
import pytest

from floodwatch.risk_engine import assess_risk


def test_normal_water_level():
    assert assess_risk(1.5) == "NORMAL"


def test_warning_water_level():
    assert assess_risk(2.0) == "WARNING"


def test_critical_water_level():
    assert assess_risk(3.0) == "CRITICAL"


def test_custom_thresholds():
    result = assess_risk(
        water_level_m=4.0,
        warning_threshold_m=3.0,
        critical_threshold_m=5.0,
    )

    assert result == "WARNING"


def test_negative_water_level_is_rejected():
    with pytest.raises(ValueError):
        assess_risk(-1.0)


def test_invalid_threshold_order_is_rejected():
    with pytest.raises(ValueError):
        assess_risk(
            water_level_m=2.0,
            warning_threshold_m=3.0,
            critical_threshold_m=2.5,
        )
