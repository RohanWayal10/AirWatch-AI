# 🌍 AirWatch AI
### Multi-Station Air Pollution Intelligence & PM2.5 Forecasting

[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)](https://streamlit.io/)
[![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-orange)](https://scikit-learn.org/)
[![Status](https://img.shields.io/badge/Status-Deployed-success)](https://airwatch-ai-rohanwayal.streamlit.app/)

**AirWatch AI** is a data science and machine learning project designed to analyze multi-station PM2.5 air pollution observations across India and explore next-hour pollution forecasting.

It combines data collection, data quality validation, exploratory data analysis, feature engineering, machine learning, and an interactive Streamlit dashboard.

## 🚀 Live Demo

**[Open AirWatch AI Dashboard](https://airwatch-ai-rohanwayal.streamlit.app/)**

Explore historical PM2.5 trends, compare monitoring stations, and inspect data quality through the interactive dashboard.

## 📌 Project Highlights

- 8,734 PM2.5 observations analyzed.
- 14 monitoring stations across India.
- Data collection using OpenAQ API v3.
- Data validation and anomaly screening.
- Station-wise pollution analysis.
- Time-series feature engineering.
- Machine learning model comparison.
- Interactive Streamlit dashboard.
- Saved HistGradientBoosting model artifact.

## 🎯 Problem Statement

Air pollution varies across locations and time. Understanding these variations requires reliable monitoring data, systematic data quality checks, and predictive analysis.

AirWatch AI aims to:

- Analyze PM2.5 concentration patterns across multiple monitoring stations.
- Identify unusually high observations for further investigation.
- Understand missing data and station-level data availability.
- Develop machine learning models for next-hour PM2.5 prediction.
- Present insights through an interactive dashboard.

## 📊 Dataset Overview

| Attribute | Details |
|---|---|
| Data source | OpenAQ API v3 |
| Parameter | PM2.5 |
| Monitoring stations | 14 |
| Sensors | 14 |
| Total observations | 8,734 |
| Observation period | November–December 2026 |
| Forecast horizon | Next hour |
| Geographic coverage | Selected stations across India |

The dataset contains historical monitoring observations. It is not a complete representation of India's air quality.

## 🧹 Data Quality & Screening

The project includes a dedicated data validation and screening workflow.

### Validation checks

- Missing sensor IDs and station names.
- Missing and negative PM2.5 values.
- Invalid timestamps.
- Duplicate sensor-timestamp records.
- Invalid coverage percentages.
- Invalid observed and expected counts.

### PM2.5 screening

| Screening category | Project threshold |
|---|---|
| Within project threshold | ≤300 µg/m³ |
| High PM2.5 | >300 and ≤500 µg/m³ |
| Very high PM2.5 | >500 µg/m³ |

These are project-level screening thresholds, not official AQI categories or confirmed sensor-error thresholds.

All observations were retained. Unusual observations were flagged for investigation rather than automatically deleted.

## 🔍 Exploratory Data Analysis

EDA includes:

- Station-wise average and maximum PM2.5.
- Distribution and variability analysis.
- Missing-data and hourly coverage analysis.
- Inter-station correlation analysis.
- High-concentration episode investigation.
- Time-based pollution trend analysis.

Special investigation was conducted for Araria, Kargil, and Vindhyachal due to unusual observations and data-quality concerns.

## ⚙️ Feature Engineering

Features were constructed for next-hour forecasting.

| Feature | Description |
|---|---|
| current_pm25 | Current PM2.5 observation |
| lag_1 | Previous-hour observation |
| lag_3 | Three-hour lag |
| lag_6 | Six-hour lag |
| lag_24 | Twenty-four-hour lag |
| rolling_mean_6h | Previous six-hour rolling average |
| hour | Hour of day |
| day_of_week | Day of week |
| is_weekend | Weekend indicator |
| hour_sin / hour_cos | Cyclical hour encoding |
| station_name | Monitoring station identifier |

Missing observations were not automatically replaced with zero.

## 🤖 Machine Learning

The project compared multiple regression approaches:

- Persistence baseline
- Linear Regression
- Random Forest Regressor
- HistGradientBoosting Regressor

### Validation results

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Persistence | 10.740 | 24.966 | 0.841 |
| Linear Regression | 9.794 | 22.817 | 0.867 |
| Random Forest | 9.677 | 22.181 | 0.875 |
| HistGradientBoosting | 9.835 | 20.829 | 0.889 |

HistGradientBoosting was provisionally selected based on validation RMSE and R².

### Final test evaluation

| Metric | Result |
|---|---:|
| MAE | 8.861 µg/m³ |
| RMSE | 14.249 µg/m³ |
| R² | 0.884 |
| Test samples | 762 |

The model achieved a modest aggregate MAE improvement over the persistence baseline. Performance varied across stations, so the overall metrics should not be interpreted as uniform accuracy across locations.

## 📈 Interactive Dashboard

The Streamlit dashboard currently includes:

- Environmental intelligence overview.
- PM2.5 historical trend visualization.
- Station-wise average PM2.5 comparison.
- Individual station analytics.
- Data quality monitoring.
- Investigation records.

The trained model is included as a saved artifact. Interactive next-hour prediction is a planned dashboard enhancement, not a currently available live forecast.

## 🛠️ Technology Stack

| Category | Tools |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| API | OpenAQ API v3 |
| Dashboard | Streamlit |
| Model Storage | Joblib |
| Development | Jupyter Notebook, Anaconda |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## 📁 Project Structure

```text
AirWatch_AI/
│
├── app/
│   ├── app.py
│   └── data/
│       └── india_pm25_dashboard.csv
│
├── notebooks/
│   ├── 01_data_collection.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   └── 03_feature_engineering.ipynb
│
├── models/
│   └── airwatch_hgb_model.joblib
│
├── data/
│   ├── raw/
│   └── processed/
│
├── reports/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 💻 Run Locally

### 1. Clone repository

```bash
git clone https://github.com/RohanWayal10/AirWatch-AI.git
cd AirWatch-AI
```

### 2. Create environment

```bash
conda create -n airwatch python=3.12
conda activate airwatch
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run dashboard

```bash
streamlit run app/app.py
```

Open the local URL provided by Streamlit in your browser.

## ⚠️ Limitations

- The dataset covers a limited observation period.
- Only 14 monitoring stations are included.
- Station-level data availability varies.
- Missing observations can affect feature availability.
- The model's performance varies between stations.
- Meteorological variables such as wind speed, wind direction, and temperature are not yet incorporated.
- Generalization to unseen monitoring stations has not been established.
- The dashboard uses historical data and is not a live pollution monitoring service.

## 🔮 Future Improvements

- Integrate meteorological data.
- Improve next-hour forecasting.
- Evaluate station-specific models.
- Add explainable AI using SHAP.
- Add pollution episode detection.
- Develop weather-aware pollution analysis.
- Introduce automated data ingestion and monitoring.
- Explore Deep Learning and advanced time-series models.
- Extend the platform with LLM/RAG-based environmental insights.

## 👨‍💻 Author

**Rohan Wayal**

BE Information Technology | Aspiring Data Scientist & ML Engineer

GitHub: [RohanWayal10](https://github.com/RohanWayal10)

Project Repository: [AirWatch AI](https://github.com/RohanWayal10/AirWatch-AI)

## 📜 Disclaimer

AirWatch AI is an educational and portfolio-oriented data science project. Its outputs are intended for analytical and experimental purposes only.

It is not an official AQI reporting platform, public health advisory system, or real-time pollution alert service.

---

**Built with Python, Data Science, Machine Learning, and curiosity for real-world environmental problems.**
