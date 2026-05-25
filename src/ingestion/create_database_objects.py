import sys
from pathlib import Path
from sqlalchemy import text

# Add project root to python path to allow absolute imports
PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.utils.logger import get_logger
from src.utils.db_connection import get_engine

logger = get_logger("create_database_objects")

def execute_sql_file(engine, file_path):
    if not file_path.exists():
        logger.error(f"SQL file not found: {file_path}")
        return False
        
    with open(file_path, 'r') as f:
        sql = f.read()
        
    try:
        with engine.begin() as conn:
            conn.execute(text(sql))
        logger.info(f"Executed {file_path.name} successfully.")
        return True
    except Exception as e:
        logger.error(f"Failed to execute {file_path.name}: {e}")
        return False

def main():
    logger.info("Creating database schemas and tables...")
    engine = get_engine()
    
    sql_dir = PROJECT_ROOT / "sql"
    schemas_file = sql_dir / "create_schemas.sql"
    tables_file = sql_dir / "create_raw_tables.sql"
    
    if not execute_sql_file(engine, schemas_file):
        sys.exit(1)
        
    if not execute_sql_file(engine, tables_file):
        sys.exit(1)
        
    logger.info("Database objects created successfully.")

if __name__ == "__main__":
    main()
