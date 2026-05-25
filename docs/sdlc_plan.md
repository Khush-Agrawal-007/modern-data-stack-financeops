# SDLC Plan

## Phase 1: Requirements & Data Profiling
- Extracted business requirements for CFO, Marketing, and Operations.
- Developed `source_contract.py` to assert raw Excel data against expected schemas.
- Generated `reports/phase_1_data_profile.md`.

## Phase 2: Python Ingestion Engine
- Built a Dockerized PostgreSQL environment.
- Developed `load_raw_data.py` to securely copy `Online_Retail.xlsx` into `raw.raw_online_retail`.
- Assessed ingest health via `validate_raw_load.py`.

## Phase 3: dbt Staging
- Configured `dbt Core` with `dbt-postgres`.
- Built `stg_online_retail` to standardize column names, handle negative quantities, and identify cancellations.

## Phase 4: Warehouse Modelling
- Designed a strict Kimball Star Schema.
- Built `dim_customer`, `dim_product`, and `dim_date` using MD5 surrogate hashing to protect against missing source IDs.
- Built `fact_sales` to record every transactional order line.

## Phase 5: Business Data Marts
- Aggregated the star schema into business-ready views:
  - `mart_finance_monthly`, `mart_customer_rfm`, `mart_product_performance`, `mart_daily_sales`, `mart_data_quality`.
- Ran 16 dbt generic tests (uniqueness, not-null) to ensure data integrity.

## Phase 6: Orchestration
- Containerized Apache Airflow.
- Built the `vyapar360_financeops_pipeline` DAG to execute all Python, dbt, and validation scripts sequentially.

## Phase 7: Power BI Dashboard
- Designed a 6-page interactive dashboard package connecting directly to the PostgreSQL marts layer.
- Authored DAX measures and manual validation SQL queries.

## Phase 8: Portfolio Polish
- Refined architecture documentation, business case, and interview preparation guides.
- Published as a recruiter-ready GitHub repository.
