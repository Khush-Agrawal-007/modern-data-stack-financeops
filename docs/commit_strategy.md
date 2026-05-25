# Git Commit Strategy

This document outlines the recommended git commit progression, Conventional Commit naming styles, and hygiene standards for publishing the **Vyapar360: Modern Data Stack FinanceOps Platform** portfolio repository.

---

## 1. Naming Standard: Conventional Commits

We use **Conventional Commits v1.0.0** to communicate the precise intent of every change. Every commit message should be formatted as follows:

```text
<type>(<scope>): <short description>
```

### Supported Types
- `feat`: A new model, pipeline script, DAG task, or feature implementation.
- `chore`: Setting up tools, configuring libraries, or formatting scripts.
- `docs`: Adding or polishing markdown documentation, visual spec guides, or reports.
- `test`: Adding schema tests, Python contract checks, or database validations.
- `refactor`: Restructuring code (e.g., dbt materialization changes) without altering business logic.

---

## 2. Recommended Commit Order

For developers rebuilding or committing this repository step-by-step, follow this sequential progression to maintain a pristine history:

| Group | Commit Message | Files to Include |
| :--- | :--- | :--- |
| **1** | `chore(bootstrap): initialize folder structure, Makefile, and docker-compose` | `Makefile`, `docker-compose.yml`, `requirements.txt`, `.gitignore`, `LICENSE` |
| **2** | `docs(bootstrap): create initial README, project status, and SDLC outline` | `README.md`, `project_status.md`, `docs/sdlc_plan.md` |
| **3** | `feat(profiling): implement Pandas raw data profiling and quality contracts` | `src/ingestion/validate_source_file.py`, `src/quality/source_contract.py`, `reports/phase_1_data_profile.md` |
| **4** | `feat(ingestion): configure PostgreSQL schemas, raw tables, and load scripts` | `sql/create_schemas.sql`, `sql/create_raw_tables.sql`, `src/ingestion/load_raw_data.py`, `src/ingestion/create_database_objects.py` |
| **5** | `test(ingestion): add raw load verification and phase 2 ingestion audit report` | `src/quality/validate_raw_load.py`, `reports/phase_2_raw_ingestion_report.md` |
| **6** | `feat(staging): compile dbt staging configurations and stg_online_retail models` | `dbt/vyapar360_analytics/dbt_project.yml`, `dbt/vyapar360_analytics/models/staging/stg_online_retail.sql`, `dbt/vyapar360_analytics/models/staging/staging_schema.yml` |
| **7** | `test(staging): implement staging model quality validations and staging report` | `src/quality/validate_staging_model.py`, `reports/phase_3_dbt_staging_report.md` |
| **8** | `feat(warehouse): build dimensional star schema (dim_date, dim_customer, dim_product, fact_sales)` | `dbt/vyapar360_analytics/models/warehouse/` models, `src/quality/validate_warehouse_model.py` |
| **9** | `test(warehouse): configure warehouse integrity tests and compile warehouse report` | `reports/phase_4_warehouse_model_report.md` |
| **10** | `feat(marts): model analytical layers and business metrics for Finance and CRM` | `dbt/vyapar360_analytics/models/marts/` models, `src/quality/validate_marts.py` |
| **11** | `test(marts): write marts sanity tests and compile data marts report` | `reports/phase_5_data_marts_report.md` |
| **12** | `feat(airflow): build end-to-end Airflow pipeline DAG and compose scripts` | `airflow/dags/vyapar360_financeops_pipeline_dag.py`, `airflow/README.md`, `reports/phase_6_airflow_orchestration_report.md` |
| **13** | `docs(powerbi): author DAX formulas, visual specs, build guides, and validation SQL` | `dashboards/powerbi/` files, `sql/dashboard_validation_queries.sql`, `reports/phase_7_powerbi_dashboard_report.md` |
| **14** | `docs(polish): compile case studies, interview pitch manuals, and business dictionaries` | `docs/` core guides, `reports/phase_8_portfolio_polish_report.md` |
| **15** | `chore(release): package repository versioning, release guides, and changelogs` | `CHANGELOG.md`, `VERSION`, `docs/commit_strategy.md`, `docs/repository_hygiene_checklist.md`, `docs/github_release_guide.md`, `reports/phase_9_github_release_report.md` |

---

## 3. Critical Hygiene: What NOT to Commit

Strict security controls must be maintained when staging files. **Never** stage or commit the following categories of files:

1. **Environment Secrets (`.env`):** Contains passwords, API keys, and hostnames.
2. **Large Datasets (`data/raw/`):** Raw spreadsheets (`Online_Retail.xlsx`) are ignored by Git. They are too large (>20MB) and belong in dedicated data lakes or external release attachments.
3. **Execution Caches (`__pycache__/`, `.ipynb_checkpoints/`, `target/`):** Python caches, Jupyter logs, and dbt compile folders should stay local.
4. **Temporary Power BI Files (`*.pbitmp`, `*.bak`):** Save only clean `.pbix` documents.

---

## 4. Special Asset Handling Guidelines

### Dashboard Screenshots
- Ensure that all screenshots are in `.png` format.
- Run them through a compressor (like TinyPNG) to ensure they are small (<1MB each) so the repository stays fast and easy to clone.
- Place them inside `dashboards/screenshots/`.

### Power BI `.pbix` Files
- If the final `.pbix` file is under **90 MB**, you can commit it directly using:
  ```bash
  git add dashboards/powerbi/Vyapar360_FinanceOps_Dashboard.pbix
  ```
- If the `.pbix` grows larger than **90 MB**, it is highly recommended to **not** commit it directly to avoid hitting GitHub's warning limits. Instead:
  1. Add `*.pbix` to your `.gitignore`.
  2. Upload the `.pbix` file as a **GitHub Release Asset** during Phase 9 release publishing.
  3. Include a direct download link inside your `dashboards/powerbi/README.md`.
