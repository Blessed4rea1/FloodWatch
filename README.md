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
## Machine Learning & Model Evaluation

FloodWatch includes two machine-learning approaches for forecasting water levels one hour ahead:

- **Random Forest Regressor** — a tree-based regression model.
- **LSTM Neural Network** — a recurrent neural network designed for time-series data.

Both models are evaluated against a persistence baseline, which assumes the future water level remains equal to the latest observed level.

### Model Performance

The following results were obtained using a chronological test split with 1,998 matched test samples.

| Model | MAE (m) | RMSE (m) | R² |
|---|---:|---:|---:|
| Random Forest | 0.010624 | 0.015203 | 0.973889 |
| LSTM | 0.010759 | 0.015148 | 0.974080 |
| Persistence Baseline | 0.013810 | 0.019488 | 0.957096 |

![FloodWatch model performance comparison](docs/images/model_performance_comparison.png)

### Actual vs Predicted Water Levels

The chart below compares observed water levels with predictions from both machine-learning models and the persistence baseline.

![FloodWatch prediction comparison](docs/images/model_prediction_comparison.png)

### Experimental Limitations

- The historical dataset is synthetically generated and does not represent validated real-world hydrological measurements.
- The models have not been validated for operational flood warnings.
- Future rainfall observations are not available to the forecasting models.
- Performance metrics represent experiments on controlled synthetic data, not real-world forecasting accuracy.

## Project Status

Currently under active development. The project includes a flood-monitoring prototype, automated testing, continuous integration, synthetic historical data generation, machine-learning forecasting, and model evaluation.

## Important Disclaimer

FloodWatch is an educational and experimental project. Its simulated readings, thresholds, and model predictions must not be used as a substitute for official flood warnings, emergency services, or validated hydrological systems.

## Project Status

Currently under active development. The project is being developed incrementally, with plans to expand its data acquisition, analysis, and monitoring capabilities.

## Important Disclaimer

FloodWatch currently uses synthetic demonstration data and illustrative risk thresholds. It is an educational software prototype, not a validated flood forecasting system or a certified public safety warning system.