-- ==============================================================================
-- Vyapar360 Dashboard Validation Queries
-- ==============================================================================
-- Purpose: Run these queries in PGAdmin to validate that the Power BI 
-- dashboard KPI cards are calculating numbers correctly against the database.
-- ==============================================================================

-- 1. Total Valid Sales Revenue & Estimated GST
SELECT 
    SUM(total_valid_sales_revenue) AS total_valid_sales_revenue,
    SUM(net_revenue) AS total_net_revenue,
    SUM(estimated_gst_amount) AS total_estimated_gst
FROM marts.mart_finance_monthly;

-- 2. Total Orders & Cancellation Rate
WITH totals AS (
    SELECT 
        SUM(total_orders) AS valid_orders,
        SUM(cancelled_orders) AS cancelled_orders
    FROM marts.mart_finance_monthly
)
SELECT 
    valid_orders + cancelled_orders AS total_orders_placed,
    cancelled_orders,
    ROUND((cancelled_orders::numeric / NULLIF(valid_orders + cancelled_orders, 0)) * 100, 2) AS cancellation_rate_pct
FROM totals;

-- 3. Monthly Revenue Totals (For Line Chart Check)
SELECT 
    report_month,
    SUM(total_valid_sales_revenue) AS monthly_revenue
FROM marts.mart_finance_monthly
GROUP BY report_month
ORDER BY report_month DESC;

-- 4. Customer Segment Counts (For Donut Chart Check)
SELECT 
    rfm_segment,
    COUNT(*) AS total_customers,
    SUM(monetary_value) AS segment_revenue
FROM marts.mart_customer_rfm
GROUP BY rfm_segment
ORDER BY total_customers DESC;

-- 5. Top 10 Products by Valid Sales Revenue (For Bar Chart Check)
SELECT 
    description,
    total_valid_sales_revenue,
    total_quantity_sold
FROM marts.mart_product_performance
ORDER BY total_valid_sales_revenue DESC
LIMIT 10;

-- 6. Data Quality Severity Counts (For Alert Card Check)
SELECT 
    severity_level,
    SUM(issue_count) AS total_issues
FROM marts.mart_data_quality
GROUP BY severity_level
ORDER BY 
    CASE WHEN severity_level = 'High' THEN 1
         WHEN severity_level = 'Medium' THEN 2
         ELSE 3 END;
