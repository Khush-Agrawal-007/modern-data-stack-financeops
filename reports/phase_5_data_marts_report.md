# Phase 5 Data Marts Report

## Marts Project Summary
- **Input Warehouse Models:** dim_date, dim_customer, dim_product, fact_sales
- **Target Schema:** marts

## Row Count Validation
- **mart_finance_monthly:** 13
- **mart_customer_rfm:** 4373
- **mart_product_performance:** 4071
- **mart_daily_sales:** 305
- **mart_data_quality:** 11

## Duplicate Key Checks
- **mart_finance_monthly duplicates:** 0
- **mart_customer_rfm duplicates:** 0
- **mart_product_performance duplicates:** 0
- **mart_daily_sales duplicates:** 0
- **mart_data_quality duplicates:** 0

## KPI Sanity Checks
- **Null Finance Valid Sales:** 0
- **Null Finance GST Amount:** 0
- **Null Customer Monetary Value:** 0
- **Null Product Valid Sales:** 0
- **Null Daily Rolling 7-Day Revenue:** 0
- **KPI Sanity Status:** PASSED

## Business Highlights
### Finance Summaries
- **Total Valid Sales Revenue:** 10666684.54
- **Total Estimated GST:** 1920003.22

### Customer Segments
- **Potential Loyalists:** 1086
- **Loyal Customers:** 1009
- **Champions:** 951
- **At Risk:** 808
- **Low Value:** 518
- **Unknown Customer:** 1

### Top 10 Products by Valid Revenue
1. DOTCOM POSTAGE: 206248.77
1. REGENCY CAKESTAND 3 TIER: 174484.74
1. PAPER CRAFT , LITTLE BIRDIE: 168469.60
1. wrongly marked carton 22804: 104518.80
1. PARTY BUNTING: 99504.33
1. JUMBO BAG RED RETROSPOT: 94340.05
1. MEDIUM CERAMIC TOP STORAGE JAR: 81700.92
1. Manual: 78110.27
1. POSTAGE: 78101.88
1. website fixed: 66964.99

### Data Quality Summary
- **total_fact_rows:** 541909 (INFO)
- **total_invalid_quantity_rows:** 0 (INFO)
- **total_invalid_price_rows:** 2517 (MEDIUM)
- **total_missing_customer_rows:** 135080 (LOW)
- **total_cancelled_rows:** 9288 (INFO)
- **total_null_date_key_rows:** 0 (INFO)
- **total_null_customer_key_rows:** 0 (INFO)
- **total_null_product_key_rows:** 0 (INFO)
- **duplicate_sales_key_count:** 0 (INFO)
- **valid_sales_rows:** 530104 (INFO)
- **cancelled_revenue_amount:** 896812.4900 (INFO)

## dbt Execution Status
- **dbt Run:** PASSED
- **dbt Test:** PASSED

## Issues Found
- None

## Readiness for Phase 6
- **Ready for Phase 6:** Yes
