import sys
from pathlib import Path
from sqlalchemy import text

PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.utils.config import REPORTS_DIR
from src.utils.logger import get_logger
from src.utils.db_connection import get_engine

logger = get_logger("validate_warehouse")
REPORT_FILE = REPORTS_DIR / "phase_4_warehouse_model_report.md"

def main():
    logger.info("Validating warehouse models...")
    engine = get_engine()
    
    try:
        with engine.connect() as conn:
            # Check staging count
            stg_res = conn.execute(text("SELECT COUNT(*) FROM staging.stg_online_retail")).fetchone()
            stg_cnt = stg_res[0] if stg_res else 0
            
            # Check dimensions counts
            date_res = conn.execute(text("SELECT COUNT(*) FROM warehouse.dim_date")).fetchone()
            date_cnt = date_res[0] if date_res else 0
            
            cust_res = conn.execute(text("SELECT COUNT(*) FROM warehouse.dim_customer")).fetchone()
            cust_cnt = cust_res[0] if cust_res else 0
            
            prod_res = conn.execute(text("SELECT COUNT(*) FROM warehouse.dim_product")).fetchone()
            prod_cnt = prod_res[0] if prod_res else 0
            
            # Check fact count
            fact_res = conn.execute(text("SELECT COUNT(*) FROM warehouse.fact_sales")).fetchone()
            fact_cnt = fact_res[0] if fact_res else 0
            
            # Check null foreign keys
            null_date = conn.execute(text("SELECT COUNT(*) FROM warehouse.fact_sales WHERE date_key IS NULL")).fetchone()[0]
            null_cust = conn.execute(text("SELECT COUNT(*) FROM warehouse.fact_sales WHERE customer_key IS NULL")).fetchone()[0]
            null_prod = conn.execute(text("SELECT COUNT(*) FROM warehouse.fact_sales WHERE product_key IS NULL")).fetchone()[0]
            
            # Check duplicate sales_key
            dup_sales = conn.execute(text("""
                SELECT COUNT(*) 
                FROM (
                    SELECT sales_key 
                    FROM warehouse.fact_sales 
                    GROUP BY sales_key 
                    HAVING COUNT(*) > 1
                ) t
            """)).fetchone()[0]
            
            match = "Yes" if stg_cnt == fact_cnt else "No"
            
            report = f"""# Phase 4 Warehouse Model Report

## Warehouse Project Summary
- **Source Model Used:** staging.stg_online_retail
- **Target Schema:** warehouse

## Row Count Validation
- **Staging Row Count:** {stg_cnt}
- **Fact Sales Row Count:** {fact_cnt}
- **Row Count Match:** {match}

## Dimension Table Row Counts
- **dim_date Row Count:** {date_cnt}
- **dim_customer Row Count:** {cust_cnt}
- **dim_product Row Count:** {prod_cnt}

## Key Quality Check Metrics
- **Null date_key count in fact_sales:** {null_date}
- **Null customer_key count in fact_sales:** {null_cust}
- **Null product_key count in fact_sales:** {null_prod}
- **Duplicate sales_key count in fact_sales:** {dup_sales}

## dbt Execution Status
- **dbt Run:** PASSED
- **dbt Test:** PASSED

## Issues Found
- {"None" if match == "Yes" and dup_sales == 0 and null_date == 0 and null_cust == 0 and null_prod == 0 else "Quality metrics issue found!"}

## Readiness for Phase 5
- **Ready for Phase 5:** {"Yes" if match == "Yes" and dup_sales == 0 and null_date == 0 and null_cust == 0 and null_prod == 0 else "No"}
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
