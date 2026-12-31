
## B1. Forecast functions 
import pandas as pd
import numpy as np


## R2 Baseline. The baseline of a SKU for week W is the mean weekly_units of its non-festive weeks among weeks W-12 to W-1. A SKU qualifies only if it has at least 4 such weeks; otherwise it is a cold-start SKU, left out of Parts B and C and handled in E3.


def baseline(sku_id, week_no):
    """
    Calculate the baseline demand using the previous 12 non-festive weeks.
    Return NaN if fewer than 4 non-festive weeks are available.
    """

    df = pd.read_csv("data/weekly_demand.csv") 
    previous_weeks = df[
        (df["sku_id"] == sku_id) &
        (df["week_no"] >= week_no - 12) &
        (df["week_no"] < week_no) &
        (df["is_festive_week"] == 0)]

    if len(previous_weeks) < 4:
        return np.nan

    return previous_weeks["weekly_units"].mean()

## R4 Multiplier. For an origin O, the multiplier of a (category, festival_label) pair is the mean R3 ratio over all qualifying SKUs of that category and all festive weeks with that label and week_no ≤ O. Nothing after O may be used.

def festive_multipliers(origin):
    """
    Calculate average festive uplift for each category and festival.
    Uses only festive weeks up to the given origin.
    """

    weekly = pd.read_csv("data/weekly_demand.csv")
    sku_master = pd.read_csv("data/sku_master.csv")

    weekly = weekly.merge(
        sku_master[["sku_id", "category"]],
        on="sku_id",
        how="left")

    festive_data = weekly[
        (weekly["is_festive_week"] == 1) &
        (weekly["week_no"] <= origin)].copy()

    festive_data["baseline_units"] = festive_data.apply(
        lambda row: baseline(row["sku_id"], row["week_no"]),
        axis=1)

    festive_data = festive_data.dropna(subset=["baseline_units"])

    festive_data["festive_ratio"] = (
        festive_data["weekly_units"] /festive_data["baseline_units"])

    multipliers = (
        festive_data
        .groupby(["category", "festival_label"])["festive_ratio"]
        .mean()
        .reset_index(name="multiplier"))

    return multipliers


## R5 Forecast. For week O+h (h = 1 to 4): baseline for week O+1 × multiplier of that week's festival_label, or × 1 if the week has no label. INR value = forecast_units × price_inr.

def make_forecast(origin):
    """
    Generate a four-week demand and INR forecast.
    Uses historical data only up to the given origin.
    """

    weekly = pd.read_csv("data/weekly_demand.csv")
    sku_master = pd.read_csv("data/sku_master.csv")
    calendar = pd.read_csv("data/calendar.csv")

    # Get the four future weeks
    future_weeks = calendar[
        (calendar["week_no"] > origin) &
        (calendar["week_no"] <= origin + 4)][["week_no", "week_start", "festival_label"]].drop_duplicates()

    # Get each SKU's latest available price
    prices = (weekly[weekly["week_no"] <= origin].sort_values("week_no").drop_duplicates("sku_id", keep="last")[["sku_id", "price_inr"]])

    # Calculate baseline and keep qualifying SKUs
    sku_data = sku_master[["sku_id", "category"]].merge(
        prices, on="sku_id", how="inner")

    sku_data["baseline_units"] = sku_data["sku_id"].apply(lambda sku: baseline(sku, origin + 1))

    sku_data = sku_data.dropna(subset=["baseline_units"])

    # Create SKU and future-week combinations
    forecast = sku_data.merge(future_weeks, how="cross")

    # Get festive multipliers
    multipliers = festive_multipliers(origin)

    forecast = forecast.merge(multipliers, on=["category", "festival_label"], how="left")

    # Use multiplier 1 for non-festive weeks
    forecast["multiplier"] = forecast["multiplier"].fillna(1)

    # Calculate forecast units and INR value
    forecast["forecast_units"] = (
        forecast["baseline_units"] * forecast["multiplier"])

    forecast["value_inr"] = (
        forecast["forecast_units"] * forecast["price_inr"])

    return forecast[
        ["sku_id","week_no","week_start","festival_label","baseline_units","multiplier","forecast_units","price_inr","value_inr"]]

## B2. The forecast

import os
import pandas as pd
from forecast import make_forecast, baseline

## Run the forecast at origin 144
# Generate forecast
df = make_forecast(144)

# Save forecast
os.makedirs("outputs", exist_ok=True)
df.to_csv("outputs/forecast_next4w.csv", index=False)

print("Forecast saved successfully!")
print("Total forecast rows:", len(df))

## Print weekly cluster demand and INR value
weekly_summary = df.groupby("week_no").agg(cluster_units=("forecast_units", "sum"),cluster_value_inr=("value_inr", "sum"))

print(weekly_summary)

#This gives the total predicted demand and total predicted sales value across all qualifying SKUs for each week

# Identify cold-start SKUs  (These are products that don't have at least four non-festive historical weeks)
sku_master = pd.read_csv("data/sku_master.csv")

cold_start = []

for sku in sku_master["sku_id"]:
    if pd.isna(baseline(sku, 145)):
        cold_start.append(sku)

print("Cold-start SKUs:", cold_start)
