WITH base_sales AS (
    SELECT
        f.*,
        d.year_number,
        d.month_number,
        d.month_name,
        d.financial_year
    FROM {{ ref('fact_sales') }} f
    JOIN {{ ref('dim_date') }} d ON f.date_key = d.date_key
),

monthly_aggregates AS (
    SELECT
        year_number,
        month_number,
        MAX(month_name) AS month_name,
        financial_year,
        COUNT(raw_row_id) AS total_invoice_lines,
        COUNT(DISTINCT invoice_no) AS total_orders,
        SUM(gross_amount) AS gross_revenue,
        SUM(CASE WHEN is_cancelled = FALSE AND is_valid_quantity = TRUE AND is_valid_unit_price = TRUE THEN gross_amount ELSE 0 END) AS valid_sales_revenue,
        SUM(CASE WHEN is_cancelled = TRUE THEN ABS(gross_amount) ELSE 0 END) AS cancelled_revenue,
        SUM(gross_amount) AS net_revenue,
        COUNT(DISTINCT CASE WHEN is_cancelled = FALSE AND is_valid_quantity = TRUE AND is_valid_unit_price = TRUE THEN invoice_no END) AS valid_orders,
        COUNT(DISTINCT CASE WHEN is_cancelled = TRUE THEN invoice_no END) AS cancelled_orders,
        COUNT(DISTINCT customer_key) AS total_customers,
        COUNT(DISTINCT product_key) AS total_products_sold,
        SUM(CASE WHEN is_cancelled = FALSE AND is_valid_quantity = TRUE AND is_valid_unit_price = TRUE THEN quantity ELSE 0 END) AS total_quantity_sold,
        SUM(CASE WHEN is_valid_quantity = FALSE THEN 1 ELSE 0 END) AS invalid_quantity_rows,
        SUM(CASE WHEN is_valid_unit_price = FALSE THEN 1 ELSE 0 END) AS invalid_price_rows,
        SUM(CASE WHEN has_customer_id = FALSE THEN 1 ELSE 0 END) AS missing_customer_rows
    FROM base_sales
    GROUP BY
        year_number,
        month_number,
        financial_year
)

SELECT
    year_number,
    month_number,
    month_name,
    financial_year,
    total_invoice_lines,
    total_orders,
    gross_revenue,
    valid_sales_revenue,
    cancelled_revenue,
    net_revenue,
    valid_sales_revenue * 0.18 AS estimated_gst_amount,
    CASE WHEN valid_orders > 0 THEN valid_sales_revenue / valid_orders ELSE 0 END AS average_order_value,
    CASE WHEN total_orders > 0 THEN CAST(cancelled_orders AS NUMERIC) / total_orders * 100 ELSE 0 END AS cancellation_rate_pct,
    total_customers,
    total_products_sold,
    total_quantity_sold,
    invalid_quantity_rows,
    invalid_price_rows,
    missing_customer_rows
FROM monthly_aggregates
