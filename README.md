# 📊 Vyapar360: Modern Data Stack FinanceOps Platform

**A production-grade, end-to-end data engineering and business intelligence platform built for an enterprise Indian SME scenario.**

[![Project Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)](https://github.com/Khush-Agrawal-007/modern-data-stack-financeops)
[![Tech Stack](https://img.shields.io/badge/Python%20%7C%20Postgres%20%7C%20dbt%20%7C%20Airflow%20%7C%20PowerBI-blue?style=for-the-badge)](https://github.com/Khush-Agrawal-007/modern-data-stack-financeops)

---

## Executive Summary
Built Vyapar360, an end-to-end FinanceOps analytics platform using Python, PostgreSQL, dbt Core, Apache Airflow, Docker, and Power BI. Transformed 541K+ retail transaction records into a validated star-schema warehouse and business marts, enabling revenue tracking, cancellation analysis, GST-style reporting, RFM customer segmentation, product performance insights, and data quality monitoring.

## Business Problem & Indian SME Context
Small and Medium Enterprises (SMEs) often rely heavily on manual Excel extracts, leading to data silos, undetected data quality issues (missing customer IDs, negative prices), and a lack of scalable financial reporting. 
This project adapts a real public retail dataset into an **Indian SME finance-operations analytics case study**, solving the following problems:
- **Finance:** Need for automated monthly revenue, cancellation deductions, and estimated GST calculations.
- **Customers:** Need for RFM (Recency, Frequency, Monetary) segmentation to identify VIPs vs "At Risk" churners.
- **Operations:** Need to flag slow-moving inventory and high-cancellation products dynamically.
- **Data Reliability:** Need a rigorous, automated data quality framework that halts bad data from reaching the dashboard.

*Note: This project uses public retail transaction data adapted as a proxy for an Indian SME. It does not contain real or proprietary client data.*

---

## Why This Is Not a Generic Kaggle Project
Unlike typical Kaggle projects that upload a CSV directly into a BI tool or Jupyter notebook, **Vyapar360 is built like a true production data platform:**
- **Strict Architecture:** Separates Raw, Staging, Warehouse (Star Schema), and Marts layers.
- **Idempotent Pipelines:** Uses MD5 surrogate hashing and `dbt` materializations to ensure pipelines can be re-run safely.
- **Orchestration:** Containerized within Docker and fully orchestrated by an Apache Airflow DAG.
- **Data Contracts:** Python scripts enforce data types and flag anomalies before data even hits the staging layer.
- **Data Quality Alerts:** Bad data doesn't just disappear; it is stored in a `mart_data_quality` table to alert engineers.

---

## End-to-End Architecture & Tech Stack

**Tech Stack:** 
- **Language:** Python (Pandas)
- **Database:** PostgreSQL (Dockerized)
- **Transformation:** dbt (Data Build Tool)
- **Orchestration:** Apache Airflow
- **Visualization:** Microsoft Power BI

```mermaid
graph TD
    raw_excel["Online_Retail.xlsx"] -->|Python Validator & Ingestor| raw_db["PostgreSQL 'raw' Schema"]
    raw_db -->|dbt Staging Models| stg_db["PostgreSQL 'staging' Schema"]
    stg_db -->|dbt Warehouse Models| star_schema["PostgreSQL 'warehouse' (Star Schema)"]
    star_schema -->|dbt Mart Models| marts["PostgreSQL 'marts' (Business Logic)"]
    marts -->|Direct Import| pbi["Power BI Executive Dashboard"]
    
    subgraph Airflow Orchestrator
    direction LR
    A[Validate CSV] --> B[Ingest] --> C[dbt Staging] --> D[dbt Warehouse] --> E[dbt Marts]
    end
```

---

## Pipeline Flow & Data Model
1. **Raw Layer:** Immutable landing zone mirroring the source Excel exactly.
2. **Staging Layer:** Handles type casting, trimming, currency validation flags, cancellation classification, and primary key formatting.
3. **Warehouse Layer (Star Schema):** 
   - `fact_sales` at the order-line grain.
   - `dim_date`, `dim_customer`, `dim_product` with MD5 surrogate keys. Handles "UNKNOWN" fallback records to preserve referential integrity.
4. **Marts Layer:**
   - `mart_finance_monthly`: Monthly CFO ledger.
   - `mart_customer_rfm`: Customer segmentation.
   - `mart_product_performance`: Inventory flags.
   - `mart_daily_sales`: Daily operational trends.
   - `mart_data_quality`: System health alerts.

---

## 📊 Power BI Dashboard Specifications & Screenshots

The Power BI dashboard build package is complete. The final .pbix file and dashboard screenshots are intentionally not included in this release and can be built manually using the provided Power BI guide, DAX measures, visual specification, and SQL validation queries.

### Visual Page Mappings (Available for Local Construction)
- [ ] **Executive Overview** (Layout spec in `dashboards/powerbi/powerbi_visual_spec.md`)
- [ ] **Finance Performance** (Layout spec in `dashboards/powerbi/powerbi_visual_spec.md`)
- [ ] **Customer Intelligence** (Layout spec in `dashboards/powerbi/powerbi_visual_spec.md`)
- [ ] **Product Performance** (Layout spec in `dashboards/powerbi/powerbi_visual_spec.md`)
- [ ] **Daily Sales Trend** (Layout spec in `dashboards/powerbi/powerbi_visual_spec.md`)
- [ ] **Data Quality Monitor** (Layout spec in `dashboards/powerbi/powerbi_visual_spec.md`)

---

## How to Run Locally

### Prerequisites
- Docker Desktop
- Python 3.8+
- dbt Core & dbt-postgres

### Setup Commands
1. Clone the repository.
2. Ensure you have the `Online_Retail.xlsx` file inside the `data/raw/` directory.
3. Start the Airflow and PostgreSQL Docker containers:
   ```bash
   make airflow-up
   ```
4. Access the Airflow UI at `http://localhost:8081` (Username/Password: `admin`).
5. Trigger the `vyapar360_financeops_pipeline` DAG to execute the entire end-to-end data flow automatically.

---

## Validation Reports
This project follows a strict SDLC with phase-gated validation reports:
- `reports/phase_1_data_profile.md`
- `reports/phase_2_raw_ingestion_report.md`
- `reports/phase_3_dbt_staging_report.md`
- `reports/phase_4_warehouse_model_report.md`
- `reports/phase_5_data_marts_report.md`
- `reports/phase_6_airflow_orchestration_report.md`
- `reports/phase_7_powerbi_dashboard_report.md`

---

## Role-wise Skill Mapping

| Role | Project Components | Skills Shown |
| :--- | :--- | :--- |
| **Data Analyst** | KPI Definitions, Dashboard Spec, SQL Queries | Data modeling, business translation, DAX logic, metric definition |
| **Data Engineer** | Python Ingestion, Postgres Schema, Airflow DAG | Containerization, orchestration, ETL pipelines, database design |
| **Analytics Engineer** | dbt staging, warehouse, and marts models | Idempotent modeling, star schema design, surrogate keys, data testing |
| **BI Analyst** | Power BI Data Model, Visual Specifications | Dashboard UI/UX, storytelling, dimensional reporting |

---

## 🚀 GitHub Release & Repository Hygiene
- **Version:** `v1.0.0` (Stable Portfolio Release)
- **Project Status:** **MVP Portfolio-Ready** (100% complete data pipeline, Airflow orchestrator, dbt star schema, and comprehensive Power BI specifications)
- **Release Notes:** Review [CHANGELOG.md](CHANGELOG.md) for detailed release highlights.
- **Exclusion Policy:** Local configurations (`.env`) and raw database sheets (`Online_Retail.xlsx`) are strictly gitignored to preserve top-tier security and repository performance. Download the dataset externally if running local replication.
- **Ethics & Dataset Disclaimer:** This project uses public retail transaction data adapted as a proxy for an Indian SME. It contains no real, proprietary, or client-sensitive data.

---

## Future Scope
- Transition Raw Landing Zone to AWS S3.
- Upgrade PostgreSQL Warehouse to Databricks Delta Lake.
- Implement Great Expectations for deeper source validation.
- Add GitHub Actions CI/CD for dbt model testing on Pull Requests.
- Configure automated Power BI semantic model refreshes.

---

**Author:** Khush Agrawal
