
import streamlit as st
import pandas as pd

from floodwatch.risk_engine import assess_risk
from floodwatch.trend_analyzer import (
    calculate_rate_of_rise,
    assess_rise_trend,
)
from floodwatch.status_engine import determine_station_status


st.set_page_config(
    page_title="FloodWatch Dashboard",
    page_icon="🌊",
    layout="wide",
)

st.title("🌊 FloodWatch")
st.subheader("Intelligent Flood Monitoring System")

DATA_FILE = "data/processed/readings.csv"

try:
    df = pd.read_csv(DATA_FILE)
    df["timestamp"] = pd.to_datetime(df["timestamp"])

except FileNotFoundError:
    st.error("Sensor data file not found.")
    st.stop()

if df.empty:
    st.warning("No sensor readings available.")
    st.stop()

latest = df.iloc[-1]

latest_risk = assess_risk(latest["water_level_m"])

if len(df) >= 2:
    readings = df.rename(
        columns={
            "water_level_m": "water_level_m",
        }
    )

    from floodwatch.simulator import SensorReading

    sensor_readings = [
        SensorReading(
            timestamp=row.timestamp.to_pydatetime(),
            station_id=row.station_id,
            water_level_m=row.water_level_m,
            rainfall_mm_h=row.rainfall_mm_h,
        )
        for row in df.itertuples(index=False)
    ]

    rate = calculate_rate_of_rise(sensor_readings)
    trend = assess_rise_trend(rate)

else:
    rate = 0.0
    trend = "STABLE"

overall_status = determine_station_status(
    latest_risk,
    trend,
)

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Current Water Level",
    f"{latest['water_level_m']:.3f} m",
)

col2.metric(
    "Current Rainfall",
    f"{latest['rainfall_mm_h']:.2f} mm/h",
)

col3.metric(
    "Rate of Rise",
    f"{rate:.4f} m/hour",
)

col4.metric(
    "Overall Station Status",
    overall_status,
)

if overall_status == "CRITICAL":
    st.error("CRITICAL: Immediate attention required!")

elif overall_status == "WARNING":
    st.warning("WARNING: Water conditions require attention.")

else:
    st.success("NORMAL: No warning condition detected.")

st.markdown("---")

st.subheader("Water Level Monitoring")

st.line_chart(
    df.set_index("timestamp")["water_level_m"]
)

st.subheader("Rainfall Monitoring")

st.line_chart(
    df.set_index("timestamp")["rainfall_mm_h"]
)

st.subheader("Sensor Readings")

st.dataframe(
    df.sort_values("timestamp", ascending=False),
    use_container_width=True,
)

st.caption(
    "FloodWatch prototype | Synthetic demonstration data. "
    "Thresholds are illustrative, not real-world safety standards."
)
