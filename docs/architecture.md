# System Architecture

## Architecture Flow
The Vyapar360 platform implements a modern, modular, medallion-style data stack on a PostgreSQL base. The layers are split into distinct database schemas to guarantee separation of concerns and rigorous quality boundaries:

```mermaid
graph TD
    xlsx["Online_Retail.xlsx (Raw Source)"] -->|Python Ingestion Engine| raw["PostgreSQL 'raw' Schema (raw_online_retail)"]
    raw -->|dbt Staging Models| stg["PostgreSQL 'staging' Schema (stg_online_retail)"]
    stg -->|dim_date.sql| dim_date["warehouse.dim_date"]
    stg -->|dim_customer.sql| dim_cust["warehouse.dim_customer"]
    stg -->|dim_product.sql| dim_prod["warehouse.dim_product"]
    stg & dim_date & dim_cust & dim_prod -->|fact_sales.sql| fact["warehouse.fact_sales (Star Schema)"]
    fact -->|Marts Models| marts["PostgreSQL 'marts' Schema (finance, RFM, products, daily, DQ)"]
    marts -->|DirectQuery/Import| pbi["Power BI Dashboard"]
```

## System Layers Explained

### 1. Ingestion Layer (Python + Pandas)
- **Source**: Raw SME transaction spreadsheet (`Online_Retail.xlsx`).
- **Engine**: A custom Python engine that validates schemas, assigns explicit batch IDs, and loads data into Postgres.
- **Why it exists**: To act as a gatekeeper, ensuring the database only receives structurally sound data.

### 2. Raw Schema (`raw.raw_online_retail`)
- **Purpose**: A strict, unedited landing zone for immutable source files. Serves as our "single source of truth." If transformations go wrong, we can always rebuild from here.

### 3. Staging Schema (`staging.stg_online_retail`)
- **Tool**: dbt
- **Purpose**: The primary transformation layer. Handles type casting, string trimming, basic calculations (like identifying cancellations), and standardizing column names.

### 4. Warehouse Schema (Kimball Star Schema)
- **Tool**: dbt
- **Models**: `dim_date`, `dim_customer`, `dim_product`, `fact_sales`
- **Purpose**: Modeled at the grain of a single transaction order line. Generates business-independent surrogate hash keys using MD5 and guarantees referential integrity through foreign key mapping and "UNKNOWN" fallback rows.

### 5. Marts Schema (Aggregated Business Logic)
- **Tool**: dbt
- **Models**: `mart_finance_monthly`, `mart_customer_rfm`, `mart_product_performance`, `mart_daily_sales`, `mart_data_quality`
- **Purpose**: Department-specific analytical tables. By pre-aggregating data here, the BI tool doesn't have to perform heavy computations.

### 6. Visualization Layer (Power BI)
- **Tool**: Microsoft Power BI
- **Purpose**: Connects directly to the `marts` schema to provide interactive executive dashboards and visual insights.

---

## Orchestration Flow
- **Tool**: Apache Airflow
- **Process**: The entire pipeline is orchestrated by the `vyapar360_financeops_pipeline` DAG. It runs Python scripts, triggers dbt commands, and runs data quality tests sequentially. If a step fails, the pipeline halts, preventing bad data from reaching the dashboard.
