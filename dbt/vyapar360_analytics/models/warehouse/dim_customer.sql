WITH customer_stats AS (
    SELECT
        customer_id,
        MIN(invoice_date) AS first_purchase_date,
        MAX(invoice_date) AS last_purchase_date,
        COUNT(DISTINCT invoice_no) AS total_orders,
        SUM(quantity) AS total_quantity,
        SUM(gross_amount) AS total_gross_amount,
        COUNT(DISTINCT CASE WHEN is_cancelled = TRUE THEN invoice_no END) AS total_cancelled_orders
    FROM {{ ref('stg_online_retail') }}
    WHERE customer_id IS NOT NULL AND TRIM(customer_id) != ''
    GROUP BY customer_id
),

known_customers AS (
    SELECT
        CAST(MD5(customer_id) AS VARCHAR(32)) AS customer_key,
        customer_id,
        'Known Customer' AS customer_type,
        first_purchase_date,
        last_purchase_date,
        total_orders,
        total_quantity,
        total_gross_amount,
        total_cancelled_orders,
        FALSE AS has_missing_customer_id,
        CURRENT_TIMESTAMP AS created_at
    FROM customer_stats
),

unknown_customer_stats AS (
    SELECT
        MIN(invoice_date) AS first_purchase_date,
        MAX(invoice_date) AS last_purchase_date,
        COUNT(DISTINCT invoice_no) AS total_orders,
        SUM(quantity) AS total_quantity,
        SUM(gross_amount) AS total_gross_amount,
        COUNT(DISTINCT CASE WHEN is_cancelled = TRUE THEN invoice_no END) AS total_cancelled_orders
    FROM {{ ref('stg_online_retail') }}
    WHERE customer_id IS NULL OR TRIM(customer_id) = ''
),

unknown_customer AS (
    SELECT
        CAST(MD5('UNKNOWN') AS VARCHAR(32)) AS customer_key,
        'UNKNOWN' AS customer_id,
        'Unknown Customer' AS customer_type,
        first_purchase_date,
        last_purchase_date,
        COALESCE(total_orders, 0) AS total_orders,
        COALESCE(total_quantity, 0) AS total_quantity,
        COALESCE(total_gross_amount, 0) AS total_gross_amount,
        COALESCE(total_cancelled_orders, 0) AS total_cancelled_orders,
        TRUE AS has_missing_customer_id,
        CURRENT_TIMESTAMP AS created_at
    FROM unknown_customer_stats
)

SELECT * FROM known_customers
UNION ALL
SELECT * FROM unknown_customer
