WITH staging_data AS (
    SELECT *
    FROM {{ ref('stg_online_retail') }}
)

SELECT
    CAST(MD5(CAST(s.raw_row_id AS VARCHAR) || s.invoice_no || s.stock_code) AS VARCHAR(32)) AS sales_key,
    s.raw_row_id,
    s.invoice_no,
    s.invoice_date_key AS date_key,
    COALESCE(d_cust.customer_key, CAST(MD5('UNKNOWN') AS VARCHAR(32))) AS customer_key,
    COALESCE(d_prod.product_key, CAST(MD5('UNKNOWN') AS VARCHAR(32))) AS product_key,
    s.stock_code,
    s.quantity,
    s.unit_price,
    s.gross_amount,
    s.is_cancelled,
    s.is_valid_quantity,
    s.is_valid_unit_price,
    s.has_customer_id,
    s.country,
    s.source_file_name,
    s.batch_id,
    s.ingested_at,
    CURRENT_TIMESTAMP AS created_at
FROM staging_data s
LEFT JOIN {{ ref('dim_customer') }} d_cust 
    ON COALESCE(s.customer_id, 'UNKNOWN') = d_cust.customer_id
LEFT JOIN {{ ref('dim_product') }} d_prod 
    ON s.stock_code = d_prod.stock_code
