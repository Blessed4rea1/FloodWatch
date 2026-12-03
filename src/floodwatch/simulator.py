
import random
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


@dataclass(frozen=True)
class SensorReading:
    timestamp: datetime
    station_id: str
    water_level_m: float
    rainfall_mm_h: float


def generate_readings(station_id="demo-001", count=24, seed=42):
    """Generate reproducible synthetic flood sensor readings."""

    if count < 1:
        raise ValueError("Count must be at least 1")

    rng = random.Random(seed)
    timestamp = datetime.now(timezone.utc)
    water_level = 1.2

    readings = []

    for i in range(count):
        rainfall = max(0.0, rng.gauss(2.0, 4.0))

        # Simplified relationship for synthetic demonstration data
        water_level += rainfall * 0.002 + rng.gauss(0.0, 0.015)
        water_level = max(0.0, water_level)

        reading = SensorReading(
            timestamp=timestamp + timedelta(minutes=15 * i),
            station_id=station_id,
            water_level_m=water_level,
            rainfall_mm_h=rainfall,
        )

        readings.append(reading)

    return readings


if __name__ == "__main__":
    data = generate_readings()

    for reading in data:
        print(
            f"{reading.timestamp.isoformat()} | "
            f"Station: {reading.station_id} | "
            f"Water: {reading.water_level_m:.3f} m | "
            f"Rainfall: {reading.rainfall_mm_h:.2f} mm/h"
        )
