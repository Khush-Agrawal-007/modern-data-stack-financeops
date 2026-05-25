# Changelog

All notable changes to the **Vyapar360: Modern Data Stack FinanceOps Platform** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-05-25

### Added
- **Phase 0 — Project Bootstrap**: Created high-quality folder structures, `Makefile`, `docker-compose.yml`, core requirements, and initial project configuration.
- **Phase 1 — Dataset Setup and Validation**: Built custom Pandas profiling scripts and data contract validator for checking source columns, duplicates, dates, cancelled orders, and negative unit prices.
- **Phase 2 — PostgreSQL Raw Ingestion**: Configured isolated Dockerized PostgreSQL container, defined landing schema (`raw`), raw tables, audit ledger schemas, and set up robust Python data loaders.
- **Phase 3 — dbt Staging Layer**: Created dbt project, defined schemas and staging models (`stg_online_retail`), and configured staging-level assertions and tests.
- **Phase 4 — Warehouse Modelling (Star Schema)**: Implemented dimensional data warehouse starring dimensional tables (`dim_date`, `dim_customer`, `dim_product`) and transaction fact table (`fact_sales`) joined by MD5 surrogate keys.
- **Phase 5 — Data Marts**: Built analytics marts including `mart_finance_monthly` (CFO ledger), `mart_customer_rfm` (segmentation), `mart_product_performance` (inventory), `mart_daily_sales` (operational trends), and `mart_data_quality` (alerts log).
- **Phase 6 — Airflow Orchestration**: Engineered end-to-end Airflow DAG (`vyapar360_financeops_pipeline`) containerized in Docker to automate data validation, loading, staging, warehouse compiling, marts creation, and post-load quality alerts.
- **Phase 7 — Power BI Dashboard Package**: Created a professional visualization package including DAX metric codes, semantic models, build guides, and visual specifications.
- **Phase 8 — Portfolio Documentation Polish**: Authored recruiter-oriented business cases, architecture mappings, interactive data dictionaries, interview preparation manuals, and detailed phase-gated execution reports.
- **Phase 9 — GitHub Commit Strategy & Release Packaging**: Structured version control guidelines, Conventional Commit strategies, release checklists, and changelogs for the initial release package.

### Changed
- Refactored `README.md` to display a highly polished, recruiter-ready design matching the new `modern-data-stack-financeops` repo.

### Security
- Verified that all environment secrets (`.env`), raw Excel database sheets, Python cache files, and system logs are strictly ignored and safely excluded from Git version control.
