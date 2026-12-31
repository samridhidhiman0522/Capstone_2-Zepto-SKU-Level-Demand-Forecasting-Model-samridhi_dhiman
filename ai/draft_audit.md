
####Final audit document

# D2. Audit of AI-Generated SQL Query

## 1. Original AI Draft Results

The original AI-generated query was executed on the raw tables.

| Category | Draft Uplift |
|---|---:|
| Beverages | 1.12 |
| Diyas & Decor | 1.49 |
| Dry Fruits | 1.64 |
| Snacks | 1.36 |
| Staples | 1.02 |
| Sweets | 1.48 |

## 2. Defects Found and Corrections

### Defect a: Incorrect Diwali Week

**Evidence:** The calendar table shows that week 95 (21 October 2024) is labelled "Diwali run-up", while week 96 (28 October 2024) is labelled "Diwali".

**Fix:** Use week 96 instead of week 95 to calculate the 2024 Diwali uplift.

### Defect b: Incorrect Baseline Period

**Evidence:** For Diwali week 96, the 12 preceding weeks are weeks 84 to 95. The original query uses weeks 83 to 94.

**Fix:** Change the baseline period to weeks 84–95.

### Defect c: Festive Weeks Included in the Baseline

**Evidence:** The calendar identifies weeks 86, 88, 92 and 93 as festive weeks within the original baseline period of weeks 83–94. The corrected baseline period also contains festive weeks 86, 88, 92, 93 and 95.

The original query does not filter out these festive weeks.

**Fix:** Add the condition `is_festive_week = 0` when calculating the baseline.

### Defect d: Use of Raw Instead of Cleaned Data

**Evidence:** The original raw dataset contains 30,374 rows, whereas the cleaned dataset contains 30,324 rows. Part A removed 240 duplicate records and 30 test records and handled invalid sales values.

The original query uses `raw_daily_sales`, so it does not follow the cleaning process completed in Part A.

**Fix:** Use the cleaned `weekly_demand` table for the corrected calculation.

## 3. Corrected Query

The corrected query uses:

- Cleaned weekly demand data.
- The correct Diwali week (week 96).
- The 12 preceding weeks (84–95).
- Only non-festive weeks for calculating the baseline.


## 4. Before-and-After Comparison

| Category | Original Draft Uplift(before) | Corrected Uplift(after) |
|---|---:|---:|
| Beverages | 1.12 | 1.17 |
| Diyas & Decor | 1.49 | 3.22 |
| Dry Fruits | 1.64 | 2.27 |
| Snacks | 1.36 | 1.85 |
| Staples | 1.02 | 1.27 |
| Sweets | 1.48 | 2.46 |

## 5. Explanation

The corrected values differ because the original query used the Diwali run-up week instead of the actual Diwali week, selected the wrong baseline period, included festive weeks in the baseline and used raw rather than cleaned data.

The corrected query follows the calendar labels and the cleaning and baseline rules established in Part A and Part B.
