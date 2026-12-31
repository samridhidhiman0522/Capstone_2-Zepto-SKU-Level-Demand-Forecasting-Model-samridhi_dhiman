
# Blinkit Delivery Performance Analysis

## Project Overview

This project analyses Blinkit delivery performance across Mumbai and Bengaluru over four weeks. The objective is to measure 10-minute SLA compliance, identify delivery bottlenecks, and provide recommendations for improving operations.

**SLA Target:** 90%

**Overall SLA Compliance:** 84.26%

### Dataset Profile

| Metric | Result |
|---|---|
| Raw records | 20,702 |
| Columns | 11 |
| Date range | 2–29 November 2026 |
| Cities | Mumbai and Bengaluru |
| Status values | Delivered and Cancelled |
| On-time definition | Delivery completed within 10 minutes |

# Part A: Clean Data and the Baseline

## A1. Data Cleaning

The raw dataset was cleaned using Pandas.

The following steps were performed:

1. Removed exact duplicate records.
2. Removed artificial test records.
3. Replaced city names using `dark_stores.csv` through a merge on `store_id`.
4. Added the corresponding cluster information.
5. Converted `order_ts` into datetime format.
6. Saved the cleaned dataset as `orders_clean.csv`.

### Cleaning Results

| Metric | Result |
|---|---:|
| Raw rows | 20,702 |
| Duplicate rows removed | 240 |
| Test records removed | 30 |
| Cleaned rows | 20,432 |
| Delivered orders | 19,772 |
| Cancelled orders | 660 |
| Remaining duplicate rows | 0 |
| Missing delivery times | 660 |
| Unique cities | Mumbai, Bengaluru |

**Validation:** The cleaned dataset contains no duplicate rows, has standardised city names, and includes cluster information.

## A2. KPI card  


#**KPI card**


| Field | Details |
|---|---|
| **Name** | SLA Compliance |
| **Definition** | Percentage of delivered orders completed within 10 minutes. |
| **Question Answered** | What percentage of delivered orders were completed within 10 minutes? |
| **Formula** | (Orders delivered in ≤10 minutes / Total delivered orders) × 100 |
| **Counted On** | Delivered orders only. |
| **Cut By** | City, cluster, date and category. |
| **Target** | 90% (project's stated target) |
| **Starting Point** | 84.26% |
| **Owner** | Delivery Operations Manager |
| **Source** | orders_clean.csv |


#**calculation findings**


**SLA Compliance Results**

- Total delivered orders: 19,772
- Compliance using ≤10 minutes: 84.26%
- Compliance using <10 minutes: 83.38%
- Orders taking exactly 10 minutes: 173

**Published Formula:** ≤10 minutes.

**Reason:** Orders delivered in exactly 10 minutes should also count as successful because they meet the 10-minute delivery limit. Using <10 would unnecessarily exclude these orders.

####*84.26% (16,659) of delivered orders(19,772) were completed within 10 minutes.*

**Interpretation:** Overall compliance is below the 90% target. The baseline indicates that delivery performance needs improvement.

## A3. Baseline in SQL (SQL Analysis and Pandas Verification)

SQLite was used to analyse overall, city-wise and weekly SLA compliance. Pandas calculations were also performed to verify the SQL results.

### Overall Compliance

| Metric | SQL Result | Pandas Result |
|---|---:|---:|
| SLA Compliance | 84.26% | 84.26% |

### City-wise Compliance

| City | Delivered Orders | Within 10 Minutes | Compliance |
|---|---:|---:|---:|
| Bengaluru | 9,825 | 8,343 | 84.92% |
| Mumbai | 9,947 | 8,316 | 83.60% |

SQL and Pandas produced matching city-wise results.

### Weekly Compliance

| Week | Delivered Orders | Within 10 Minutes | Compliance |
|---|---:|---:|---:|
| 1 | 4,936 | 4,270 | 86.51% |
| 2 | 4,960 | 4,242 | 85.52% |
| 3 | 4,935 | 4,132 | 83.73% |
| 4 | 4,941 | 4,015 | 81.26% |

**Interpretation:** Weekly compliance declined from 86.51% in Week 1 to 81.26% in Week 4, indicating a deterioration in delivery performance.

## A4. Stakeholder Analysis

###**1. Interest-versus-influence grid**


| Quadrant | Stakeholder | Action |
|---|---|---|
| High Influence, High Interest | Regional Operations Director | Manage closely; provide regular performance updates. |
| High Influence, High Interest | City Operations Heads | Manage closely; review city performance and corrective actions. |
| Low Influence, High Interest | Dark-store Managers | Keep informed; share store-level performance and improvement areas. |
| High Influence, Low Interest | Finance Team | Keep satisfied; provide relevant cost and performance summaries. |
| Low Influence, High Interest | Data Team | Keep informed; provide data requirements and analytical findings. |




###**2. Ask / Need / Build**


| Ask | Need | Build |
|---|---|---|
| Regional Operations Director wants to understand and improve delivery SLA performance. | Reliable SLA measurements with city, cluster and time-based comparisons. | An SLA dashboard showing overall compliance, city-wise performance, cluster rankings and weekly trends. |



###**3. Stakeholder need sentence**


Regional Operations Director needs to review delivery SLA performance every week so that underperforming areas can be identified and corrective actions can be taken.

# Part B: Segment and Diagnose
This section analyses delivered orders to identify patterns in delivery performance across different time periods, dark-store clusters and product categories. An order is considered late if its delivery time exceeds 10 minutes.

This analysis divides delivered orders into five day-parts: Morning, Midday, Afternoon, Evening and Night. It calculates total orders, late orders and SLA compliance for each period to identify when delivery performance is better or worse.

## B1. By time of day, SQL 

Delivery performance was analysed across five day-parts using delivered orders only.

| Day-Part | Orders | Late Orders | Compliance |
|---|---:|---:|---:|
| Morning | 3,509 | 274 | 92.19% |
| Midday | 3,253 | 240 | 92.62% |
| Afternoon | 3,739 | 268 | 92.83% |
| Evening | 7,387 | 2,197 | 70.26% |
| Night | 1,884 | 134 | 92.89% |

**Interpretation:** Evening has the lowest compliance at 70.26%, while all other day-parts have compliance above 92%. Evening is the major time-related performance concern.

## B2. By dark-store cluster, SQL

Delivery compliance was compared across store clusters within each city.

### Bengaluru

| Cluster | Orders | Late Orders | Compliance |
|---|---:|---:|---:|
| Whitefield | 2,478 | 633 | 74.46% |
| Koramangala | 2,473 | 289 | 88.31% |
| Indiranagar | 2,399 | 276 | 88.50% |
| HSR Layout | 2,475 | 284 | 88.53% |

### Mumbai

| Cluster | Orders | Late Orders | Compliance |
|---|---:|---:|---:|
| Lower Parel | 2,534 | 420 | 83.43% |
| Andheri West | 2,466 | 404 | 83.62% |
| Powai | 2,460 | 402 | 83.66% |
| Bandra | 2,487 | 405 | 83.72% |

**Interpretation:** Whitefield is the weakest cluster in Bengaluru, with 74.46% compliance with 633 late orders.  All clusters are below the 90% target. Mumbai's cluster compliance rates are very close (83.43%–83.72%), so their rankings show only minor differences and should not be treated as meaningful performance gaps.

## B3. By Category , Pandas

Delivery compliance was analysed across six product categories.

| Category | Orders | Within 10 Minutes | Compliance |
|---|---:|---:|---:|
| Dairy & Bakery | 2,912 | 2,503 | 85.95% |
| Fruits & Vegetables | 3,874 | 3,102 | 80.07% |
| Grocery & Staples | 5,429 | 4,645 | 85.56% |
| Ice Cream & Frozen | 2,387 | 1,983 | 83.07% |
| Personal Care & Household | 1,877 | 1,592 | 84.82% |
| Snacks & Beverages | 3,293 | 2,834 | 86.06% |

### City-wise Analysis of the Two Weakest Categories

| Category | City | Orders | Within 10 Minutes | Compliance |
|---|---|---:|---:|---:|
| Fruits & Vegetables | Bengaluru | 1,906 | 1,639 | 85.99% |
| Fruits & Vegetables | Mumbai | 1,968 | 1,463 | 74.34% |
| Ice Cream & Frozen | Bengaluru | 1,176 | 963 | 81.89% |
| Ice Cream & Frozen | Mumbai | 1,211 | 1,020 | 84.23% |

### Evening vs Other Hours

| Category | Time Group | Orders | Within 10 Minutes | Compliance |
|---|---|---:|---:|---:|
| Fruits & Vegetables | Evening | 1,229 | 754 | 61.35% |
| Fruits & Vegetables | Other Hours | 2,645 | 2,348 | 88.77% |
| Ice Cream & Frozen | Evening | 1,186 | 858 | 72.34% |
| Ice Cream & Frozen | Other Hours | 1,201 | 1,125 | 93.67% |

**Interpretation:** Fruits & Vegetables and Ice Cream & Frozen are the two weakest categories. Mumbai has particularly low Fruits & Vegetables compliance at 74.34%. Both categories also perform considerably worse during Evening.

Fruits & Vegetables weakness is mainly concentrated in Mumbai (74.34%), while Ice Cream & Frozen shows relatively weak performance in both cities (81.89% in Bengaluru and 84.23% in Mumbai).

Both categories show significantly lower compliance during Evening (61.35% and 72.34%, respectively), but their performance improves considerably during other hours, indicating that the weakness is strongly associated with evening deliveries.

## B4. Top Three Bottleneck Patterns

Excess late orders were calculated by comparing actual late orders with the expected late orders at the overall late-delivery rate.

**Formula:**

Excess Late Orders = Actual Late Orders - (Total Orders × Overall Late Rate)

The biggest bottleneck from each of the three groups was selected.

| Rank | Bottleneck | Orders | Late Orders | Compliance | Excess Late Orders |
|---|---|---:|---:|---:|---:|
| 1 | Evening | 7,387 | 2,197 | 70.26% | 1,033.95 |
| 2 | Bengaluru – Whitefield | 2,478 | 633 | 74.46% | 242.85 |
| 3 | Mumbai – Fruits & Vegetables | 1,968 | 505 | 74.34% | 195.15 |

**1. Rank 1 – Evening**

Pattern: Evening has the highest **excess late orders (1,033.95)**, with **7,387 orders** and only **70.26% SLA compliance.**

Hypothesis: High order demand or traffic during evening hours may increase the workload on delivery partners and cause delays.

**2. Rank 2 – Whitefield, Bengaluru**

Pattern: Whitefield has **242.85 excess late orders**, with **2,478 orders** and **74.46% SLA compliance**, making it the weakest-performing cluster in Bengaluru.

Hypothesis: High order volume or limited delivery-partner availability in Whitefield may contribute to delivery delays.

**3. Rank 3 – Mumbai, Fruits & Vegetables**

Pattern: Fruits & Vegetables orders in Mumbai have **195.15 excess late orders**, with **1,968 orders** and **74.34% SLA compliance.**

Hypothesis: Product handling requirements or delays in picking and packing fresh products may contribute to slower deliveries.

**Interpretation:** Evening contributes the highest excess late orders, followed by Whitefield and Mumbai Fruits & Vegetables. These three patterns are the main operational priorities for further investigation.

## B5. Evidence Check

Confidence intervals were calculated to examine whether the observed differences in average delivery times were statistically distinguishable from zero.

| Comparison | Gap (minutes) | SE | Lower CI | Upper CI | Includes Zero |
|---|---:|---:|---:|---:|---|
| Evening vs Other day-parts | 2.08 | 0.04 | 2.00 | 2.15 | No |
| Whitefield vs Other clusters | 1.34 | 0.06 | 1.23 | 1.45 | No |
| Mumbai Fruits & Vegetables vs Other categories | 1.33 | 0.06 | 1.20 | 1.45 | No |
| Ice Cream & Frozen vs Grocery (All hours) | 0.23 | 0.07 | 0.10 | 0.36 | No |
| Ice Cream & Frozen vs Grocery (Outside Evening) | -0.11 | 0.07 | -0.25 | 0.02 | Yes |

**Interpretation:** 

Interpretation
1. Evening: The interval does not include zero. Evening orders take significantly longer than orders during other day-parts.
2. Whitefield: The interval does not include zero. Whitefield orders take significantly longer than orders in other clusters.
3. Mumbai Fruits & Vegetables: The interval does not include zero. These orders take significantly longer than orders from other categories in Mumbai.
4. Ice Cream & Frozen – All hours: The interval does not include zero. Ice Cream & Frozen orders take, on average, 0.23 minutes longer than Grocery & Staples orders.
5. Ice Cream & Frozen – Outside Evening: The interval includes zero. There is no clear evidence of a difference between the two categories outside Evening.



Ice Cream & Frozen appears to be a bottleneck when considering all hours, as its average delivery time is significantly higher than Grocery & Staples. However, outside Evening, the confidence interval includes zero, indicating no clear difference between the two categories. This suggests that the weakness of Ice Cream & Frozen is mainly associated with Evening deliveries rather than being a consistent problem throughout the day.

The first four comparisons have confidence intervals that exclude zero, indicating evidence of differences in average delivery times. The final comparison includes zero, so there is insufficient evidence of a difference outside Evening.


# Part D: AI-Assisted Analysis with Verification

## D1. First-Read Prompt

**Task:**

Analyse the `orders_raw.csv` dataset and provide an initial understanding of its structure, quality, and delivery performance.

**Context:**

The dataset contains order_id, customer_id, store_id, city, order_ts, category, items, order_value_inr, distance_km, delivery_minutes, and status. IDs are identifiers, order_ts is datetime, items is integer, numerical measures are numeric, and city, category and status are text. Status values are delivered and cancelled. An order is on time if its delivery_minutes is less than or equal to 10 among delivered orders. The date range is 2–29 November 2026.

**Constraints:**

Use only the listed columns. Compute everything using code. List assumptions instead of guessing. Clearly state when a number cannot be computed from the available data.

**Format:**

Report row count, column count and date range; column profile; data quality issues; three headline numbers with the code used to calculate them; and questions for the data owner.



**Assumptions:** SLA compliance is calculated using delivered orders only. Orders completed in exactly 10 minutes are considered compliant. Missing delivery times are not treated as on-time deliveries.

The dataset does not contain information such as customer satisfaction or rider availability. Therefore, these factors cannot be evaluated.

## D2. Audit a draft

The AI-generated draft is audited using the original dataset and previously completed SQL and Pandas analysis. Each incorrect claim is corrected with supporting evidence and classified by its error type.
Eight misleading or unsupported claims were reviewed and corrected.

# 1.

**Quoted Claim:**

The file holds 20,702 orders from 2 to 29 November 2026.

**Correct Statement:**

The raw dataset contains 20,702 rows, but it includes duplicate order records also . Therefore, the row count should not be treated as the number of unique orders. The dataset's date range is 2–29 November 2026.

**Proof (Pandas):**

```python
orders.shape[0]
orders["order_id"].nunique()
```  
the output is 20,432


**Error Type:** Duplicate records or Incorrect interpretation of row count.


# 2.

**Quoted Claim:**

Mumbai delivered 3,380 orders.

**Correct Statement:**

Mumbai had **9,947 delivered orders** after data cleaning and city standardisation.

**Proof (SQL):**

```sql
pd.read_sql_query("""
SELECT city, COUNT(*) AS delivered_orders
FROM orders
WHERE status = 'delivered'
GROUP BY city
""", connection)
```

**Error Type:** Incorrect numerical value.

# 3.

**Quoted Claim:**

Average customer satisfaction is 4.2 out of 5 across all clusters.

**Correct Statement:**

The dataset does not contain a customer satisfaction or rating column. Therefore, average customer satisfaction cannot be calculated. it's only ai guess.

**Proof (Pandas):**

```python
"customer_satisfaction" in orders.columns
```
output is :  False

**Error Type:** Unsupported information (customer satisfaction figure) or Non-existent column.

# 4.

**Quoted Claim:**

The average delivery takes 7.7 minutes, so the 10-minute promise is met for almost every order.

**Correct Statement:**

Average delivery time alone cannot establish SLA compliance. Compliance must be calculated using the number of delivered orders completed within or equal to 10 minutes. Our actual overall compliance is **84.26%.**

**Proof (Pandas):**

```python
orders.loc[orders["status"] == "delivered", "delivery_minutes"].mean()
```

```python
(orders.loc[
    orders["status"] == "delivered", "delivery_minutes"
] <= 10).mean() * 100
```

**Error Type:** Misleading interpretation of average delivery time / Incorrect conclusion.

# 5.

**Quoted Claim:**

 The fastest delivery took 1.0 minute, a new record.

**Correct Statement:** 

The minimum recorded delivery time can be checked from the dataset. However, the available data does not include historical records, so we cannot claim that it is a new record. it's looking like an exaggerated claim.

**Proof (Pandas):**
```python
orders.loc[orders["status"] == "delivered", "delivery_minutes"].min()
```
output is:  2.6

**Error Type:** Unsupported comparison / Unverifiable or unsupported claim .

# 6.

**Quoted Claim:**

 Compliance fell from 86.5% in week 1 to 81.3% in week 4 , a 12-point drop.

**Correct Statement:** 

Compliance decreased from **86.51% in week 1 to 81.26% in week 4** (from analysis part i.e. A3-compliance by week). The actual decrease was **5.25** percentage points, not 12 points.

**Proof (Calculation):**
```python
86.51 - 81.26 = 5.25
```

**Error Type:** Incorrect calculation / Numerical error of weekly compliance drop

# 7.

**Quoted Claim:** 

Late deliveries are caused by a shortage of riders.

**Correct Statement:**

 The dataset does not contain information about rider availability or rider count. Therefore, a shortage of riders cannot be identified as the cause of late deliveries , there are many other reasons. 

**Proof (Pandas):**
```python
orders.columns.tolist()
```
output:  ['order_id',
 'customer_id',
 'store_id',
 'order_ts',
 'category',
 'items',
 'order_value_inr',
 'distance_km',
 'delivery_minutes',
 'status',
 'city',
 'cluster'] 
 
 therefore there's not any evidence of rider shortage. Also we examine the top 3 bottlenecks in B4 section that says that there may other reasons also of late deliveries.

**Error Type:** Unsupported causal claim / Missing information about rider shortage.

# 8.

**Quoted Claim:** 

Delays are skyrocketing everywhere, so the worst cluster should be closed.

**Correct Statement:** 

The dataset shows differences in delivery performance across clusters, but it does not establish that delays are increasing over time or that any cluster should be closed. The lowest-performing cluster should be investigated before making operational decisions.

**Proof (SQL):**
```sql
SELECT city, cluster,
       COUNT(*) AS total_orders,
       SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END) AS late_orders
FROM orders
WHERE status = 'delivered'
GROUP BY city, cluster
ORDER BY late_orders DESC;
```

output is: 

|index|city|cluster|total\_orders|late\_orders|
|---|---|---|---|---|
|0|Bengaluru|Whitefield|2478|633|
|1|Mumbai|Lower Parel|2534|420|
|2|Mumbai|Bandra|2487|405|
|3|Mumbai|Andheri West|2466|404|
|4|Mumbai|Powai|2460|402|
|5|Bengaluru|Koramangala|2473|289|
|6|Bengaluru|HSR Layout|2475|284|
|7|Bengaluru|Indiranagar|2399|276|

whitefield is the weakest performing cluster 

**Error Type:** Unsupported generalisation or Unjustified recommendation.


**Conclusion:** Claims were checked against the available dataset and actual analysis results. Unsupported assumptions and incorrect interpretations were identified.

## D3. Reusable Data Pipeline

A reusable Python pipeline was created in `pipeline.py` using three functions:

1. `clean()` – removes duplicates and test records, standardises city names, adds cluster information and converts timestamps.
2. `check()` – prints the cleaning reconciliation results.
3. `summarize()` – calculates overall compliance, city-wise compliance and identifies the weakest cluster.

### Pipeline Execution Output

The pipeline was executed successfully.

```text
Raw rows: 20702
Duplicates removed: 240
Test records removed: 30
Clean rows: 20432
Cancelled: 660
Delivered: 19772

Overall compliance: 84.26 %

Compliance by city:
Bengaluru : 84.92 %
Mumbai : 83.6 %

Worst performing cluster:
('Bengaluru', 'Whitefield') : 74.46 %

## Part E: Decision, Explainer, Extension and Quality

# **E1. Decision Memo**

**To:** Operations Director  
**Subject:** Improving Blinkit Delivery SLA Compliance

### Decision Required

Approval is required to investigate the major delivery performance gaps and introduce targeted operational improvements to achieve the 90% SLA target.

### What We Found

Overall SLA compliance is 84.26%, which is 5.74 percentage points below the 90% target. Performance varies across day-parts, clusters and product categories.

### Evidence

| Pattern | Observed Performance | Benchmark |
|---|---:|---:|
| Evening deliveries | 70.26% (7,387 orders) | Other day-parts: 92.60% |
| Bengaluru – Whitefield | 74.46% (2,478 orders) | Other Bengaluru clusters: 88.44% |
| Mumbai – Fruits & Vegetables | 74.34% (1,968 orders) | Bengaluru – same category: 85.99% |

### Recommendation

- **Investigate** evening delivery operations. Owner: Evening Operations Manager. Due: 28 December 2026.
- **Review** staffing and store operations in Whitefield. Owner: Bengaluru City Operations Head. Due: 29 December 2026.
- **Examine** picking, packing and handling processes for Fruits & Vegetables in Mumbai. Owner: Mumbai Category Operations Manager. Due: 30 December 2026.

### Next Steps

Monitor SLA compliance after implementing improvements and compare the results against the 90% target.

### Limitations

The dataset identifies performance gaps but does not establish their causes. Cause unknown. Higher evening order volume may indicate workload concentration, but volume alone does not prove the cause of delays. Distance and rider availability also require further investigation.


# **E2. Explainer**  
*At most 200 words, for a dark-store manager with no statistics background: what "84% compliance" means, why an average delivery time of under 8 minutes does not answer the promise, and what a 95% interval tells them*


- An SLA compliance of 84.26% means that about 84 out of every 100 delivered orders reached customers within the promised 10-minute limit. The remaining orders took more than 10 minutes. Our target is 90%, so delivery performance needs improvement.

- An average delivery time below 8 minutes does not mean the 10-minute promise is being met for every order. An average combines fast and slow deliveries. For example, many very fast deliveries can bring the average down even when some orders take longer than 10 minutes. SLA compliance directly measures how many delivered orders meet the promised time.

- A 95% confidence interval gives a range of reasonable values for the true performance difference or estimate. It helps us understand the uncertainty in the result. A narrower interval means a more precise estimate, while a wider interval means greater uncertainty. It does not guarantee that 95% of individual deliveries fall within that range.


# **E3. Extension (X3, trend)**

*for each week, report the Evening share of delivered orders and compliance inside and outside Evening, and conclude whether the week 1 to week 4 fall comes from a rising Evening share, falling Evening compliance, or both.*

The weekly analysis shows that both an increase in Evening order share and a decrease in Evening compliance contributed to the overall decline in SLA performance.

| Week | Evening Share | Evening Compliance | Outside Evening Compliance |
|---|---:|---:|---:|
| 1 | 35.09% | 75.81% | 92.29% |
| 2 | 36.01% | 72.17% | 93.04% |
| 3 | 37.75% | 69.03% | 92.64% |
| 4 | 40.60% | 64.91% | 92.44% |

**Interpretation:** Both factors contributed to the decline.

Evening share increased from 35.09% to 40.60% (+5.51 percentage points).
Evening compliance fell from 75.81% to 64.91% (-10.90 percentage points).
Outside Evening compliance remained relatively stable, between 92.29% and 93.04%.
This suggests that a growing share of orders was placed during Evening hours, while Evening delivery performance also deteriorated.
 
 **Conclusion:** From week 1 to week 4, Evening's share of delivered orders increased by 5.51 percentage points, while Evening compliance decreased by 10.90 percentage points. Outside Evening compliance remained relatively stable. Therefore, both the rising Evening order share and worsening Evening performance contributed to the decline in overall SLA compliance. The underlying cause of the Evening deterioration is unknown and requires further investigation.

### E4. AI-Use Log

I used ChatGPT at different stages of this project to save time and understand the tasks better. I did not share the original CSV files because our instructor advised us not to upload private datasets to AI tools, as they may contain personal information such as email IDs and phone numbers. Instead, I explained the dataset structure and shared my code and outputs when needed. And take help in code to save time.And i also take help (steps) from AI in creating files and wherever i got stuck.

| Tool | Task | How I used it | What I changed or verified |
|---|---|---|---|
| ChatGPT | Understanding tasks | Asked for simple explanations of A1–E3 tasks and their requirements. | Understood the logic before starting each task. |
| ChatGPT | Coding help | Took help with Python and SQL code to save time. | Reviewed the code and removed unnecessary parts. |
| ChatGPT | Code explanation | Asked questions whenever I did not understand a line or its logic. | Understood the code before using it. |
| ChatGPT | Output checking | Shared outputs to check calculations and results. | Verified results using my Colab work and corrected anything that needed changes. |
| ChatGPT | Documentation | Took help with writing and organising project explanations. | Reviewed the content and used it after checking it. |

**Validation Note**

- **Sources:** My original CSV files and project outputs in Google Colab.
- **AI Usage:** Used ChatGPT for guidance, coding help and explanations.
- **Manual Checks:** Checked calculations, code outputs and project results.
- **Changes Made:** Modified code and content wherever required after reviewing them.
- **Analysis Limits:** The dataset does not provide enough information to identify the exact causes of delivery delays.

### E5. Engineering and Documentation Quality

1. **README:** Project answers are organised in order and labelled from A1 to E5.
2. **Repository Layout:** Files follow the required Submission Guidelines structure.
3. **Execution:** Ran `make_data.py`, `clean_data.py` and `pipeline.py` in the required order. The scripts executed successfully in the current project workspace.
4. **SQL Files:** Each SQL file begins with a comment explaining the question it answers.
5. **Code Quality:** Searched the Python files for common secret-related terms. No matches were found. Reviewed the project code and removed unnecessary parts.
