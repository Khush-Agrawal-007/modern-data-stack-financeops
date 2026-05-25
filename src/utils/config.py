import os
from pathlib import Path

# Project root is two levels up from this file (src/utils/config.py)
PROJECT_ROOT = Path(__file__).parent.parent.parent

# Paths
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
REPORTS_DIR = PROJECT_ROOT / "reports"

# Dataset
RAW_DATA_FILE = RAW_DATA_DIR / "Online_Retail.xlsx"
PROFILE_REPORT_FILE = REPORTS_DIR / "phase_1_data_profile.md"
