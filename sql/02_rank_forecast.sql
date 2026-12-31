
-- B3. Rank in SQL

WITH sku_values AS (
    SELECT s.category, f.sku_id, SUM(f.value_inr) AS total_value_inr
    FROM forecast_next4w f
    JOIN sku_master s
        ON f.sku_id = s.sku_id
    GROUP BY s.category, f.sku_id),

ranked_skus AS (
    SELECT category, sku_id, total_value_inr,

        RANK() OVER (PARTITION BY category ORDER BY total_value_inr DESC) AS sku_rank,

        SUM(total_value_inr) OVER (PARTITION BY category) AS category_value_inr
    FROM sku_values)

SELECT category, sku_id, ROUND(total_value_inr, 2) AS total_value_inr, sku_rank,
    ROUND(100.0 * total_value_inr / category_value_inr, 2) AS category_share_percent

FROM ranked_skus
WHERE sku_rank <= 3
ORDER BY category, sku_rank;
-- First CTE: Calculates each SKU's total INR value across four weeks.
-- Second CTE: Ranks SKUs within each category and calculates the category's total value.
-- Final SELECT: Returns the top three SKUs per category and their percentage contribution.
