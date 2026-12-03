def calculate_rate_of_rise(readings):
    """
    Calculate water-level rate of rise in metres per hour.
    Uses the first and last readings.
    """
    if len(readings) < 2:
        raise ValueError("At least two readings are required")

    first = readings[0]
    last = readings[-1]

    elapsed_hours = (
        last.timestamp - first.timestamp
    ).total_seconds() / 3600

    if elapsed_hours <= 0:
        raise ValueError("Reading timestamps must increase")

    change = last.water_level_m - first.water_level_m

    return change / elapsed_hours
def assess_rise_trend(rate_of_rise, warning_rate=0.10):
    """
    Classify the rate of water-level change.

    Threshold is illustrative, not a real-world safety standard.
    """
    if rate_of_rise >= warning_rate:
        return "RAPID_RISE"

    if rate_of_rise > 0:
        return "SLOW_RISE"

    if rate_of_rise < 0:
        return "FALLING"

    return "STABLE"