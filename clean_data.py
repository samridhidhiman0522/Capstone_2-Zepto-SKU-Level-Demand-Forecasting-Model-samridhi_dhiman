
# A1 – Data Cleaning
# In this step, we will:  Load the raw sales data, Remove exact duplicate rows, Standardise SKU IDs, Clean selling prices, Handle invalid units_sold values, Save the cleaned dataset,


import numpy as np
import pandas as pd

# Load the raw sales data
df = pd.read_csv("data/raw_daily_sales.csv")

# Count before removing duplicates
print("Before:", len(df), "rows  ", df["sku_id"].nunique(), "SKUs")

# Remove exact duplicate rows
df = df.drop_duplicates()

# Count after removing duplicates
print("After:", len(df), "rows  ", df["sku_id"].nunique(), "SKUs")
df.head(15)

# Strip spaces and convert SKU IDs to uppercase
df["sku_id"] = df["sku_id"].str.strip().str.upper()

print( len(df), "rows  ", df["sku_id"].nunique(), "SKUs")

# Remove currency symbols and text, keeping only digits
df["price_inr"] = df["selling_price"].str.replace(r"[^0-9]", "", regex=True).astype(int)

print( len(df), "rows  ", df["sku_id"].nunique(), "SKUs")

df.head()


#units_sold above 1,000 is an entry error: set it blank
# Set units_sold above 1000 to blank (NaN)
df.loc[df["units_sold"] > 1000, "units_sold"] = np.nan

print(df.isnull().sum())


# Select required columns
df = df[["sale_date", "sku_id", "units_sold", "price_inr"]]

# Save cleaned dataset
df.to_csv("data/clean_daily_sales.csv", index=False)
