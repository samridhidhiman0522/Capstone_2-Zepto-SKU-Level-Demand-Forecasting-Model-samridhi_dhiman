 
 --E3 – Cold-Start Extension -  lists every SKU with fewer than 4 non-festive weeks in weeks 133 to 144, with the count.
--The three new SKUs (SKU031, SKU032 and SKU033) don't have enough history to qualify for the normal four-week baseline rule.

--------E3(a) 
SELECT
    sku_id,
    COUNT(DISTINCT week_no) AS n_weeks
FROM weekly_demand
WHERE week_no BETWEEN 133 AND 144 AND is_festive_week = 0
GROUP BY sku_id
HAVING COUNT(DISTINCT week_no) < 4
ORDER BY sku_id;
