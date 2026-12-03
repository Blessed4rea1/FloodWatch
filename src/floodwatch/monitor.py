from floodwatch.data_logger import save_readings
from floodwatch.simulator import generate_readings
from floodwatch.risk_engine import assess_risk
from floodwatch.trend_analyzer import (
    calculate_rate_of_rise,
    assess_rise_trend,
)
from floodwatch.status_engine import determine_station_status


def monitor_station(station_id="demo-001", count=24):
    readings = generate_readings(
        station_id=station_id,
        count=count
    )

    saved_file = save_readings(readings)
    print(f"\nSensor readings saved to: {saved_file}")

    print("\n--- FloodWatch Station Monitor ---")

    for reading in readings:
        risk = assess_risk(reading.water_level_m)

        print(
            f"{reading.timestamp.isoformat()} | "
            f"Station: {reading.station_id} | "
            f"Water: {reading.water_level_m:.3f} m | "
            f"Rainfall: {reading.rainfall_mm_h:.2f} mm/h | "
            f"Risk: {risk}"
        )

    if len(readings) >= 2:
        rate = calculate_rate_of_rise(readings)
        trend = assess_rise_trend(rate)

        latest_risk = assess_risk(readings[-1].water_level_m)

        overall_status = determine_station_status(
            latest_risk,
            trend
        )

        print("\n--- FloodWatch Station Summary ---")
        print(f"Latest water level: {readings[-1].water_level_m:.3f} m")
        print(f"Water-level risk: {latest_risk}")
        print(f"Average rate of rise: {rate:.4f} m/hour")
        print(f"Trend: {trend}")
        print(f"OVERALL STATION STATUS: {overall_status}")


if __name__ == "__main__":
    monitor_station()