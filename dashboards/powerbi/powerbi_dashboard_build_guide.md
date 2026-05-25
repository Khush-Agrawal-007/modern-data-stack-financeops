# Power BI Dashboard Build Guide

This document outlines the exact manual steps required to build the `Vyapar360_FinanceOps_Dashboard.pbix` file. Since Power BI Desktop files cannot be reliably generated via code, a human analyst must perform these steps.

## Prerequisites
1. Ensure Docker Desktop is running.
2. Ensure the Vyapar360 pipeline has run successfully (Phase 6 Airflow DAG).
3. Ensure PostgreSQL is accessible on `localhost:5434`.
4. Install Power BI Desktop (Windows).

---

## Step-by-Step Instructions

### Step 1: Connect to PostgreSQL
1. Open Power BI Desktop.
2. Click **Get Data** -> **More...** -> Search for **PostgreSQL database**.
3. Enter the following connection details:
   - **Server:** `localhost:5434`
   - **Database:** `vyapar360`
4. When prompted for credentials, use:
   - **Username:** `vyapar_admin`
   - **Password:** `change_me`
   - *(Ignore encryption warnings for local development)*

### Step 2: Load the Marts
1. In the Navigator window, expand the `marts` schema.
2. Check the boxes for the following tables:
   - `mart_finance_monthly`
   - `mart_customer_rfm`
   - `mart_product_performance`
   - `mart_daily_sales`
   - `mart_data_quality`
3. Expand the `warehouse` schema and select (optional for drill-down):
   - `dim_date`
   - `dim_customer`
   - `dim_product`
4. Click **Load** (or **Transform Data** if you wish to inspect types).

### Step 3: Build the Data Model
1. Navigate to the **Model View** (third icon on the left).
2. Follow the instructions in `powerbi_data_model_spec.md` to:
   - Create the necessary Many-to-One relationships.
   - Hide technical surrogate keys (`customer_hash_key`, `product_hash_key`).
   - Format revenue columns as `₹` (Currency).

### Step 4: Create DAX Measures
1. Go to **Report View**.
2. Click **Enter Data** in the Home ribbon. Name the new table `_Measures` and click Load. (This creates a dedicated folder for your metrics).
3. Right-click `_Measures` and create all the New Measures defined in `powerbi_dax_measures.md`.

### Step 5: Design Dashboard Pages
1. Build the 6 pages exactly as defined in `powerbi_visual_spec.md`:
   - Page 1: Executive Overview
   - Page 2: Finance Performance
   - Page 3: Customer Intelligence
   - Page 4: Product Performance
   - Page 5: Daily Sales Trend
   - Page 6: Data Quality Monitor
2. Apply consistent branding (use clean colors, avoid 3D charts, add business titles).
3. Add the insight text boxes to provide context to business users.

### Step 6: Validate Numbers
1. Before saving, open PGAdmin or a PostgreSQL client.
2. Run the queries provided in `sql/dashboard_validation_queries.sql`.
3. Verify that the KPI cards on Page 1 match the exact numbers returned by the SQL queries.

### Step 7: Save and Export
1. Save the file as: `dashboards/powerbi/Vyapar360_FinanceOps_Dashboard.pbix`
2. Take a screenshot of every page and the model view.
3. Save the screenshots in the `dashboards/screenshots/` directory, following the checklist in `dashboards/screenshots/README.md`.
