WITH product_base AS (
    SELECT
        p.product_key,
        p.stock_code,
        p.product_description,
        p.product_category,
        p.first_sold_date,
        p.last_sold_date,
        COUNT(DISTINCT f.invoice_no) AS total_orders,
        SUM(CASE WHEN f.is_cancelled = FALSE AND f.is_valid_quantity = TRUE AND f.is_valid_unit_price = TRUE THEN f.quantity ELSE 0 END) AS total_quantity_sold,
        SUM(f.gross_amount) AS gross_revenue,
        SUM(CASE WHEN f.is_cancelled = FALSE AND f.is_valid_quantity = TRUE AND f.is_valid_unit_price = TRUE THEN f.gross_amount ELSE 0 END) AS valid_sales_revenue,
        SUM(CASE WHEN f.is_cancelled = TRUE THEN ABS(f.quantity) ELSE 0 END) AS cancelled_quantity,
        SUM(CASE WHEN f.is_cancelled = TRUE THEN ABS(f.gross_amount) ELSE 0 END) AS cancelled_revenue,
        COUNT(f.raw_row_id) AS total_order_lines,
        SUM(CASE WHEN f.is_cancelled = TRUE THEN 1 ELSE 0 END) AS cancelled_order_lines
    FROM {{ ref('dim_product') }} p
    LEFT JOIN {{ ref('fact_sales') }} f ON p.product_key = f.product_key
    GROUP BY
        p.product_key,
        p.stock_code,
        p.product_description,
        p.product_category,
        p.first_sold_date,
        p.last_sold_date
),

product_metrics AS (
    SELECT
        *,
        CASE WHEN total_order_lines > 0 THEN CAST(cancelled_order_lines AS NUMERIC) / total_order_lines * 100 ELSE 0 END AS cancellation_rate_pct,
        CASE WHEN total_quantity_sold > 0 THEN valid_sales_revenue / total_quantity_sold ELSE 0 END AS average_unit_price
    FROM product_base
),

ranked_products AS (
    SELECT
        *,
        RANK() OVER (ORDER BY valid_sales_revenue DESC) AS revenue_rank,
        RANK() OVER (ORDER BY total_quantity_sold DESC) AS quantity_rank,
        PERCENT_RANK() OVER (ORDER BY total_quantity_sold ASC) AS quantity_percentile
    FROM product_metrics
)

SELECT
    product_key,
    stock_code,
    product_description,
    product_category,
    first_sold_date,
    last_sold_date,
    total_orders,
    total_quantity_sold,
    gross_revenue,
    valid_sales_revenue,
    cancelled_quantity,
    cancelled_revenue,
    cancellation_rate_pct,
    average_unit_price,
    revenue_rank,
    quantity_rank,
    CASE WHEN quantity_percentile <= 0.2 THEN TRUE ELSE FALSE END AS slow_moving_flag,
    CASE WHEN cancellation_rate_pct >= 20 THEN TRUE ELSE FALSE END AS high_cancellation_flag
FROM ranked_products
