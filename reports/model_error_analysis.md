# AirWatch AI — Model Error Analysis

## 1. Selected Model

HistGradientBoosting was selected provisionally
based on validation RMSE and R².

## 2. Final Test Performance

| Metric | Result |
|---|---:|
| MAE | 8.861 µg/m³ |
| RMSE | 14.249 µg/m³ |
| R² | 0.884 |
| Test samples | 762 |

## 3. Model Comparison

| Model | Validation MAE | Validation RMSE | Validation R² |
|---|---:|---:|---:|
| Persistence | 10.740 | 24.966 | 0.841 |
| Linear Regression | 9.794 | 22.817 | 0.867 |
| Random Forest | 9.677 | 22.181 | 0.875 |
| HistGradientBoosting | 9.835 | 20.829 | 0.889 |

Random Forest achieved the lowest validation MAE.
HistGradientBoosting achieved the lowest validation RMSE
and highest validation R².

## 4. Station-wise Error Analysis

Higher errors were observed at:

- Araria: MAE 23.075
- Kargil: MAE 17.696
- Jaisalmer: MAE 13.909
- Vindhyachal: MAE 13.638

Performance varies considerably across stations.

## 5. Residual Analysis

- Mean residual: -0.543 µg/m³
- Median residual: -0.354 µg/m³
- Mean absolute error: 8.861 µg/m³
- Maximum absolute error: 91.318 µg/m³

Negative residuals indicate overprediction.
Positive residuals indicate underprediction.

## 6. Baseline Comparison

- Persistence baseline test MAE: 9.109 µg/m³
- HistGradientBoosting test MAE: 8.861 µg/m³
- Relative MAE improvement: approximately 2.72%

The improvement is modest and does not establish
strong forecasting superiority.

## 7. Limitations

1. The dataset covers a limited observation period.
2. Only 14 stations are included.
3. Station-wise data availability varies.
4. Some stations have substantial missing observations.
5. Model performance is not uniform across stations.
6. High-concentration events can produce large errors.
7. External meteorological variables are not included.
8. Generalisation to unseen stations has not been established.
9. The model predicts one hour ahead only.

## 8. Future Improvements

- Collect longer historical datasets.
- Add weather and meteorological variables.
- Investigate station-specific modelling.
- Evaluate robust loss functions.
- Test additional time-series models.
- Perform unseen-station validation.
- Monitor model performance over time.

## 9. Final Conclusion

HistGradientBoosting is the provisional selected model
for AirWatch AI v1 based on validation RMSE and R².

Its test performance is promising, but its improvement
over persistence is modest.

Further data collection and validation are necessary
before claiming reliable operational forecasting.