
import math


def assess_risk(
    water_level_m: float,
    warning_threshold_m: float = 2.0,
    critical_threshold_m: float = 3.0,
) -> str:
    """Classify water level using configurable demonstration thresholds."""

    values = (water_level_m, warning_threshold_m, critical_threshold_m)

    if not all(math.isfinite(value) for value in values):
        raise ValueError("All values must be finite numbers")

    if water_level_m < 0:
        raise ValueError("Water level cannot be negative")

    if warning_threshold_m <= 0:
        raise ValueError("Warning threshold must be positive")

    if critical_threshold_m <= warning_threshold_m:
        raise ValueError(
            "Critical threshold must exceed warning threshold"
        )

    if water_level_m >= critical_threshold_m:
        return "CRITICAL"

    if water_level_m >= warning_threshold_m:
        return "WARNING"

    return "NORMAL"
