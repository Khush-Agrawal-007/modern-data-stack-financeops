WITH fact_aggregates AS (
    SELECT
        COUNT(*) AS total_fact_rows,
        SUM(CASE WHEN is_valid_quantity = FALSE THEN 1 ELSE 0 END) AS total_invalid_quantity_rows,
        SUM(CASE WHEN is_valid_unit_price = FALSE THEN 1 ELSE 0 END) AS total_invalid_price_rows,
        SUM(CASE WHEN has_customer_id = FALSE THEN 1 ELSE 0 END) AS total_missing_customer_rows,
        SUM(CASE WHEN is_cancelled = TRUE THEN 1 ELSE 0 END) AS total_cancelled_rows,
        SUM(CASE WHEN date_key IS NULL THEN 1 ELSE 0 END) AS total_null_date_key_rows,
        SUM(CASE WHEN customer_key IS NULL THEN 1 ELSE 0 END) AS total_null_customer_key_rows,
        SUM(CASE WHEN product_key IS NULL THEN 1 ELSE 0 END) AS total_null_product_key_rows,
        SUM(CASE WHEN is_cancelled = FALSE AND is_valid_quantity = TRUE AND is_valid_unit_price = TRUE THEN 1 ELSE 0 END) AS valid_sales_rows,
        SUM(CASE WHEN is_cancelled = TRUE THEN ABS(gross_amount) ELSE 0 END) AS cancelled_revenue_amount
    FROM {{ ref('fact_sales') }}
),

duplicate_sales_keys AS (
    SELECT COUNT(*) AS duplicate_sales_key_count
    FROM (
        SELECT sales_key
        FROM {{ ref('fact_sales') }}
        GROUP BY sales_key
        HAVING COUNT(*) > 1
    ) dupes
),

unpivoted AS (
    SELECT 'total_fact_rows' AS quality_metric, CAST(total_fact_rows AS NUMERIC) AS metric_value FROM fact_aggregates
    UNION ALL
    SELECT 'total_invalid_quantity_rows', CAST(total_invalid_quantity_rows AS NUMERIC) FROM fact_aggregates
    UNION ALL
    SELECT 'total_invalid_price_rows', CAST(total_invalid_price_rows AS NUMERIC) FROM fact_aggregates
    UNION ALL
    SELECT 'total_missing_customer_rows', CAST(total_missing_customer_rows AS NUMERIC) FROM fact_aggregates
    UNION ALL
    SELECT 'total_cancelled_rows', CAST(total_cancelled_rows AS NUMERIC) FROM fact_aggregates
    UNION ALL
    SELECT 'total_null_date_key_rows', CAST(total_null_date_key_rows AS NUMERIC) FROM fact_aggregates
    UNION ALL
    SELECT 'total_null_customer_key_rows', CAST(total_null_customer_key_rows AS NUMERIC) FROM fact_aggregates
    UNION ALL
    SELECT 'total_null_product_key_rows', CAST(total_null_product_key_rows AS NUMERIC) FROM fact_aggregates
    UNION ALL
    SELECT 'duplicate_sales_key_count', CAST(duplicate_sales_key_count AS NUMERIC) FROM duplicate_sales_keys
    UNION ALL
    SELECT 'valid_sales_rows', CAST(valid_sales_rows AS NUMERIC) FROM fact_aggregates
    UNION ALL
    SELECT 'cancelled_revenue_amount', CAST(cancelled_revenue_amount AS NUMERIC) FROM fact_aggregates
)

SELECT
    quality_metric,
    metric_value,
    CASE
        WHEN quality_metric = 'duplicate_sales_key_count' AND metric_value > 0 THEN 'HIGH'
        WHEN quality_metric IN ('total_null_date_key_rows', 'total_null_customer_key_rows', 'total_null_product_key_rows') AND metric_value > 0 THEN 'HIGH'
        WHEN quality_metric IN ('total_invalid_quantity_rows', 'total_invalid_price_rows') AND metric_value > 0 THEN 'MEDIUM'
        WHEN quality_metric = 'total_missing_customer_rows' AND metric_value > 0 THEN 'LOW'
        ELSE 'INFO'
    END AS severity,
    CASE
        WHEN quality_metric = 'duplicate_sales_key_count' AND metric_value > 0 THEN 'Data duplication compromises dashboard accuracy.'
        WHEN quality_metric IN ('total_null_date_key_rows', 'total_null_customer_key_rows', 'total_null_product_key_rows') AND metric_value > 0 THEN 'Referential integrity failure, records will drop from joins.'
        WHEN quality_metric IN ('total_invalid_quantity_rows', 'total_invalid_price_rows') AND metric_value > 0 THEN 'Potential revenue inflation/deflation due to bad inputs.'
        WHEN quality_metric = 'total_missing_customer_rows' AND metric_value > 0 THEN 'Customer segmentation covers less than 100% of revenue.'
        ELSE 'General monitoring'
    END AS business_impact,
    CURRENT_TIMESTAMP AS measured_at
FROM unpivoted
