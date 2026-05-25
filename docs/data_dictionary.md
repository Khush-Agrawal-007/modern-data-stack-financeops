# Data Dictionary

## Raw Tables
<!-- TODO: Define columns for raw data -->

## Dimension Tables

### `warehouse.dim_date`
*Tracks date calendars and Indian Financial Year categorization.*
- **`date_key`** (int): Unique integer key in YYYYMMDD format.
- **`date_day`** (date): Standard date type day reference.
- **`day_of_month`** (int): Day number in the month.
- **`month_number`** (int): Month number in the year.
- **`month_name`** (text): Full name of the month.
- **`quarter_number`** (int): Quarter number of the year.
- **`year_number`** (int): Calendar year.
- **`financial_year`** (text): SME Nagpur Nagpur Nagpur Indian Gifting fiscal period (e.g. FY 2010-11) starting in April.
- **`is_weekend`** (boolean): True for Saturdays/Sundays.

### `warehouse.dim_customer`
*Tracks customer lifecycle purchase history and overall aggregations.*
- **`customer_key`** (text): Unique customer hash surrogate key (MD5 of customer_id).
- **`customer_id`** (text): Customer business key (handles 'UNKNOWN' fallback).
- **`customer_type`** (text): Classification ('Known Customer' vs 'Unknown Customer').
- **`first_purchase_date`** (timestamp): Initial transaction timestamp.
- **`last_purchase_date`** (timestamp): Most recent transaction timestamp.
- **`total_orders`** (int): Aggregated count of distinct orders.
- **`total_quantity`** (int): Aggregated sum of products bought.
- **`total_gross_amount`** (numeric): Total cash flow value from the customer.
- **`total_cancelled_orders`** (int): Count of cancelled transactions.
- **`has_missing_customer_id`** (boolean): True for the fallback bucket.

### `warehouse.dim_product`
*Tracks stock attributes and category classification.*
- **`product_key`** (text): Unique product hash surrogate key (MD5 of stock_code).
- **`stock_code`** (text): Product stock code.
- **`product_description`** (text): High-quality standardized product detail.
- **`product_category`** (text): SME category logic ('Postage/Service' or 'Retail Product').
- **`first_sold_date`** (timestamp): Date product was first transacted.
- **`last_sold_date`** (timestamp): Date product was most recently transacted.
- **`total_quantity_sold`** (int): Total count of units sold.
- **`total_gross_amount`** (numeric): Lifetime gross cash value.
- **`total_cancelled_quantity`** (int): Total volume of cancelled items.
- **`is_unknown_product`** (boolean): True for the fallback bucket.

## Fact Tables

### `warehouse.fact_sales`
*Main transactional sales fact table. Records every order line transaction.*
- **`sales_key`** (text): Unique sale surrogate key (MD5 of raw_row_id + invoice_no + stock_code).
- **`raw_row_id`** (bigint): Source sequence ID.
- **`invoice_no`** (text): Invoice transaction number.
- **`date_key`** (int): Foreign key join reference to `dim_date.date_key`.
- **`customer_key`** (text): Foreign key join reference to `dim_customer.customer_key`.
- **`product_key`** (text): Foreign key join reference to `dim_product.product_key`.
- **`stock_code`** (text): Product stock code.
- **`quantity`** (int): Product transaction quantity.
- **`unit_price`** (numeric): Unit sales price of the product.
- **`gross_amount`** (numeric): Line sale value (quantity * unit_price).
- **`is_cancelled`** (boolean): True if invoice number starts with 'C'.
- **`is_valid_quantity`** (boolean): Validation flag.
- **`is_valid_unit_price`** (boolean): Validation flag.
- **`has_customer_id`** (boolean): Validation flag.
- **`country`** (text): Country origin of the invoice.
- **`source_file_name`** (text): Data ingestion file reference.
- **`batch_id`** (text): Data ingestion batch identifier.
- **`ingested_at`** (timestamp): Timestamp of raw ingestion.
- **`created_at`** (timestamp): Timestamp of warehouse row creation.

## Data Marts

### `marts.mart_finance_monthly`
*Power BI Source: Finance Performance Page*
Aggregates financial KPIs at the year/month grain, calculating metrics like `valid_sales_revenue`, `cancelled_revenue`, and `estimated_gst_amount`.

### `marts.mart_customer_rfm`
*Power BI Source: Customer Intelligence Page*
Provides per-customer metrics such as `recency_days`, `frequency_orders`, `monetary_value`, and groups customers into business-ready segments like "Champions" or "At Risk".

### `marts.mart_product_performance`
*Power BI Source: Product Performance Page*
Evaluates products based on valid sales revenue, ranks them, and flags slow-moving or high-cancellation products.

### `marts.mart_daily_sales`
*Power BI Source: Daily Sales Trend Page*
Time-series mart providing day-by-day metrics and moving averages (7-day and 30-day rolling revenue).

### `marts.mart_data_quality`
*Power BI Source: Data Quality Monitor Page*
Captures data quality metrics like missing keys or invalid prices and categorizes them by severity (e.g. HIGH, MEDIUM).
