# Phase 4 Warehouse Model Report

## Warehouse Project Summary
- **Source Model Used:** staging.stg_online_retail
- **Target Schema:** warehouse

## Row Count Validation
- **Staging Row Count:** 541909
- **Fact Sales Row Count:** 541909
- **Row Count Match:** Yes

## Dimension Table Row Counts
- **dim_date Row Count:** 305
- **dim_customer Row Count:** 4373
- **dim_product Row Count:** 4071

## Key Quality Check Metrics
- **Null date_key count in fact_sales:** 0
- **Null customer_key count in fact_sales:** 0
- **Null product_key count in fact_sales:** 0
- **Duplicate sales_key count in fact_sales:** 0

## dbt Execution Status
- **dbt Run:** PASSED
- **dbt Test:** PASSED

## Issues Found
- None

## Readiness for Phase 5
- **Ready for Phase 5:** Yes
