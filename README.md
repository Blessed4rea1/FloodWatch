# FloodWatch
Intelligent Flood Monitoring and Early Warning System
## Overview

FloodWatch is a prototype flood monitoring and early warning system designed to simulate water-level and rainfall measurements, analyze changing conditions, and identify potential flood risks.

The project combines Python-based data processing, risk assessment, data visualization, and an interactive dashboard.

## Features

- **Sensor Simulation:** Generates synthetic water-level and rainfall readings.
- **Risk Assessment:** Classifies water levels as NORMAL, WARNING, or CRITICAL.
- **Trend Analysis:** Calculates the average rate of water-level rise.
- **Station Status:** Combines water-level risk and trend information.
- **Data Logging:** Stores sensor readings in CSV format.
- **Data Analysis:** Calculates basic statistics from recorded readings.
- **Visualization:** Generates water-level charts.
- **Interactive Dashboard:** Displays monitoring metrics and sensor data using Streamlit.
- **Automated Testing:** Includes unit tests using pytest.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit
- Pytest
- Git and GitHub

## Project Structure

```text
FloodWatch/
├── src/
│   └── floodwatch/
├── tests/
├── data/
│   ├── raw/
│   └── processed/
├── cpp/
├── docs/
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Blessed4rea1/FloodWatch.git
cd FloodWatch
```

### 2. Install dependencies

```bash
pip install numpy pandas matplotlib streamlit pytest
```

### 3. Run the monitoring system

```bash
$env:PYTHONPATH = "src"
python -m floodwatch.monitor
```

### 4. Launch the dashboard

```bash
$env:PYTHONPATH = "src"
streamlit run src/floodwatch/dashboard.py
```

## Running Tests

```bash
$env:PYTHONPATH = "src"
python -m pytest -v
```

## Project Status

Currently under active development. The project is being developed incrementally, with plans to expand its data acquisition, analysis, and monitoring capabilities.

## Important Disclaimer

FloodWatch currently uses synthetic demonstration data and illustrative risk thresholds. It is an educational software prototype, not a validated flood forecasting system or a certified public safety warning system.