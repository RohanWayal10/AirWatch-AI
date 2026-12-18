
# AirWatch AI – Exploratory Data Analysis

## 1. Project Overview

AirWatch AI is an air pollution intelligence project focused on
analysing PM2.5 measurements across selected monitoring stations
in India.

The current version focuses on data collection, data quality
assessment, exploratory data analysis and preparation for
machine learning-based PM2.5 forecasting.

## 2. Dataset Overview

- Data source: OpenAQ API
- Geographic scope: Selected stations across India
- Pollutant: PM2.5
- Number of stations: 14
- Time interval: Hourly
- Dataset shape: 681 rows × 14 stations
- Expected observations: 9,534
- Valid observations: 8,290
- Missing observations: 1,244
- Overall completeness: 86.95%

The dataset represents an approximately 28-day observation
window, including partial first and last calendar days.

## 3. Data Quality Findings

- Missing observations were identified across stations.
- No missing values were automatically replaced with zero.
- High and extreme readings were retained for investigation.
- Station-wise and daily coverage were evaluated.
- Temporal gaps were preserved for transparent analysis.

## 4. Station-wise Analysis

Araria recorded the highest mean PM2.5 concentration
among the selected stations at approximately 230.57 µg/m³.

Other relatively high station averages included:

- Vindhyachal STPS: 84.07 µg/m³
- Sadar Bazar, Jaisalmer: 72.37 µg/m³
- Phase-4 GIDC, Vatva: 67.75 µg/m³

Tarapur recorded the lowest station average at approximately
27.25 µg/m³.

These are observed dataset averages, not permanent city-level
pollution rankings.

## 5. Correlation Analysis

The correlation heatmap identified moderate positive
associations between some station time series.

Examples:
- Araria and Barrackpore: approximately +0.63
- Elamkulam and Vijay Nagar: approximately +0.60
- Barrackpore and Tarapur: approximately +0.56

Correlation does not establish causation.
Pairwise observation counts must be considered when
interpreting these relationships.

## 6. Temporal Patterns

Hourly analysis suggested that several stations experienced
lower average PM2.5 readings during morning hours and
increased readings during afternoon hours.

However, patterns varied across stations.

These observations describe the selected observation period
and should not be treated as permanent seasonal patterns.

## 7. Daily Data Coverage

Daily coverage was evaluated using India Standard Time
and expected observations within the available dataset window.

A 75% daily coverage threshold was used for initial
analytical screening.

- Elamkulam: 100% average daily coverage
- NASA GSFC: 72.23% average daily coverage
- Barrackpore: 91.24%
- Amravati: 91.09%

Some stations had days with very low or zero observations.

## 8. Limitations

- Only 14 stations are included.
- The observation window is relatively short.
- Missing hourly observations may affect temporal analysis.
- Station measurements may not represent entire cities.
- The dataset is not sufficient to establish long-term
  seasonal or annual pollution trends.
- AQI cannot be derived directly from PM2.5 alone.

## 9. Conclusion

The exploratory analysis established an initial understanding
of PM2.5 variation, station-level differences, temporal
patterns and data completeness.

The dataset will now be prepared for baseline
machine learning experiments.

Future work will focus on temporal feature engineering,
chronological validation and PM2.5 forecasting.
