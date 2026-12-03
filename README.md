# FloodWatch

**Intelligent Flood Monitoring and Early Warning System**

FloodWatch is an educational flood-monitoring prototype that simulates water-level and rainfall measurements, analyses changing environmental conditions, and identifies potential flood risks.

The project combines Python-based data processing, risk assessment, time-series analysis, machine-learning forecasting, data visualisation, and an interactive Streamlit dashboard.

## Features

- **Sensor Simulation:** Generates synthetic water-level and rainfall readings.
- **Risk Assessment:** Classifies water levels as NORMAL, WARNING, or CRITICAL using configurable thresholds.
- **Trend Analysis:** Calculates the average rate of water-level rise.
- **Station Status:** Combines water-level risk and trend information.
- **Data Logging:** Stores sensor readings in CSV format.
- **Data Analysis:** Calculates descriptive statistics from recorded readings.
- **Visualisation:** Generates water-level charts and model performance comparisons.
- **Interactive Dashboard:** Displays monitoring metrics, station status, charts, and sensor data using Streamlit.
- **Machine Learning:** Implements Random Forest and LSTM models for one-hour-ahead water-level forecasting.
- **Model Evaluation:** Compares forecasting models against a persistence baseline.
- **Automated Testing:** Includes unit tests using pytest.
- **Continuous Integration:** Uses GitHub Actions to automatically run tests.

## Technologies Used

| Area | Technologies |
|---|---|
| Programming | Python |
| Data Processing | NumPy, Pandas |
| Visualisation | Matplotlib |
| Dashboard | Streamlit |
| Machine Learning | Scikit-learn, TensorFlow / Keras |
| Model Persistence | Joblib |
| Testing | Pytest |
| Version Control | Git and GitHub |
| Continuous Integration | GitHub Actions |

## Project Structure

```text
FloodWatch/
â”œâ”€â”€ .github/
â”‚   â””â”€â”€ workflows/
â”‚       â””â”€â”€ tests.yml
â”œâ”€â”€ cpp/
â”‚   â”œâ”€â”€ include/
â”‚   â””â”€â”€ src/
â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ raw/
â”‚   â””â”€â”€ processed/
â”œâ”€â”€ docs/
â”‚   â””â”€â”€ images/
â”‚       â”œâ”€â”€ model_performance_comparison.png
â”‚       â””â”€â”€ model_prediction_comparison.png
â”œâ”€â”€ src/
â”‚   â””â”€â”€ floodwatch/
â”‚       â”œâ”€â”€ simulator.py
â”‚       â”œâ”€â”€ risk_engine.py
â”‚       â”œâ”€â”€ monitor.py
â”‚       â”œâ”€â”€ trend_analyzer.py
â”‚       â”œâ”€â”€ status_engine.py
â”‚       â”œâ”€â”€ data_logger.py
â”‚       â”œâ”€â”€ data_analyzer.py
â”‚       â”œâ”€â”€ visualizer.py
â”‚       â”œâ”€â”€ dashboard.py
â”‚       â”œâ”€â”€ historical_data_generator.py
â”‚       â”œâ”€â”€ dataset_builder.py
â”‚       â”œâ”€â”€ train_random_forest.py
â”‚       â”œâ”€â”€ train_lstm.py
â”‚       â”œâ”€â”€ compare_models.py
â”‚       â””â”€â”€ model_visualizer.py
â”œâ”€â”€ tests/
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ requirements-ml.txt
â”œâ”€â”€ README.md
â””â”€â”€ LICENSE
```

## Getting Started

### Prerequisites

- Python 3.13
- Git
- pip

### 1. Clone the repository

```powershell
git clone https://github.com/Blessed4rea1/FloodWatch.git
cd FloodWatch
```

### 2. Create a virtual environment

On Windows PowerShell:

```powershell
py -3.13 -m venv .venv
```

### 3. Install core dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

This installs the packages required for the core monitoring system, dashboard, visualisation, and automated tests.

### 4. Install optional machine-learning dependencies

To use the Random Forest and LSTM forecasting components:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-ml.txt
```

This installs Scikit-learn, TensorFlow, and Joblib in addition to the core dependencies.

## Running FloodWatch

The following commands are for Windows PowerShell.

### Run the monitoring system

Set the Python source path:

```powershell
$env:PYTHONPATH = "src"
```

Run the monitoring prototype:

```powershell
.\.venv\Scripts\python.exe -m floodwatch.monitor
```

### Launch the interactive dashboard

```powershell
$env:PYTHONPATH = "src"
.\.venv\Scripts\python.exe -m streamlit run src/floodwatch/dashboard.py
```

Streamlit will provide a local URL that you can open in your browser.

## Running Tests

Run the automated test suite:

```powershell
$env:PYTHONPATH = "src"
.\.venv\Scripts\python.exe -m pytest -v
```

The project currently includes **26 automated tests** covering the simulator, risk engine, trend analyser, station status, and data logger.

GitHub Actions also runs the test suite automatically when changes are pushed to the main branch or a pull request is opened.

## Machine Learning and Model Evaluation

FloodWatch includes two machine-learning approaches for forecasting water levels one hour ahead:

- **Random Forest Regressor:** A tree-based regression model.
- **LSTM Neural Network:** A recurrent neural network designed for sequential time-series data.

Both models are evaluated against a persistence baseline, which assumes that the future water level remains equal to the latest observed level.

### Model Performance

The following results were obtained using a chronological test split with 1,998 matched test samples.

| Model | MAE (m) | RMSE (m) | RÂ² |
|---|---:|---:|---:|
| Random Forest | 0.010624 | 0.015203 | 0.973889 |
| LSTM | 0.010759 | 0.015148 | 0.974080 |
| Persistence Baseline | 0.013810 | 0.019488 | 0.957096 |

### Model Performance Comparison

![FloodWatch model performance comparison](docs/images/model_performance_comparison.png)

### Actual vs Predicted Water Levels

The following chart compares observed water levels with predictions from both machine-learning models and the persistence baseline.

![FloodWatch prediction comparison](docs/images/model_prediction_comparison.png)

### Experimental Limitations

- The historical dataset is synthetically generated and does not represent validated real-world hydrological measurements.
- The models have not been validated for operational flood forecasting.
- Future rainfall observations are not available to the forecasting models.
- Performance metrics represent experiments on controlled synthetic data, not real-world forecasting accuracy.

## Current Project Status

**Under active development.**

The current implementation includes:

- A flood-monitoring prototype.
- Synthetic sensor data generation.
- Risk assessment and trend analysis.
- An interactive monitoring dashboard.
- Random Forest and LSTM forecasting experiments.
- Model evaluation and visualisation.
- Automated tests and continuous integration.

Future development may include real sensor integration, improved forecasting methods, and more extensive validation.

## Important Disclaimer

FloodWatch is an educational and experimental software prototype. Its simulated readings, illustrative thresholds, and machine-learning predictions must not be used as a substitute for official flood warnings, emergency services, or validated hydrological systems. It is not a certified public-safety warning system.
