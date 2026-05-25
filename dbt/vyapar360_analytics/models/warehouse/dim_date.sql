WITH distinct_dates AS (
    SELECT DISTINCT
        CAST(invoice_date AS DATE) AS date_day
    FROM {{ ref('stg_online_retail') }}
    WHERE invoice_date IS NOT NULL
)

SELECT
    CAST(TO_CHAR(date_day, 'YYYYMMDD') AS INTEGER) AS date_key,
    date_day,
    CAST(EXTRACT(DAY FROM date_day) AS INTEGER) AS day_of_month,
    CAST(EXTRACT(MONTH FROM date_day) AS INTEGER) AS month_number,
    TRIM(TO_CHAR(date_day, 'Month')) AS month_name,
    CAST(EXTRACT(QUARTER FROM date_day) AS INTEGER) AS quarter_number,
    CAST(EXTRACT(YEAR FROM date_day) AS INTEGER) AS year_number,
    -- Indian Financial Year logic: April to March (e.g., FY 2010-11)
    CASE 
        WHEN EXTRACT(MONTH FROM date_day) >= 4 THEN 
            'FY ' || CAST(EXTRACT(YEAR FROM date_day) AS VARCHAR) || '-' || RIGHT(CAST(EXTRACT(YEAR FROM date_day) + 1 AS VARCHAR), 2)
        ELSE 
            'FY ' || CAST(EXTRACT(YEAR FROM date_day) - 1 AS VARCHAR) || '-' || RIGHT(CAST(EXTRACT(YEAR FROM date_day) AS VARCHAR), 2)
    END AS financial_year,
    CASE 
        WHEN EXTRACT(ISODOW FROM date_day) IN (6, 7) THEN TRUE 
        ELSE FALSE 
    END AS is_weekend
FROM distinct_dates
