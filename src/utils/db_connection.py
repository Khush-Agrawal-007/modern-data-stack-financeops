import os
import sys
from dotenv import load_dotenv
from sqlalchemy import create_engine
from pathlib import Path

# Add project root to python path to allow absolute imports
PROJECT_ROOT = Path(__file__).parent.parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.utils.logger import get_logger

logger = get_logger("db_connection")

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")

def get_engine():
    try:
        user = os.getenv("POSTGRES_USER", "vyapar_admin")
        password = os.getenv("POSTGRES_PASSWORD", "change_me")
        host = os.getenv("POSTGRES_HOST", "localhost")
        port = os.getenv("POSTGRES_PORT", "5432")
        db = os.getenv("POSTGRES_DB", "vyapar360")
        
        db_url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}"
        engine = create_engine(db_url)
        # Test connection
        with engine.connect() as conn:
            pass
        return engine
    except Exception as e:
        logger.error(f"Failed to connect to PostgreSQL: {e}")
        sys.exit(1)
