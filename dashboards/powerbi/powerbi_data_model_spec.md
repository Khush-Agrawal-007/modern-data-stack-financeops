# Power BI Data Model Specification

## 1. Tables to Import
You should import the following tables directly from the `marts` and `warehouse` schemas of your PostgreSQL `vyapar360` database:

**Primary Marts (Fact Tables & Aggregated Reports):**
- `marts.mart_finance_monthly`
- `marts.mart_customer_rfm`
- `marts.mart_product_performance`
- `marts.mart_daily_sales`
- `marts.mart_data_quality`

**Supporting Dimensions (Optional Drill-Downs):**
- `warehouse.dim_date`
- `warehouse.dim_customer`
- `warehouse.dim_product`

---

## 2. Relationship Design
Create the following active relationships in the Power BI Model View:

| From Table (Many Side) | To Table (One Side) | Relationship Type | Cross Filter Direction |
| ---------------------- | ------------------- | ----------------- | ---------------------- |
| `mart_daily_sales[date_key]` | `dim_date[date_key]` | Many-to-One | Single |
| `mart_product_performance[product_key]` | `dim_product[product_key]` | One-to-One (or Many-to-One depending on grain) | Single |
| `mart_customer_rfm[customer_key]` | `dim_customer[customer_key]` | One-to-One (or Many-to-One depending on grain) | Single |

*Note: `mart_finance_monthly` and `mart_data_quality` are fully aggregated standalone tables. They do not need direct relationships with the dimension tables because their primary reporting grain is pre-calculated. Keep them as standalone tables in the model to avoid relationship conflicts.*

---

## 3. Formatting Rules
Apply these format strings immediately after loading the tables:

- **Revenue/Monetary Columns** (e.g., `total_valid_sales_revenue`, `estimated_gst_amount`, `monetary_value`): 
  - Format: Currency `₹` English (India)
  - Decimal Places: `2`
- **Percentages** (e.g., `cancellation_rate_pct`, `percent_total_revenue`):
  - Format: Percentage `%`
  - Decimal Places: `2`
- **Quantities/Counts** (e.g., `total_orders`, `total_quantity_sold`):
  - Format: Whole Number with Comma Separation `,`

---

## 4. Hidden Columns
To make the report authoring experience cleaner for business users, hide the following technical keys in the Report View:
- `customer_hash_key`
- `product_hash_key`
- `md5_hash` (if applicable)

---

## 5. Refresh Strategy
- **Mode:** Import Mode is recommended for performance since the dataset size is currently small (SME).
- **Schedule:** Since the underlying data is built by a daily Airflow batch job, configure the Power BI Service semantic model to refresh daily at **08:00 AM**, ensuring the latest pipeline run has completed.
