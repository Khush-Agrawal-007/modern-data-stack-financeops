WITH raw_data AS (
    SELECT *
    FROM {{ source('raw', 'raw_online_retail') }}
)

SELECT
    raw_row_id,
    TRIM(invoice_no) AS invoice_no,
    TRIM(stock_code) AS stock_code,
    NULLIF(TRIM(description), '') AS product_description,
    quantity,
    invoice_date,
    unit_price,
    CAST(TRIM(customer_id) AS TEXT) AS customer_id,
    TRIM(country) AS country,
    
    -- Calculated Fields
    (quantity * unit_price) AS gross_amount,
    
    -- Flags
    CASE WHEN TRIM(invoice_no) LIKE 'C%' THEN TRUE ELSE FALSE END AS is_cancelled,
    CASE WHEN quantity IS NOT NULL AND quantity != 0 THEN TRUE ELSE FALSE END AS is_valid_quantity,
    CASE WHEN unit_price IS NOT NULL AND unit_price > 0 THEN TRUE ELSE FALSE END AS is_valid_unit_price,
    CASE WHEN customer_id IS NOT NULL AND TRIM(customer_id) != '' THEN TRUE ELSE FALSE END AS has_customer_id,
    
    -- Date parsing
    EXTRACT(YEAR FROM invoice_date) AS invoice_year,
    EXTRACT(MONTH FROM invoice_date) AS invoice_month,
    CAST(TO_CHAR(invoice_date, 'YYYYMMDD') AS INTEGER) AS invoice_date_key,
    
    -- Metadata
    source_file_name,
    batch_id,
    ingested_at,
    CURRENT_TIMESTAMP AS staged_at

FROM raw_data
