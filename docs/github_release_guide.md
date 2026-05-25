# GitHub Release and Deployment Guide (Documentation-First Release)

This guide provides step-by-step instructions on how to initialize a Git repository for the **Vyapar360: Modern Data Stack FinanceOps Platform**, stage your files cleanly, commit changes, tag your release, and publish a formal GitHub Release.

> [!NOTE]
> The Power BI dashboard build package is complete. The final .pbix file and dashboard screenshots are intentionally not included in this release and can be built manually using the provided Power BI guide, DAX measures, visual specification, and SQL validation queries.

---

## 1. Local Git Setup (One-Time Setup)

If you haven't already initialized your repository locally, navigate to your project directory and run:

```powershell
# 1. Initialize git
git init

# 2. Set default branch to main
git checkout -b main
```

---

## 2. Verify Ignored Files

Before staging files, check that your `.gitignore` is successfully excluding raw data, environment secrets, and compilation caches:

```powershell
# These commands should output the file path if ignored correctly:
git check-ignore .env
git check-ignore data/raw/Online_Retail.xlsx
git check-ignore logs/
```

---

## 3. Staging and Committing Code Safely

We stage our files in clear, semantic groups to maintain a pristine history.

### Step 3.1: Stage Configuration, Documentation, and Source Files
Stage the core scripts, dbt configurations, Airflow folders, databases, and reports:

```powershell
# Stage root configurations and licenses
git add README.md CHANGELOG.md VERSION LICENSE .gitignore Makefile requirements.txt docker-compose.yml

# Stage database schemas, ingestion scripts, quality validators, and dbt models
git add src/ sql/ dbt/ airflow/ docs/ reports/ dashboards/powerbi/*.md dashboards/screenshots/README.md assets/
```

### Step 3.2: Stage Screenshots and Visual Assets (If Built)
If you have captured dashboard screenshots and saved them to `dashboards/screenshots/`, stage them:

```powershell
git add dashboards/screenshots/*.png
```

### Step 3.3: Stage Power BI File (If Under 90 MB)
If you have manually built the dashboard file and it is under 90MB:

```powershell
git add dashboards/powerbi/Vyapar360_FinanceOps_Dashboard.pbix
```

### Step 3.4: Commit Everything
Once files are successfully staged, execute your portfolio preparation commit:

```powershell
git commit -m "docs: prepare Vyapar360 portfolio case study release"
```

---

## 4. Linking to GitHub and Pushing

1. Create a public repository on your GitHub account named `modern-data-stack-financeops`.
2. Copy the remote URL.
3. Link your local repository to GitHub and push:

```powershell
# Link to remote (replace with your username if different)
git remote add origin https://github.com/Khush-Agrawal-007/modern-data-stack-financeops.git

# Push main branch
git push -u origin main
```

---

## 5. Creating a Release Tag

Tagging acts as a historical snapshot for recruiters and contributors. Create a signed tag representing the stable release `v1.0.0`:

```powershell
# Create tag locally
git tag -a v1.0.0 -m "Vyapar360 FinanceOps Analytics v1.0.0"

# Push tag to GitHub
git push origin v1.0.0
```

---

## 6. Creating a GitHub Release

Once the tag is pushed, publish a formal GitHub Release through the web interface to display your work:

1. Open your repository on GitHub.
2. Click **Releases** on the right sidebar, then click **Draft a new release**.
3. Choose the tag **`v1.0.0`**.
4. Set the **Release Title** to: `Vyapar360 FinanceOps Analytics v1.0.0`
5. Copy and paste the release description below into the markdown text box:

### Release Description Template
```markdown
# Vyapar360 FinanceOps Analytics Platform — Release v1.0.0

A production-grade, end-to-end data engineering and analytics platform built for an enterprise Indian SME business scenario.

This release represents a fully functional Modern Data Stack pipeline containerized in Docker, orchestrated via Airflow, modeled through a dbt star schema, and prepared for comprehensive Power BI dashboard reporting.

The Power BI dashboard build package is complete. The final .pbix file and dashboard screenshots are intentionally not included in this release and can be built manually using the provided Power BI guide, DAX measures, visual specification, and SQL validation queries.

## 🛠️ Tech Stack Included
- **Orchestrator:** Apache Airflow
- **Transformations:** dbt Core (Staging, Star Schema, and Marts)
- **Database:** PostgreSQL (raw, staging, warehouse, and marts schemas)
- **Languages:** Python (Pandas validation), SQL (DML and DDL schemas)
- **BI Layer:** Complete Power BI design specifications, semantic model mappings, and DAX measures.

## 📈 Quality Assurance Matrix
- **Raw-to-Warehouse Grain Match:** 541,909 raw records verified and preserved with 100% integrity into `fact_sales`.
- **Staging-level Assertions:** Strictly checked Customer IDs, cancelled invoices, and invalid unit prices.
- **Automated Validation Alerts:** Programmatically verified monthly ledger totals, customer segment clusters, and operational margins with automated notifications.
```

6. Click **Publish release**. Your documentation-first portfolio is now complete and highly impressive to recruiters!
