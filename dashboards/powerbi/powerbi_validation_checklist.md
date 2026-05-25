# Power BI Dashboard Validation Checklist

Use this checklist to ensure the manually built Power BI Dashboard (`.pbix`) is production-ready before signing off on Phase 7.

## Data Connectivity
- [ ] Power BI successfully connects to PostgreSQL (`localhost:5434`).
- [ ] No direct connections to `raw` or `staging` schemas exist.
- [ ] All 5 primary `marts` tables are loaded.

## Data Model & Relationships
- [ ] `mart_daily_sales` -> `dim_date` relationship is active.
- [ ] `mart_product_performance` -> `dim_product` relationship is active.
- [ ] `mart_customer_rfm` -> `dim_customer` relationship is active.
- [ ] Surrogate hash keys are hidden in Report View.
- [ ] All revenue and monetary fields are formatted as Currency (`₹`).

## DAX Implementation
- [ ] `_Measures` table is created.
- [ ] All measures defined in `powerbi_dax_measures.md` are implemented.
- [ ] No implicit measures (auto-sum) are used for complex KPIs.

## Visual & Page Requirements
- [ ] **Page 1: Executive Overview** is complete with KPI cards and insight box.
- [ ] **Page 2: Finance Performance** is complete with MoM trends.
- [ ] **Page 3: Customer Intelligence** is complete with RFM segmentation.
- [ ] **Page 4: Product Performance** is complete with high cancellation flags.
- [ ] **Page 5: Daily Sales Trend** is complete with rolling averages.
- [ ] **Page 6: Data Quality Monitor** is complete with severity alerts.
- [ ] All visuals have clear, business-friendly titles.
- [ ] All pages contain an explanatory Insight Text Box.
- [ ] Slicers (e.g., Financial Year, Month) filter visuals correctly.

## Data Integrity Check (vs. SQL)
*(Run `sql/dashboard_validation_queries.sql` in PGAdmin to verify)*
- [ ] `Total Valid Sales Revenue` matches SQL output exactly.
- [ ] `Estimated GST` matches SQL output exactly.
- [ ] `Cancellation Rate %` matches SQL output exactly.
- [ ] Top Product by Revenue matches SQL output exactly.
- [ ] Data Quality High Severity Count matches SQL output exactly.

## Final Output
- [ ] File saved as `dashboards/powerbi/Vyapar360_FinanceOps_Dashboard.pbix`.
- [ ] Required screenshots captured and saved to `dashboards/screenshots/`.
