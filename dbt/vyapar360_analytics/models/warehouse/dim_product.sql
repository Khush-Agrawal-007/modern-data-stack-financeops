WITH product_raw AS (
    SELECT
        stock_code,
        NULLIF(TRIM(product_description), '') AS description,
        invoice_date,
        quantity,
        gross_amount
    FROM {{ ref('stg_online_retail') }}
),

product_desc AS (
    SELECT
        stock_code,
        MAX(description) AS product_description
    FROM product_raw
    GROUP BY stock_code
),

product_stats AS (
    SELECT
        stock_code,
        MIN(invoice_date) AS first_sold_date,
        MAX(invoice_date) AS last_sold_date,
        SUM(quantity) AS total_quantity_sold,
        SUM(gross_amount) AS total_gross_amount,
        SUM(CASE WHEN quantity < 0 THEN quantity ELSE 0 END) AS total_cancelled_quantity
    FROM product_raw
    GROUP BY stock_code
),

known_products AS (
    SELECT
        CAST(MD5(p.stock_code) AS VARCHAR(32)) AS product_key,
        p.stock_code,
        COALESCE(d.product_description, 'No Description') AS product_description,
        CASE
            WHEN UPPER(p.stock_code) IN ('POST', 'C2', 'DOT', 'D', 'M', 'BANK CHARGES', 'AMAZONFEE') 
                 OR UPPER(d.product_description) LIKE '%POSTAGE%' 
                 OR UPPER(d.product_description) LIKE '%CARRIAGE%' 
                 OR UPPER(d.product_description) LIKE '%DOTCOM%' 
                 OR UPPER(d.product_description) LIKE '%BANK CHARGES%' 
                 OR UPPER(d.product_description) LIKE '%AMAZON FEE%' THEN 'Postage/Service'
            ELSE 'Retail Product'
        END AS product_category,
        p.first_sold_date,
        p.last_sold_date,
        p.total_quantity_sold,
        p.total_gross_amount,
        p.total_cancelled_quantity,
        FALSE AS is_unknown_product,
        CURRENT_TIMESTAMP AS created_at
    FROM product_stats p
    LEFT JOIN product_desc d ON p.stock_code = d.stock_code
),

unknown_product AS (
    SELECT
        CAST(MD5('UNKNOWN') AS VARCHAR(32)) AS product_key,
        'UNKNOWN' AS stock_code,
        'Unknown Product' AS product_description,
        'Unknown' AS product_category,
        NULL::TIMESTAMP AS first_sold_date,
        NULL::TIMESTAMP AS last_sold_date,
        0 AS total_quantity_sold,
        0.0 AS total_gross_amount,
        0 AS total_cancelled_quantity,
        TRUE AS is_unknown_product,
        CURRENT_TIMESTAMP AS created_at
)

SELECT * FROM known_products
UNION ALL
SELECT * FROM unknown_product
