

# Zepto – SKU-Level Demand Forecasting Model

## Project Overview

This project develops a SKU-level demand forecasting model for one Mumbai dark-store cluster. The objective is to forecast demand for the four weeks leading up to and including Diwali, using historical daily sales data.

The project uses synthetic sales data and Python, Pandas, NumPy and SQLite.

## Project Structure

```text
Zepto/
│
├── README.md
├── generate_data.py
├── run_sql.py
├── clean_data.py
├── forecast.py
├── backtest.py
│
├── data/
│   ├── raw_daily_sales.csv
│   ├── sku_master.csv
│   ├── calendar.csv
│   ├── clean_daily_sales.csv
│   └── weekly_demand.csv
│
├── outputs/
│   ├── forecast_next4w.csv
│   ├── backtest.csv
│   ├── top3_skus.csv
│   ├── forecast_cold_start.csv
│   ├── cold_start_intervals.csv
│   ├── navratri_reality_check.csv
│   └── other analysis outputs
│
├── sql/
│   ├── 01_weekly_demand.sql
│   ├── 02_rank_forecast.sql
│   ├── 03_cold_start.sql
│   
├── Ai/
│   ├── prompt_library.md
│   └── draft_audit.md
│
└── docs/
    └── decision_memo.md
    └── AI_LOG.md
```

## Data and Forecast Period

- Historical data: 2 January 2023 – 5 October 2025.
- Historical weeks: 144.
- Forecast origin: Week 144.
- Forecast period: Weeks 145–148 (6 October – 2 November 2025).
- Total SKUs: 33, including 30 core SKUs and 3 newly launched SKUs.
- Currency: Indian Rupees (INR).

# **Run Order**


### 1. Generate the synthetic data

```bash
python generate_data.py
```

This generates the raw daily sales data, SKU master and calendar files inside `data/`.

### 2. Clean the data

```bash
python clean_data.py
```

This removes duplicate records, standardises SKU IDs, converts selling prices into INR, handles invalid sales quantities and saves the cleaned dataset.

### 3. Generate the weekly demand table

```bash
python run_sql.py sql/01_weekly_demand.sql data/weekly_demand.csv
```

This aggregates daily sales into weekly SKU-level demand.

### 4. Generate the four-week forecast

Run the `make_forecast()` function from `forecast.py` at origin 144 and save the returned DataFrame as:

`outputs/forecast_next4w.csv`

### 5. Rank the top SKUs

```bash
python run_sql.py sql/02_rank_forecast.sql outputs/top3_skus.csv
```

This identifies the top three SKUs in each category by four-week INR value.

### 6. Run the backtest

```bash
python backtest.py
```

This evaluates the forecasting model at historical origins 94, 113 and 134 and saves `outputs/backtest.csv`.

### 7. Run the remaining SQL analyses

```bash
python run_sql.py sql/03_cold_start.sql
python run_sql.py sql/04_draft_ai_query.sql
python run_sql.py sql/05_corrected_diwali_uplift.sql
```

The remaining cold-start forecast, accuracy-band calculations and analysis outputs are generated using the corresponding project analysis code.

# **Part A – Data Cleaning - Data quality log (A3)**

| Cleaning rule | Records affected | Validation |
|---|---:|---|
| Remove exact duplicates | 50 | 30,374 raw rows reduced to 30,324 |
| Standardise SKU IDs | 96 original IDs reduced to 33 | 33 distinct SKU IDs |
| Convert selling price to INR | All records | `price_inr` contains numeric values |
| Blank `units_sold` above 1,000 | 12 | 12 invalid values blanked |
| Preserve existing blank values | 242 existing blanks | 254 blanks in total |

**Why is `units_sold` needed?**
 units_sold is required to calculate weekly demand and build the forecasting model.

A blank means that the sales quantity is missing or invalid. It does not mean zero sales. Filling these blanks with zero would invent information and could reduce the calculated demand incorrectly. Therefore, the missing values are kept blank.

## Part B – Forecast Results

The final forecast contains 120 rows (30 qualifying SKUs × 4 forecast weeks).

- Total forecast demand: 87,707.21 units.
- Total forecast value: INR 34,970,757.71.
- Peak demand: Week 147 (Diwali), with 29,851.68 units.
- Cold-start SKUs excluded from the main forecast: SKU031, SKU032 and SKU033.
- Separate cold-start forecast value: INR 4,043,766.49.


# Part C – Backtesting and Accuracy Results

## C2. Accuracy Tables

### 1. Overall MAPE

| Forecast Method | MAPE (%) |
|---|---:|
| Model with festive uplift | 8.81 |
| No-uplift forecast | 16.22 |

**Interpretation:** The model achieves a lower overall MAPE of 8.81% compared with 16.22% for the no-uplift forecast, showing that including festive uplift improves overall forecasting accuracy.

### 2. Festive vs Non-festive MAPE

| Week Type | Model MAPE (%) | No-uplift MAPE (%) |
|---|---:|---:|
| Non-festive | 7.69 | 7.69 |
| Festive | 10.39 | 28.17 |

**Interpretation:** Both methods perform equally during non-festive weeks, but the model performs considerably better during festive weeks because it accounts for the increase in demand.

### 3. Category-wise MAPE

| Category | Model MAPE (%) | No-uplift MAPE (%) |
|---|---:|---:|
| Beverages | 7.93 | 11.05 |
| Diyas & Decor | 10.07 | 20.11 |
| Dry Fruits | 10.10 | 18.59 |
| Snacks | 8.70 | 16.27 |
| Staples | 8.17 | 9.21 |
| Sweets | 7.92 | 22.10 |

**Interpretation:** The model achieves lower MAPE in all six categories, with the largest improvement in Sweets and Diyas & Decor, indicating that festive uplift is particularly useful for these categories.



## C3. Accuracy Band
#### Interpretation
- Mean error: 0.0192 means the average relative error is approximately 1.92%.
- Standard deviation: 0.1115 indicates the spread of relative errors.
- Within 1s: 66.94% is very close to the empirical rule's 68%.
- Within 2s: 96.94% is also close to the expected 95%.
- Actuals inside band: 96.67% of actual backtest demand values fall within our calculated accuracy band.

Overall, error distribution is reasonably close to the empirical rule, and the accuracy band covers approximately 96.67% of historical actual demand.

**Verdict:** The relative error distribution is reasonably close to the empirical rule. The calculated 1.96s band covers 96.67% of historical actual demand.

## **E2. Model Card**

### Forecast
The model forecasts weekly demand for 30 core SKUs in one Mumbai dark-store cluster for weeks 145–148 (6 October–2 November 2025), including Diwali demand.

### Data
The project uses synthetic daily sales data from 2 January 2023 to 5 October 2025, along with the SKU master and calendar files. The cleaned dataset contains 30,324 records and 33 SKUs.

### Method
1. Daily sales are cleaned and aggregated into weekly demand for each SKU.
2. Baseline demand is the average of the previous 12 non-festive weeks, with at least 4 weeks required.
3. Historical festive-to-baseline ratios are calculated and averaged by category and festival.
4. Future demand is forecast using baseline demand multiplied by the relevant festive multiplier.
5. Forecast accuracy is evaluated using backtests at origins 94, 113 and 134.

### Accuracy
- Overall MAPE: **8.81%**, compared with **16.22%** for the no-uplift forecast.
- Festive-week MAPE: **10.39%**, compared with **28.17%** without festive uplift.
- Non-festive MAPE: **7.69%** for both models.
- Error distribution: mean error ratio = **0.0192**, standard deviation = **0.1115**.
- **66.94%** of errors fall within 1 standard deviation and **96.94%** within 2 standard deviations.
- The 1.96-standard-deviation band contains **96.67%** of historical actual demand.

### Drift risks and re-fit triggers
1. **Forecast accuracy:** Re-fit if the latest 4-week average APE exceeds 1.5 times the backtest MAPE (13.22%).
2. **Category accuracy:** Re-fit if any category's latest 4-week MAPE exceeds 1.5 times its category-level backtest MAPE.
3. **Festive multiplier drift:** Re-fit if an observed category festive-to-baseline ratio differs from its stored multiplier by more than 20%.

### Limitations
1. The dataset is synthetic and may not represent actual customer demand.
2. Each festival has only two or three historical occurrences, limiting multiplier reliability.
3. The model does not account for stockouts, promotions, weather, competitor activity or supply disruptions.


# **Part A – Cleaning Script Output**

The cleaning process produced the following reconciliation:

```text
Raw rows: 30374
Duplicates removed: 50
Test records removed: 0
Clean rows: 30324
Distinct SKU IDs after cleaning: 33
Values blanked by rule 4: 12
Total blank units_sold values: 254
```

# **Part B – Forecast Script Output**

```text
Forecast origin: 144

Forecast weeks: 145, 146, 147, 148

Forecast rows: 120

Total forecast demand: 87707.21 units
Total forecast value: INR 34970757.71

Peak forecast week: 147
Peak forecast demand: 29851.68 units

Cold-start SKUs:
SKU031, SKU032, SKU033
```

## Tools and Technologies

- Python
- Pandas
- NumPy
- SQLite
- Google Colab
- GitHub

## Repository Submission

This repository contains the project scripts, SQL queries, datasets, generated outputs, AI documentation and decision memo.
