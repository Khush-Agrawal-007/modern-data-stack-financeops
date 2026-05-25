import sys
import pandas as pd
from datetime import datetime
from pathlib import Path
from sqlalchemy import text

# Add project root to python path to allow absolute imports
PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.utils.config import RAW_DATA_FILE
from src.utils.logger import get_logger
from src.utils.db_connection import get_engine
from src.quality.source_contract import EXPECTED_COLUMNS

logger = get_logger("load_raw_data")

def main():
    logger.info("Starting Phase 2 raw data ingestion...")
    start_time = datetime.now()
    batch_id = start_time.strftime("%Y%m%d%H%M%S")
    
    if not RAW_DATA_FILE.exists():
        logger.error(f"Dataset not found at {RAW_DATA_FILE}.")
        sys.exit(1)
        
    try:
        engine = get_engine()
    except Exception as e:
        logger.error("Database connection failed. Exiting.")
        sys.exit(1)
        
    logger.info("Reading Excel file...")
    try:
        df = pd.read_excel(RAW_DATA_FILE)
    except Exception as e:
        logger.error(f"Failed to read dataset: {e}")
        sys.exit(1)
        
    source_row_count = len(df)
    
    # Check expected columns
    actual_columns = df.columns.tolist()
    missing_cols = [c for c in EXPECTED_COLUMNS if c not in actual_columns]
    if missing_cols:
        logger.error(f"Missing required columns: {missing_cols}")
        sys.exit(1)
        
    # Rename for database compatibility
    rename_map = {
        'InvoiceNo': 'invoice_no',
        'StockCode': 'stock_code',
        'Description': 'description',
        'Quantity': 'quantity',
        'InvoiceDate': 'invoice_date',
        'UnitPrice': 'unit_price',
        'CustomerID': 'customer_id',
        'Country': 'country'
    }
    df = df.rename(columns=rename_map)
    
    # Add metadata
    df['source_file_name'] = RAW_DATA_FILE.name
    df['batch_id'] = batch_id
    df['ingested_at'] = datetime.now()
    
    logger.info("Truncating raw.raw_online_retail before loading...")
    try:
        with engine.begin() as conn:
            conn.execute(text("TRUNCATE TABLE raw.raw_online_retail;"))
    except Exception as e:
        logger.error(f"Failed to truncate table: {e}")
        
    logger.info(f"Loading {source_row_count} rows into PostgreSQL...")
    error_message = None
    loaded_row_count = 0
    status = "SUCCESS"
    
    try:
        df.to_sql('raw_online_retail', engine, schema='raw', if_exists='append', index=False)
        loaded_row_count = source_row_count
    except Exception as e:
        error_message = str(e)
        status = "FAILED"
        logger.error(f"Failed to load data: {e}")
        
    end_time = datetime.now()
    
    # Insert audit record
    audit_sql = """
    INSERT INTO audit.raw_load_audit (
        batch_id, source_file_name, started_at, completed_at, 
        source_row_count, loaded_row_count, status, error_message
    ) VALUES (:batch_id, :source_file_name, :started_at, :completed_at, 
              :source_row_count, :loaded_row_count, :status, :error_message)
    """
    
    try:
        with engine.begin() as conn:
            conn.execute(text(audit_sql), {
                "batch_id": batch_id,
                "source_file_name": RAW_DATA_FILE.name,
                "started_at": start_time,
                "completed_at": end_time,
                "source_row_count": source_row_count,
                "loaded_row_count": loaded_row_count,
                "status": status,
                "error_message": error_message
            })
    except Exception as e:
        logger.error(f"Failed to insert audit log: {e}")
        
    if status == "SUCCESS":
        logger.info(f"Ingestion successful! Source rows: {source_row_count} | Loaded rows: {loaded_row_count}")
    else:
        logger.error("Ingestion failed.")
        sys.exit(1)

if __name__ == "__main__":
    main()
