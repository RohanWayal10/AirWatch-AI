# AirWatch AI 🌍
### Multi-Station PM2.5 Intelligence & Next-Hour Forecasting

AirWatch AI is a Data Science and Machine Learning project focused on analysing air pollution patterns and forecasting next-hour PM2.5 concentrations across selected monitoring stations in India.

The project combines air-quality data collection, exploratory data analysis, data quality screening, feature engineering, and machine learning to investigate short-term PM2.5 trends.

> **Project status:** Data Science & ML Prototype — Version 1.0

## 🎯 Objectives

- Collect air-quality observations from OpenAQ.
- Analyse PM2.5 trends across multiple monitoring stations.
- Investigate missing data and unusually high observations.
- Engineer time-series features for forecasting.
- Develop and compare machine learning models.
- Evaluate forecasting performance across different stations.

## 📊 Dataset Overview

| Attribute | Details |
|---|---|
| Data source | OpenAQ API v3 |
| Parameter | PM2.5 |
| Audit dataset records | 8,734 |
| Monitoring stations | 14 |
| Sensors | 14 |
| Observation period | November–December 2026 |
| Forecast horizon | Next hour |

The audit dataset contains 8,734 observations from 14 selected stations.

The forecasting workflow uses a separate hourly modelling dataset. Dataset sizes differ because of temporal alignment, feature engineering, missing observations, and chronological splitting.

## 🧹 Data Quality & Screening

The project includes:

- Missing-value and invalid-timestamp checks.
- Duplicate sensor-timestamp detection.
- Negative PM2.5 value checks.
- Coverage metadata validation.
- Station-wise missing-data analysis.
- Investigation of unusually high observations.
- Data retention and screening policies.

Project-defined screening thresholds:

| PM2.5 concentration | Screening category |
|---|---|
| ≤ 300 µg/m³ | Within project threshold |
| > 300 and ≤ 500 µg/m³ | High PM2.5 |
| > 500 µg/m³ | Very high PM2.5 |

These are project screening thresholds, not official AQI categories or confirmed sensor-quality limits.

High observations are retained for further investigation rather than automatically deleted.

## 🔍 Exploratory Data Analysis

EDA covers:

- Station-wise descriptive statistics.
- PM2.5 distribution analysis.
- Temporal pollution patterns.
- Pairwise station correlations.
- Missing hourly observations.
- Daily data coverage.
- Comparison of station-level pollution patterns.

## ⚙️ Feature Engineering

The forecasting pipeline includes:

- Current PM2.5 concentration.
- Lag features: 1, 3, 6 and 24 hours.
- Six-hour rolling mean.
- Hour of day.
- Day of week.
- Weekend indicator.
- Cyclical hour encoding using sine and cosine.
- Station identity as a categorical feature.

**Prediction target:** PM2.5 concentration at the next hourly observation.

## 🤖 Machine Learning Models

Four approaches were evaluated:

1. Persistence Baseline
2. Linear Regression
3. Random Forest Regressor
4. HistGradientBoosting Regressor

### Validation Results

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Persistence | 10.740 | 24.966 | 0.841 |
| Linear Regression | 9.794 | 22.817 | 0.867 |
| Random Forest | 9.677 | 22.181 | 0.875 |
| HistGradientBoosting | 9.835 | 20.829 | 0.889 |

HistGradientBoosting was provisionally selected based on its validation RMSE and R².

### Final Test Results

| Metric | Result |
|---|---:|
| MAE | 8.861 µg/m³ |
| RMSE | 14.249 µg/m³ |
| R² | 0.884 |
| Test samples | 762 |

The persistence baseline achieved a test MAE of 9.109 µg/m³. HistGradientBoosting improved MAE by approximately 2.72%.

The improvement is modest and should not be interpreted as proof of strong operational forecasting performance.

## 📍 Station-Wise Evaluation

The model demonstrates varying performance across stations.

Higher test MAE values were observed at:

- Araria: 23.075 µg/m³
- Kargil: 17.696 µg/m³
- Jaisalmer: 13.909 µg/m³
- Vindhyachal: 13.638 µg/m³

This highlights the importance of station-level evaluation rather than relying only on aggregate metrics.

## 🏗️ Project Structure

```text
AirWatch_AI/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_collection.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   └── 03_feature_engineering.ipynb
│
├── src/
├── models/
├── app/
├── reports/
│   ├── daily_coverage_summary.csv
│   ├── data_validation_report.csv
│   ├── pm25_screening_summary.csv
│   ├── station_screening_summary.csv
│   ├── station_missing_data_summary.csv
│   ├── dataset_metadata.json
│   └── model_error_analysis.md
│
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 🛠️ Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn
- Jupyter Notebook
- OpenAQ API v3

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd AirWatch_AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

Create a `.env` file in the project root:

```env
OPENAQ_API_KEY=your_api_key_here
```

Never commit your actual `.env` file or API key.

### 5. Launch Jupyter Notebook

```bash
jupyter notebook
```

Run the notebooks in sequence when reproducing the workflow. Existing processed datasets and reports can also be inspected independently.

## ⚠️ Limitations

- The dataset covers a limited observation period.
- Only 14 monitoring stations are included.
- Missing-data levels differ between stations.
- Model performance varies across locations.
- High-concentration observations can produce substantial prediction errors.
- External weather and meteorological variables are not included.
- Generalisation to unseen stations has not been established.
- The current model predicts one hour ahead only.
- The prototype is not a real-time public pollution alert system.

## 🔮 Future Scope

### Data Science & Machine Learning
- Expand historical data collection.
- Add meteorological and weather variables.
- Improve station-level model performance.
- Investigate additional time-series forecasting methods.

### Deep Learning
- Explore LSTM and other sequence models.
- Evaluate temporal deep learning architectures.

### Generative AI
- Build a pollution intelligence assistant.
- Add retrieval-augmented generation (RAG) for environmental information.

### Deployment & MLOps
- Develop an interactive monitoring dashboard.
- Build automated data ingestion.
- Add model monitoring and scheduled forecasting.

## 📄 Reports

Detailed reports are available in the `reports/` directory, including data validation, screening, missing-data analysis, metadata, and model error analysis.

## ⚖️ Disclaimer

AirWatch AI is an educational and portfolio-oriented research prototype. Its predictions are not official air-quality measurements, regulatory assessments, or health advisories.

## 👨‍💻 Author

Developed as an independent Data Science and Machine Learning portfolio project.