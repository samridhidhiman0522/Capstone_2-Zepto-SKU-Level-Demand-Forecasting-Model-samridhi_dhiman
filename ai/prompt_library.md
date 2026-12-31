# d1. Prompt

### Task

Help me write the Python logic to calculate festive multipliers for the Zepto demand forecasting project i am working on.

### Context

I have already cleaned the daily sales data and converted it into weekly demand using SQL. Now I need to calculate festive multipliers for each category and festival label. These multipliers will be used in Part B to adjust the normal demand forecast during festive weeks.

### Tables and Columns

Use only the following tables and columns:

**1. weekly_demand**

| Column | Type |
|---|---|
| sku_id | TEXT |
| week_no | INTEGER |
| week_start | TEXT |
| is_festive_week | INTEGER |
| festival_label | TEXT |
| weekly_units | REAL |
| price_inr | REAL |

**2. sku_master**

| Column | Type |
|---|---|
| sku_id | TEXT |
| category | TEXT |

### Constraints

1. First calculate the baseline demand for each SKU using the 12 weeks immediately before the required week.
2. Use only non-festive weeks for the baseline calculation (`is_festive_week = 0`).
3. A SKU must have at least 4 valid non-festive weeks in that period to calculate its baseline. Otherwise, return NaN.
4. For each historical festive week, calculate the festive ratio by dividing its weekly demand by its corresponding baseline demand.
5. Group these ratios by category and festival label and calculate their average to get the festive multiplier.
6. Use the baseline logic already defined for Part B. Do not create a different baseline method.
7. Use only the columns listed above. Do not introduce additional columns or tables.
8. List any assumptions instead of guessing.

### Format

Give me simple, readable Python code for the multiplier calculation. Explain briefly how the baseline, festive ratio and final multiplier are calculated. Keep the code limited to the required task.


* * * * did further iterations * *

#D3. Library entry (Reusable Prompt Library Entry)

### Name
Category-wise Festive Uplift SQL Query

### Use When
Use this prompt when calculating festive-week demand uplift for each product category by comparing festive demand with the average non-festive weekly demand of the previous 12 weeks.

### Inputs
- `{weekly_demand_table}`
- `{sku_master_table}`
- `{festival_week_number}`
- `{festival_label}`
- `{baseline_period}`
- `{output_columns}`

### Prompt

I need an SQL query to calculate the festive uplift for each product category.

Use the cleaned weekly demand table and join it with the SKU master table to get category information.

Calculate the total weekly units for each category. For the baseline, use the 12 weeks immediately before the given festival week and include only non-festive weeks (`is_festive_week = 0`).

Calculate the average weekly demand for each category during this baseline period. Then divide the total units sold during the specified festival week by the average baseline demand to get the festive uplift.

Use only the columns listed in the input tables. Do not assume week numbers or festival labels without checking the calendar data. If any required information is missing, list the assumptions instead of guessing.

### Check Before Sending

- Confirm that the correct festival week is being used, not a run-up or post-festival week.
- Check that the baseline contains exactly the 12 weeks immediately before the festival week.
- Make sure festive weeks are excluded from the baseline using `is_festive_week = 0`.
- Confirm that cleaned weekly demand data is used instead of raw daily sales data.
- Check that the category join uses the correct `sku_id`.
- Confirm that the uplift formula is festival-week units divided by average baseline units.
- Check that the output contains all requested columns and is ordered by category.

### Last Updated
31 December 2026
