# Power BI DAX Measures Specification

Create a dedicated "Measures Table" in Power BI (Enter Data -> name it `_Measures`) and place the following DAX measures inside it.

## 1. Revenue Measures
**(Source Table: `mart_finance_monthly` and `mart_daily_sales`)**

```dax
Total Valid Sales Revenue = SUM(mart_finance_monthly[total_valid_sales_revenue])

Total Net Revenue = SUM(mart_finance_monthly[net_revenue])

Gross Revenue = SUM(mart_finance_monthly[total_gross_revenue])

Cancelled Revenue = SUM(mart_finance_monthly[total_cancelled_revenue])

Estimated GST = SUM(mart_finance_monthly[estimated_gst_amount])

Average Order Value = DIVIDE([Total Valid Sales Revenue], [Total Orders], 0)

Revenue MoM Growth % = 
VAR CurrentMonth = [Total Valid Sales Revenue]
VAR PreviousMonth = CALCULATE([Total Valid Sales Revenue], PREVIOUSMONTH(dim_date[full_date]))
RETURN DIVIDE(CurrentMonth - PreviousMonth, PreviousMonth, 0)

Revenue Contribution % = 
DIVIDE(
    SUM(mart_product_performance[total_valid_sales_revenue]), 
    CALCULATE(SUM(mart_product_performance[total_valid_sales_revenue]), ALL(mart_product_performance))
)
```

## 2. Orders Measures
**(Source Table: `mart_finance_monthly`)**

```dax
Total Orders = SUM(mart_finance_monthly[total_orders])

Cancelled Orders = SUM(mart_finance_monthly[cancelled_orders])

Cancellation Rate % = DIVIDE([Cancelled Orders], [Total Orders] + [Cancelled Orders], 0)

Total Invoice Lines = SUM(mart_finance_monthly[total_invoice_lines])
```

## 3. Customers Measures
**(Source Table: `mart_customer_rfm`)**

```dax
Total Customers = COUNTROWS(mart_customer_rfm)

Known Customers = CALCULATE([Total Customers], mart_customer_rfm[customer_id] <> "UNKNOWN")

Unknown Customers = CALCULATE([Total Customers], mart_customer_rfm[customer_id] = "UNKNOWN")

Champions Count = CALCULATE([Total Customers], mart_customer_rfm[rfm_segment] = "Champions")

At Risk Customers Count = CALCULATE([Total Customers], mart_customer_rfm[rfm_segment] = "At Risk")

Average Monetary Value = AVERAGE(mart_customer_rfm[monetary_value])
```

## 4. Products Measures
**(Source Table: `mart_product_performance`)**

```dax
Total Products = COUNTROWS(mart_product_performance)

Slow Moving Products = CALCULATE([Total Products], mart_product_performance[is_slow_moving] = TRUE)

High Cancellation Products = CALCULATE([Total Products], mart_product_performance[is_high_cancellation] = TRUE)

Top Product Revenue = MAXX(mart_product_performance, mart_product_performance[total_valid_sales_revenue])
```

## 5. Data Quality Measures
**(Source Table: `mart_data_quality`)**

```dax
High Severity Issue Count = CALCULATE(COUNTROWS(mart_data_quality), mart_data_quality[severity_level] = "High")

Invalid Quantity Rows = CALCULATE(SUM(mart_data_quality[issue_count]), mart_data_quality[quality_metric] = "invalid_quantity_rows")

Invalid Price Rows = CALCULATE(SUM(mart_data_quality[issue_count]), mart_data_quality[quality_metric] = "invalid_price_rows")

Missing Customer Rows = CALCULATE(SUM(mart_data_quality[issue_count]), mart_data_quality[quality_metric] = "missing_customer_rows")

Duplicate Sales Key Count = CALCULATE(SUM(mart_data_quality[issue_count]), mart_data_quality[quality_metric] = "duplicate_sales_key")
```
