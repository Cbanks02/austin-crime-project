# Predicting Daily Theft in Austin, TX

Project question:

Does adding outside information (weather, rent, unemployment, inflation) help predict how many thefts get reported in Austin each day, compared to using past theft counts alone?

Short answer: only a little, and not consistently. Weather helped slightly. Rent, unemployment, and CPI did not.

## What I did

1. Downloaded Austin Police Department incident reports from the City of Austin open data portal (2015 onward) and kept only theft-related offense types (the full list is in [cleaning.py](cleaning.py)).

2. Counted incidents per day, using the offense date.

3. Built lag features from that daily count: the previous day, 7 days back, 30 days back, 365 days back, and a 3-day rolling average. Because of the 365-day lag, the usable data starts on 2016-01-01.

4. Joined outside data by date:
   - **Daily:** weather (temperature, sunshine, rain, snowfall, cloud cover, max wind speed)
   - **Monthly:** rent (Zillow ZORI), unemployment rate (BLS), and CPI for the South region (FRED)
5. Trained on **2016–2024** (3,288 days) and tested on **2025** (365 days).

6. Fit three models (Linear Regression, Random Forest, LightGBM) on the historical features alone, with each outside factor added individually, and with everything combined. 

7. Compared the results with three simple baselines and scored everything using MAE (mean absolute error, in thefts per day) and R².

## Results

These numbers come from the saved output in [main.ipynb](main.ipynb). Lower MAE and higher R² are better.

| Feature set | Linear Regression (MAE / R²) | Random Forest (MAE / R²) | LightGBM (MAE / R²) |
|---|---|---|---|
| Historical only | 6.47 / 0.063 | 6.40 / 0.201 | 6.46 / 0.221 |
| + Weather | 6.45 / 0.060 | 6.29 / 0.237| 6.51 / 0.188 |
| + Rent | 6.44 / 0.069 | 6.84 / 0.081 | 6.58 / 0.151 |
| + Unemployment | 6.47 / 0.063 | 6.35 / 0.217 | 6.44 / 0.223 |
| + CPI | 7.05 / -0.063 | 7.02 / 0.022 | 7.22 / -0.009 |
| All features | 6.35 / 0.077 | 6.72 / 0.113 | 6.93 / 0.066 |

Naive baselines on the same 2025 test set:

| Baseline | MAE | R² |
|---|---|---|
| Same day last week | 8.53 | -0.69 |
| 2024 average | 7.34 | -0.19 |
| 2024 average for that weekday | 7.04 | -0.13 |

### How I read these

- **Best result:** Random Forest with weather features (MAE 6.29, R² 0.237), about 0.11 better in MAE than the best history-only model (6.40). That is a small gain from a single test year and a single run, so it isn't conclusive.

- **Baselines:** Most models beat them. The exceptions are the CPI models for Linear Regression (7.05) and LightGBM (7.22), which did not beat the best baseline (7.04).

- **Rent and CPI** did not help and often made things worse. Unemployment was roughly neutral.

- **Using every feature** did not beat the more focused sets. All-features Linear Regression had the second-lowest MAE (6.35), but the tree models got worse.

- **Overall accuracy is modest.** The average test day had about 41 thefts, so an MAE of ~6.3 is an error of roughly 15%. The best R² of about 0.24 means most day to day variation is unexplained.

## Data sources

Crime Data: https://data.austintexas.gov/d/fdj4-gpfu

Weather Data: https://open-meteo.com/

Employment Data: https://data.bls.gov

Consumer Price Index for All Urban Consumers: All Items in South CPI Data: https://fred.stlouisfed.org/series/CUUR0300SA0

Rent: https://www.zillow.com/research/data/