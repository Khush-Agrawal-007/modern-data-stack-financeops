import sys
from pathlib import Path
from sqlalchemy import text

# Add project root to python path to allow absolute imports
PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.utils.config import REPORTS_DIR
from src.utils.logger import get_logger
from src.utils.db_connection import get_engine

logger = get_logger("validate_raw_load")
REPORT_FILE = REPORTS_DIR / "phase_2_raw_ingestion_report.md"

def main():
    logger.info("Validating raw data load...")
    engine = get_engine()
    
    try:
        with engine.connect() as conn:
            # Check row count
            result = conn.execute(text("SELECT COUNT(*) FROM raw.raw_online_retail")).fetchone()
            loaded_row_count = result[0] if result else 0
            
            # Check latest audit
            audit_result = conn.execute(text("""
                SELECT batch_id, source_file_name, source_row_count, loaded_row_count, status, completed_at
                FROM audit.raw_load_audit
                ORDER BY load_id DESC LIMIT 1
            """)).fetchone()
            
            if not audit_result:
                logger.error("No audit records found.")
                sys.exit(1)
                
            batch_id, file_name, src_cnt, tgt_cnt, status, completed_at = audit_result
            
            match = "Yes" if src_cnt == loaded_row_count else "No"
            
            report = f"""# Phase 2 Raw Ingestion Report

## Database Details
- **Database Name:** vyapar360
- **Raw Table Name:** raw.raw_online_retail

## Ingestion Summary
- **Source File Name:** {file_name}
- **Source Row Count:** {src_cnt}
- **Loaded Row Count:** {loaded_row_count}
- **Row Count Match:** {match}

## Audit Information
- **Latest Batch ID:** {batch_id}
- **Ingestion Timestamp:** {completed_at}
- **Audit Status:** {status}

## Issues Found
- {"None" if match == "Yes" else "Row counts do not match!"}

## Readiness for Phase 3
- **Ready for Phase 3:** {"Yes" if match == "Yes" and status == "SUCCESS" else "No"}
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
