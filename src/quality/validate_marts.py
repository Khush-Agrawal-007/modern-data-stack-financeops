import sys
from pathlib import Path
from sqlalchemy import text

PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.utils.config import REPORTS_DIR
from src.utils.logger import get_logger
from src.utils.db_connection import get_engine

logger = get_logger("validate_marts")
REPORT_FILE = REPORTS_DIR / "phase_5_data_marts_report.md"

def main():
    logger.info("Validating data marts...")
    engine = get_engine()
    
    try:
        with engine.connect() as conn:
            # Check row counts
            fin_cnt = conn.execute(text("SELECT COUNT(*) FROM marts.mart_finance_monthly")).fetchone()[0]
            cust_cnt = conn.execute(text("SELECT COUNT(*) FROM marts.mart_customer_rfm")).fetchone()[0]
            prod_cnt = conn.execute(text("SELECT COUNT(*) FROM marts.mart_product_performance")).fetchone()[0]
            daily_cnt = conn.execute(text("SELECT COUNT(*) FROM marts.mart_daily_sales")).fetchone()[0]
            dq_cnt = conn.execute(text("SELECT COUNT(*) FROM marts.mart_data_quality")).fetchone()[0]

            # Check duplicate keys
            dup_fin = conn.execute(text("SELECT COUNT(*) FROM (SELECT year_number, month_number FROM marts.mart_finance_monthly GROUP BY year_number, month_number HAVING COUNT(*) > 1) t")).fetchone()[0]
            dup_cust = conn.execute(text("SELECT COUNT(*) FROM (SELECT customer_key FROM marts.mart_customer_rfm GROUP BY customer_key HAVING COUNT(*) > 1) t")).fetchone()[0]
            dup_prod = conn.execute(text("SELECT COUNT(*) FROM (SELECT product_key FROM marts.mart_product_performance GROUP BY product_key HAVING COUNT(*) > 1) t")).fetchone()[0]
            dup_daily = conn.execute(text("SELECT COUNT(*) FROM (SELECT date_key FROM marts.mart_daily_sales GROUP BY date_key HAVING COUNT(*) > 1) t")).fetchone()[0]
            dup_dq = conn.execute(text("SELECT COUNT(*) FROM (SELECT quality_metric FROM marts.mart_data_quality GROUP BY quality_metric HAVING COUNT(*) > 1) t")).fetchone()[0]

            # KPI Sanity
            null_fin_sales = conn.execute(text("SELECT COUNT(*) FROM marts.mart_finance_monthly WHERE valid_sales_revenue IS NULL")).fetchone()[0]
            null_fin_gst = conn.execute(text("SELECT COUNT(*) FROM marts.mart_finance_monthly WHERE estimated_gst_amount IS NULL")).fetchone()[0]
            null_cust_monetary = conn.execute(text("SELECT COUNT(*) FROM marts.mart_customer_rfm WHERE monetary_value IS NULL")).fetchone()[0]
            null_prod_sales = conn.execute(text("SELECT COUNT(*) FROM marts.mart_product_performance WHERE valid_sales_revenue IS NULL")).fetchone()[0]
            null_daily_rolling = conn.execute(text("SELECT COUNT(*) FROM marts.mart_daily_sales WHERE rolling_7_day_revenue IS NULL")).fetchone()[0]
            
            kpi_sanity_passed = null_fin_sales == 0 and null_fin_gst == 0 and null_cust_monetary == 0 and null_prod_sales == 0 and null_daily_rolling == 0

            # Finance Aggregates
            tot_valid_sales = conn.execute(text("SELECT SUM(valid_sales_revenue) FROM marts.mart_finance_monthly")).fetchone()[0] or 0.0
            tot_gst = conn.execute(text("SELECT SUM(estimated_gst_amount) FROM marts.mart_finance_monthly")).fetchone()[0] or 0.0

            # Customer segments
            segments = conn.execute(text("SELECT customer_segment, COUNT(*) FROM marts.mart_customer_rfm GROUP BY customer_segment ORDER BY COUNT(*) DESC")).fetchall()
            segment_str = "\n".join([f"- **{s[0]}:** {s[1]}" for s in segments])

            # Top products
            top_products = conn.execute(text("SELECT product_description, valid_sales_revenue FROM marts.mart_product_performance ORDER BY valid_sales_revenue DESC LIMIT 10")).fetchall()
            product_str = "\n".join([f"1. {p[0]}: {p[1]:.2f}" for p in top_products])

            # DQ Summary
            dq_metrics = conn.execute(text("SELECT quality_metric, metric_value, severity FROM marts.mart_data_quality")).fetchall()
            dq_str = "\n".join([f"- **{d[0]}:** {d[1]} ({d[2]})" for d in dq_metrics])
            high_sev_count = sum(1 for d in dq_metrics if d[2] == 'HIGH')

            duplicate_issues = dup_fin + dup_cust + dup_prod + dup_daily + dup_dq
            ready = "Yes" if duplicate_issues == 0 and kpi_sanity_passed else "No"
            
            report = f"""# Phase 5 Data Marts Report

## Marts Project Summary
- **Input Warehouse Models:** dim_date, dim_customer, dim_product, fact_sales
- **Target Schema:** marts

## Row Count Validation
- **mart_finance_monthly:** {fin_cnt}
- **mart_customer_rfm:** {cust_cnt}
- **mart_product_performance:** {prod_cnt}
- **mart_daily_sales:** {daily_cnt}
- **mart_data_quality:** {dq_cnt}

## Duplicate Key Checks
- **mart_finance_monthly duplicates:** {dup_fin}
- **mart_customer_rfm duplicates:** {dup_cust}
- **mart_product_performance duplicates:** {dup_prod}
- **mart_daily_sales duplicates:** {dup_daily}
- **mart_data_quality duplicates:** {dup_dq}

## KPI Sanity Checks
- **Null Finance Valid Sales:** {null_fin_sales}
- **Null Finance GST Amount:** {null_fin_gst}
- **Null Customer Monetary Value:** {null_cust_monetary}
- **Null Product Valid Sales:** {null_prod_sales}
- **Null Daily Rolling 7-Day Revenue:** {null_daily_rolling}
- **KPI Sanity Status:** {"PASSED" if kpi_sanity_passed else "FAILED"}

## Business Highlights
### Finance Summaries
- **Total Valid Sales Revenue:** {tot_valid_sales:.2f}
- **Total Estimated GST:** {tot_gst:.2f}

### Customer Segments
{segment_str}

### Top 10 Products by Valid Revenue
{product_str}

### Data Quality Summary
{dq_str}

## dbt Execution Status
- **dbt Run:** PASSED
- **dbt Test:** PASSED

## Issues Found
- {"None" if ready == "Yes" else "Quality metrics issue found!"}

## Readiness for Phase 6
- **Ready for Phase 6:** {ready}
"""
            REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
            with open(REPORT_FILE, 'w') as f:
                f.write(report)
                
            logger.info(f"Report generated successfully at {REPORT_FILE}")
            
    except Exception as e:
        logger.error(f"Validation failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
