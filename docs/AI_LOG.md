
# E4. AI Log

## AI-assisted tasks

AI assistance was limited to project instructions, column names, code snippets, explanations and selected outputs. Data cleaning, calculations and model execution were performed in Google Colab. The generated outputs were checked before being used in the project.

## AI Usage Record

| Task | AI Tool | What I Asked | What I Checked and Changed |
|---|---|---|---|
| Part A – Data Cleaning | ChatGPT | Help with the cleaning logic and Python code. | Ran the code in Colab and checked cleaned row count, SKU count and missing values against the required results. |
| Part A – Weekly Demand | ChatGPT | Help write the SQL query to aggregate daily sales into weekly demand. | Executed the query and checked the 4,332 output rows and weekly aggregation. |
| Part B – Forecasting | ChatGPT | Explain and develop baseline, festive multiplier and forecasting functions. | Checked the forecast output, 120 rows, forecast weeks and exclusion of cold-start SKUs. |
| Part B – Ranking | ChatGPT | Help create the SQL query to rank the top three SKUs in each category. | Ran the query and checked the resulting rankings and values. |
| Part C – Backtesting | ChatGPT | Help implement backtesting and calculate forecast accuracy and error bounds. | Checked the three backtest origins, MAPE results and calculated prediction intervals. |
| Part D – AI Audit | ChatGPT | Help identify errors in the supplied SQL draft and prepare a corrected query. | Compared the original and corrected results, checked calendar weeks, festive filters and cleaned data usage. |
| Part E – Cold-Start Forecast | ChatGPT | Help create forecasts and confidence intervals for newly launched SKUs. | Checked the three SKU histories, 12 forecast rows, Navratri reality check and sample standard deviations. |
| Documentation | ChatGPT | Help organise the decision memo, model card and AI log. | Checked reported figures against the project outputs and kept documentation within the word limits. |

## Analysis Limits

The dataset is synthetic, so the results cannot establish actual customer demand. The available data cannot explain the real causes of demand changes or account for actual stockouts, promotions, weather, competitor activity and supply disruptions. Each festival has only two or three historical occurrences, which limits the reliability of festive multipliers. The model should therefore be treated as a forecasting exercise rather than a guarantee of future demand.
