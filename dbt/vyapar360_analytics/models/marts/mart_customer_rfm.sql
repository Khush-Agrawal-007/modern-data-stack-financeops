WITH max_date_cte AS (
    SELECT MAX(date_day) AS max_date
    FROM {{ ref('dim_date') }}
),

customer_base AS (
    SELECT
        c.customer_key,
        c.customer_id,
        c.customer_type,
        c.first_purchase_date,
        c.last_purchase_date,
        c.total_cancelled_orders,
        CASE WHEN c.total_orders > 0 THEN CAST(c.total_cancelled_orders AS NUMERIC) / c.total_orders * 100 ELSE 0 END AS cancellation_rate_pct,
        COUNT(DISTINCT CASE WHEN f.is_cancelled = FALSE AND f.is_valid_quantity = TRUE AND f.is_valid_unit_price = TRUE THEN f.invoice_no END) AS frequency_orders,
        SUM(CASE WHEN f.is_cancelled = FALSE AND f.is_valid_quantity = TRUE AND f.is_valid_unit_price = TRUE THEN f.gross_amount ELSE 0 END) AS monetary_value,
        SUM(CASE WHEN f.is_cancelled = FALSE AND f.is_valid_quantity = TRUE AND f.is_valid_unit_price = TRUE THEN f.quantity ELSE 0 END) AS total_quantity_purchased
    FROM {{ ref('dim_customer') }} c
    LEFT JOIN {{ ref('fact_sales') }} f ON c.customer_key = f.customer_key
    GROUP BY
        c.customer_key,
        c.customer_id,
        c.customer_type,
        c.first_purchase_date,
        c.last_purchase_date,
        c.total_cancelled_orders,
        c.total_orders
),

rfm_calc AS (
    SELECT
        b.*,
        CAST(m.max_date - CAST(b.last_purchase_date AS DATE) AS INTEGER) AS recency_days
    FROM customer_base b
    CROSS JOIN max_date_cte m
),

rfm_scoring AS (
    SELECT
        *,
        CASE WHEN customer_type = 'Unknown Customer' THEN 1 ELSE NTILE(5) OVER (PARTITION BY customer_type ORDER BY recency_days DESC) END AS rfm_recency_score,
        CASE WHEN customer_type = 'Unknown Customer' THEN 1 ELSE NTILE(5) OVER (PARTITION BY customer_type ORDER BY frequency_orders ASC) END AS rfm_frequency_score,
        CASE WHEN customer_type = 'Unknown Customer' THEN 1 ELSE NTILE(5) OVER (PARTITION BY customer_type ORDER BY monetary_value ASC) END AS rfm_monetary_score
    FROM rfm_calc
),

rfm_final AS (
    SELECT
        *,
        (rfm_recency_score + rfm_frequency_score + rfm_monetary_score) AS rfm_total_score
    FROM rfm_scoring
)

SELECT
    customer_key,
    customer_id,
    customer_type,
    first_purchase_date,
    last_purchase_date,
    COALESCE(recency_days, 9999) AS recency_days,
    frequency_orders,
    monetary_value,
    total_quantity_purchased,
    total_cancelled_orders AS cancelled_orders,
    cancellation_rate_pct,
    rfm_recency_score,
    rfm_frequency_score,
    rfm_monetary_score,
    rfm_total_score,
    CASE
        WHEN customer_type = 'Unknown Customer' THEN 'Unknown Customer'
        WHEN rfm_total_score >= 13 THEN 'Champions'
        WHEN rfm_total_score >= 10 THEN 'Loyal Customers'
        WHEN rfm_total_score >= 7 THEN 'Potential Loyalists'
        WHEN rfm_total_score >= 5 THEN 'At Risk'
        ELSE 'Low Value'
    END AS customer_segment
FROM rfm_final
