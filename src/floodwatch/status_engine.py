def determine_station_status(water_risk, trend):
    """
    Combine water-level risk and trend into an overall status.
    """

    if water_risk == "CRITICAL":
        return "CRITICAL"

    if water_risk == "WARNING":
        return "WARNING"

    if trend == "RAPID_RISE":
        return "WARNING"

    return "NORMAL"