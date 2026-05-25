# Power BI Visual Specification

## Page 1: Executive Overview
**Objective:** Provide high-level business health for the SME owner/CFO.

| Visual Name | Visual Type | Source Table | Fields/Measures Used | Business Question Answered |
| :--- | :--- | :--- | :--- | :--- |
| KPI Cards (Top row) | Multi-row Card / Cards | `mart_finance_monthly` | `[Total Valid Sales Revenue]`, `[Net Revenue]`, `[Estimated GST]`, `[Total Orders]`, `[Average Order Value]`, `[Cancellation Rate %]` | What is our overall performance? |
| Monthly Revenue Trend | Line Chart | `mart_finance_monthly` | X: `report_month`, Y: `[Total Valid Sales Revenue]` | How is revenue trending over time? |
| Gross vs Valid Sales | Clustered Column Chart | `mart_finance_monthly` | X: `report_month`, Y: `[Gross Revenue]`, `[Total Valid Sales Revenue]` | How much revenue is lost to cancellations? |
| Top 10 Products | Bar Chart | `mart_product_performance` | Y: `description`, X: `[Total Valid Sales Revenue]` (Top N=10 filter) | What are our best sellers? |
| Customer Segment Distribution | Donut Chart | `mart_customer_rfm` | Legend: `rfm_segment`, Values: `[Total Customers]` | How healthy is our customer base? |
| Data Quality Alert | Card | `mart_data_quality` | `[High Severity Issue Count]` | Is the dashboard data currently trustworthy? |

**Insight Text Box:** *"Revenue peaks in Q4. Customer base is healthy but requires attention on 'At Risk' segments."*

---

## Page 2: Finance Performance
**Objective:** Monthly CFO reporting and financial reconciliation.

| Visual Name | Visual Type | Source Table | Fields/Measures Used | Business Question Answered |
| :--- | :--- | :--- | :--- | :--- |
| Valid vs Net Revenue | Area Chart | `mart_finance_monthly` | X: `report_month`, Y: `[Total Valid Sales Revenue]`, `[Total Net Revenue]` | What is our true bottom line after cancellations? |
| Estimated GST Trend | Line Chart | `mart_finance_monthly` | X: `report_month`, Y: `[Estimated GST]` | What is our monthly tax liability? |
| Cancellation Trend | Line Chart | `mart_finance_monthly` | X: `report_month`, Y: `[Cancelled Revenue]` | Are cancellations growing? |
| Average Order Value | KPI Card | `mart_finance_monthly` | `[Average Order Value]` | Are customers spending more per transaction? |
| Finance Matrix | Matrix | `mart_finance_monthly` | Rows: `financial_year`, `report_month`. Values: `[Total Valid Sales Revenue]`, `[Net Revenue]`, `[Estimated GST]` | Detailed monthly ledger view. |

**Slicers:** `financial_year`, `report_month`
**Insight Text Box:** *"GST is calculated at a flat 18% of Valid Sales Revenue. Cancelled revenue is completely excluded from net calculations."*

---

## Page 3: Customer Intelligence
**Objective:** Customer segmentation and retention-style analysis.

| Visual Name | Visual Type | Source Table | Fields/Measures Used | Business Question Answered |
| :--- | :--- | :--- | :--- | :--- |
| RFM Distribution | Tree Map | `mart_customer_rfm` | Category: `rfm_segment`, Values: `[Total Customers]` | What is the size of each segment? |
| Segment Revenue | Bar Chart | `mart_customer_rfm` | X: `rfm_segment`, Y: `[Total Valid Sales Revenue]` | Which segment drives the most revenue? |
| Top 20 Customers | Table | `mart_customer_rfm` | Columns: `customer_id`, `monetary_value`, `frequency_count`, `recency_days`, `rfm_segment` (Top N=20) | Who are our VIPs? |
| Frequency vs Monetary | Scatter Chart | `mart_customer_rfm` | X: `frequency_count`, Y: `[monetary_value]`, Details: `customer_id` | How does purchase frequency correlate to spend? |
| Segment Cancellations | Bar Chart | `mart_customer_rfm` | X: `rfm_segment`, Y: `total_cancelled_orders` | Which segment cancels the most? |

**Insight Text Box:** *"Champions buy often and spend the most. Potential Loyalists need nurturing campaigns."*

---

## Page 4: Product Performance
**Objective:** Product and inventory-style business analysis.

| Visual Name | Visual Type | Source Table | Fields/Measures Used | Business Question Answered |
| :--- | :--- | :--- | :--- | :--- |
| Top Revenue Products | Bar Chart | `mart_product_performance` | Y: `description`, X: `[Total Valid Sales Revenue]` | Which items drive our topline? |
| Top Quantity Products | Bar Chart | `mart_product_performance` | Y: `description`, X: `total_quantity_sold` | What moves the most volume? |
| Slow Moving Inventory | Table | `mart_product_performance` | Filter: `is_slow_moving = TRUE`. Columns: `description`, `total_quantity_sold` | What stock is stale? |
| High Cancellation Items | Table | `mart_product_performance` | Filter: `is_high_cancellation = TRUE`. Columns: `description`, `cancellation_rate_pct` | What products are returned/cancelled often? |
| Product Ranks | Table | `mart_product_performance` | Columns: `revenue_rank`, `description`, `total_valid_sales_revenue` | Complete rank list. |

**Insight Text Box:** *"Dotcom Postage drives major revenue. Be cautious of high cancellation items as they hurt net profitability."*

---

## Page 5: Daily Sales Trend
**Objective:** Operational sales monitoring.

| Visual Name | Visual Type | Source Table | Fields/Measures Used | Business Question Answered |
| :--- | :--- | :--- | :--- | :--- |
| Daily Revenue | Line Chart | `mart_daily_sales` | X: `report_date`, Y: `daily_valid_sales_revenue` | What are our daily sales? |
| Rolling 7/30 Day | Line Chart | `mart_daily_sales` | X: `report_date`, Y: `rolling_7d_revenue`, `rolling_30d_revenue` | How is the moving trend? |
| Daily Order Volume | Column Chart | `mart_daily_sales` | X: `report_date`, Y: `daily_order_count` | Are transaction volumes stable? |
| Active Customers | Line Chart | `mart_daily_sales` | X: `report_date`, Y: `active_customers` | How many unique shoppers per day? |
| Active Products | Line Chart | `mart_daily_sales` | X: `report_date`, Y: `active_products` | How much of our catalog moves daily? |

**Insight Text Box:** *"Rolling 30-day metrics smooth out weekend drops and highlight the true directional trend."*

---

## Page 6: Data Quality Monitor
**Objective:** Production credibility and data trust.

| Visual Name | Visual Type | Source Table | Fields/Measures Used | Business Question Answered |
| :--- | :--- | :--- | :--- | :--- |
| High Severity Alert | Card | `mart_data_quality` | `[High Severity Issue Count]` | Do we have critical data errors? |
| Missing Customers | Card | `mart_data_quality` | `[Missing Customer Rows]` | How many transactions lack a customer ID? |
| Invalid Prices | Card | `mart_data_quality` | `[Invalid Price Rows]` | How many rows had negative unit prices? |
| Severity Breakdown | Donut Chart | `mart_data_quality` | Legend: `severity_level`, Values: `issue_count` | What is the risk spread? |
| Full Quality Log | Table | `mart_data_quality` | Columns: `quality_metric`, `issue_count`, `severity_level`, `last_checked_at` | Detailed audit log. |

**Insight Text Box:** *"This page monitors data reliability before business users consume the dashboard. A High severity count > 0 requires immediate engineering investigation."*
