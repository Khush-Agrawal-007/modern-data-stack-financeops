import sys
import pandas as pd
from pathlib import Path

# Add project root to python path to allow absolute imports
PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.utils.config import RAW_DATA_FILE, PROFILE_REPORT_FILE
from src.utils.logger import get_logger
from src.quality.source_contract import EXPECTED_COLUMNS

logger = get_logger("validate_source_file")

def generate_report(df, missing_cols, extra_cols):
    logger.info("Generating profiling report...")
    
    total_rows = len(df)
    total_cols = len(df.columns)
    duplicate_rows = df.duplicated().sum()
    
    missing_values = df.isnull().sum()
    missing_cust_id = df['CustomerID'].isnull().sum() if 'CustomerID' in df.columns else 0
    missing_cust_id_pct = (missing_cust_id / total_rows) * 100 if total_rows > 0 else 0
    
    negative_quantity = (df['Quantity'] < 0).sum() if 'Quantity' in df.columns else 0
    invalid_price = (df['UnitPrice'] <= 0).sum() if 'UnitPrice' in df.columns else 0
    
    cancelled_invoices = 0
    if 'InvoiceNo' in df.columns:
        cancelled_invoices = df['InvoiceNo'].astype(str).str.startswith('C').sum()
        
    date_min = df['InvoiceDate'].min() if 'InvoiceDate' in df.columns else "N/A"
    date_max = df['InvoiceDate'].max() if 'InvoiceDate' in df.columns else "N/A"
    
    top_countries = []
    if 'Country' in df.columns:
        top_countries = df['Country'].value_counts().head(10).to_dict()
        
    top_products = []
    if 'StockCode' in df.columns and 'Quantity' in df.columns:
        top_products = df.groupby('StockCode')['Quantity'].sum().nlargest(10).to_dict()

    report_content = f"""# Phase 1 Data Profiling Report

## Dataset Overview
- **File Name:** {RAW_DATA_FILE.name}
- **Shape:** {total_rows} rows, {total_cols} columns

## Column Validation
- **Missing Expected Columns:** {missing_cols if missing_cols else 'None'}
- **Extra Columns:** {extra_cols if extra_cols else 'None'}

## Data Quality Metrics
- **Duplicate Rows:** {duplicate_rows}
- **Date Range:** {date_min} to {date_max}
- **Cancelled Invoices (Starts with 'C'):** {cancelled_invoices}
- **Rows with Negative Quantity:** {negative_quantity}
- **Rows with Zero or Negative UnitPrice:** {invalid_price}

## Missing Value Summary
- **Missing CustomerID:** {missing_cust_id} ({missing_cust_id_pct:.2f}%)

```
{missing_values.to_string()}
```

## Top 10 Countries by Row Count
"""
    for country, count in top_countries.items():
        report_content += f"- {country}: {count}\n"

    report_content += "\n## Top 10 Products by Quantity\n"
    for product, qty in top_products.items():
        report_content += f"- {product}: {qty}\n"
        
    report_content += """
## Initial Observations & Next Steps
- The data contains missing CustomerIDs and cancelled invoices which need to be handled during dbt staging.
- Negative quantities and invalid prices require filtering or adjustment in the pipeline.
- Next Step (Phase 2): Set up PostgreSQL and ingest the raw data.
"""

    PROFILE_REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(PROFILE_REPORT_FILE, 'w') as f:
        f.write(report_content)
        
    logger.info(f"Report saved to {PROFILE_REPORT_FILE}")

def main():
    logger.info("Starting source file validation...")
    
    if not RAW_DATA_FILE.exists():
        logger.error(f"Dataset not found at {RAW_DATA_FILE}. Please place the dataset there.")
        print(f"\\nSTOP: Dataset is missing. Please place the Online_Retail.xlsx file at: {RAW_DATA_FILE}\\n")
        sys.exit(1)
        
    logger.info(f"Loading dataset from {RAW_DATA_FILE}...")
    try:
        df = pd.read_excel(RAW_DATA_FILE)
    except Exception as e:
        logger.error(f"Failed to read dataset: {e}")
        sys.exit(1)
        
    actual_columns = df.columns.tolist()
    missing_cols = [c for c in EXPECTED_COLUMNS if c not in actual_columns]
    extra_cols = [c for c in actual_columns if c not in EXPECTED_COLUMNS]
    
    if missing_cols:
        logger.warning(f"Missing expected columns: {missing_cols}")
        
    generate_report(df, missing_cols, extra_cols)
    logger.info("Validation and profiling completed successfully.")

if __name__ == "__main__":
    main()
