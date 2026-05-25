WITH daily_base AS (
    SELECT
        d.date_key,
        d.date_day,
        d.day_of_month,
        d.month_number,
        d.month_name,
        d.quarter_number,
        d.year_number,
        d.financial_year,
        COUNT(DISTINCT f.invoice_no) AS total_orders,
        COUNT(f.raw_row_id) AS total_invoice_lines,
        SUM(CASE WHEN f.is_cancelled = FALSE AND f.is_valid_quantity = TRUE AND f.is_valid_unit_price = TRUE THEN f.gross_amount ELSE 0 END) AS valid_sales_revenue,
        SUM(CASE WHEN f.is_cancelled = TRUE THEN ABS(f.gross_amount) ELSE 0 END) AS cancelled_revenue,
        SUM(f.gross_amount) AS net_revenue,
        SUM(CASE WHEN f.is_cancelled = FALSE AND f.is_valid_quantity = TRUE AND f.is_valid_unit_price = TRUE THEN f.quantity ELSE 0 END) AS total_quantity_sold,
        COUNT(DISTINCT f.customer_key) AS active_customers,
        COUNT(DISTINCT f.product_key) AS active_products,
        COUNT(DISTINCT CASE WHEN f.is_cancelled = FALSE AND f.is_valid_quantity = TRUE AND f.is_valid_unit_price = TRUE THEN f.invoice_no END) AS valid_orders
    FROM {{ ref('dim_date') }} d
    LEFT JOIN {{ ref('fact_sales') }} f ON d.date_key = f.date_key
    GROUP BY
        d.date_key,
        d.date_day,
        d.day_of_month,
        d.month_number,
        d.month_name,
        d.quarter_number,
        d.year_number,
        d.financial_year
),

daily_metrics AS (
    SELECT
        *,
        CASE WHEN valid_orders > 0 THEN valid_sales_revenue / valid_orders ELSE 0 END AS average_order_value,
        SUM(valid_sales_revenue) OVER (ORDER BY date_day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS rolling_7_day_revenue,
        SUM(valid_sales_revenue) OVER (ORDER BY date_day ROWS BETWEEN 29 PRECEDING AND CURRENT ROW) AS rolling_30_day_revenue
    FROM daily_base
)

SELECT
    date_key,
    date_day,
    day_of_month,
    month_number,
    month_name,
    quarter_number,
    year_number,
    financial_year,
    total_orders,
    total_invoice_lines,
    valid_sales_revenue,
    cancelled_revenue,
    net_revenue,
    total_quantity_sold,
    active_customers,
    active_products,
    average_order_value,
    rolling_7_day_revenue,
    rolling_30_day_revenue
FROM daily_metrics
