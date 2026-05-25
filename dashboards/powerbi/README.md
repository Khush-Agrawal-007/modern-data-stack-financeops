# Power BI Dashboard Assets

This directory contains the specifications, DAX formulas, and instructions required to build the `Vyapar360_FinanceOps_Dashboard.pbix` file.

## Expected File Name
`Vyapar360_FinanceOps_Dashboard.pbix`

*Note: The `.pbix` file is not generated programmatically. It must be created manually in Power BI Desktop following the `powerbi_dashboard_build_guide.md`.*

## Source Tables
The dashboard connects exclusively to the `marts` and `warehouse` schemas in the local PostgreSQL database (`localhost:5434`).
No raw or staging tables are permitted in the Power BI semantic model.

## Refresh Instructions
1. Run the `vyapar360_financeops_pipeline` Airflow DAG.
2. Wait for the `validate_marts` step to succeed.
3. Open Power BI Desktop and click **Refresh** on the Home ribbon.

## Validation
Always cross-reference the numbers on the Power BI dashboard against the raw database output using the queries provided in `sql/dashboard_validation_queries.sql`.
