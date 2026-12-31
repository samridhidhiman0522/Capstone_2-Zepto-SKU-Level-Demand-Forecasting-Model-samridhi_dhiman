
# Part C: Backtest and Accuracy Bounds

## C1. Backtest
import os
import pandas as pd
from forecast import make_forecast


def ape(actual, forecast):
    """Absolute percentage error, in percent."""
    return abs(actual - forecast) / actual * 100


def run_backtest():
    """Backtest forecasts at three historical origins."""

    weekly = pd.read_csv("data/weekly_demand.csv")
    results = []

    for origin in [94, 113, 134]:
        forecast = make_forecast(origin)
        actual = weekly[ weekly["week_no"].isin(range(origin + 1, origin + 5))][["sku_id", "week_no", "weekly_units"]]

        test = forecast.merge(actual,on=["sku_id", "week_no"],how="inner")

        test = test.rename(columns={"weekly_units": "actual_units"})
        test["no_uplift_forecast"] = test["baseline_units"]
        test["ape_model"] = test.apply(lambda row: ape(row["actual_units"], row["forecast_units"]),axis=1)
        test["ape_no_uplift"] = test.apply(lambda row: ape(row["actual_units"], row["no_uplift_forecast"]), axis=1)
        test["origin"] = origin

        results.append(test)

    backtest = pd.concat(results, ignore_index=True)

    os.makedirs("outputs", exist_ok=True)
    backtest.to_csv("outputs/backtest.csv", index=False)

    print("Backtest completed!")
    print("Total rows:", len(backtest))

    return backtest


if __name__ == "__main__":
    backtest = run_backtest()

# C2. Accuracy tables = Report the mean ape (MAPE) overall, for festive versus non-festive weeks, and by category, for the model and for the no-uplift forecast, each with one sentence on what it shows

import pandas as pd

backtest = pd.read_csv("outputs/backtest.csv")
weekly = pd.read_csv("data/weekly_demand.csv") 
sku_master = pd.read_csv("data/sku_master.csv")

# Add festive information and category
backtest = backtest.merge(weekly[["sku_id", "week_no", "is_festive_week"]],on=["sku_id", "week_no"])

backtest = backtest.merge(sku_master[["sku_id", "category"]],on="sku_id")

# Overall MAPE
print("Overall MAPE")
print(backtest[["ape_model", "ape_no_uplift"]].mean().round(2))

# Festive vs non-festive MAPE
print("\nFestive vs Non-festive MAPE")
print(backtest.groupby("is_festive_week")[["ape_model", "ape_no_uplift"]].mean().round(2))

# Category-wise MAPE
print("\nCategory-wise MAPE")
print(backtest.groupby("category")[["ape_model", "ape_no_uplift"]].mean().round(2))


# 1. Overall MAPE
## Interpretation: The model achieves a lower overall MAPE of 8.81% compared with 16.22% for the no-uplift forecast, showing that including festive uplift improves overall forecasting accuracy

# 2. Festive vs Non-festive MAPE
## Interpretation: Both methods perform equally during non-festive weeks, but the model performs considerably better during festive weeks because it accounts for the increase in demand

# 3. Category-wise MAPE
## Interpretation: The model achieves lower MAPE in all six categories, with the largest improvement in Sweets and Diyas & Decor, indicating that festive uplift is particularly useful for these categories.


# C3. Accuracy band
import pandas as pd
backtest = pd.read_csv("outputs/backtest.csv")

# Calculate relative error
backtest["error"] = (backtest["actual_units"] - backtest["forecast_units"]) / backtest["forecast_units"]

# Calculate mean and standard deviation
mu = backtest["error"].mean()
s = backtest["error"].std()

print("Mean (mu):", round(mu, 4))
print("Standard deviation (s):", round(s, 4))

# Percentage within 1 standard deviation
within_1s = ((backtest["error"] >= mu - s) &(backtest["error"] <= mu + s)).mean() * 100

# Percentage within 2 standard deviations
within_2s = ((backtest["error"] >= mu - 2*s) & (backtest["error"] <= mu + 2*s)).mean() * 100

print("Within mu ± 1s:", round(within_1s, 2), "%")
print("Within mu ± 2s:", round(within_2s, 2), "%")

# Calculate accuracy band
lower = backtest["forecast_units"] * (1 + mu - 1.96*s)
upper = backtest["forecast_units"] * (1 + mu + 1.96*s)

inside_band = ((backtest["actual_units"] >= lower) &(backtest["actual_units"] <= upper)).mean() * 100

print("Actuals inside band:", round(inside_band, 2), "%")


# adding lower and upper bounds 

import pandas as pd
forecast = pd.read_csv("outputs/forecast_next4w.csv")

forecast["lower_units"] = (forecast["forecast_units"] * (1 + mu - 1.96*s))

forecast["upper_units"] = (forecast["forecast_units"] * (1 + mu + 1.96*s))

forecast.to_csv("outputs/forecast_next4w.csv", index=False)

print("Accuracy bounds added successfully!")
print(forecast[["sku_id","week_no","forecast_units","lower_units","upper_units"]].head())
