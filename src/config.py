"""Project path configuration. All paths are relative to project root."""
from pathlib import Path

# Data paths
RAW_XLSX = Path("data/raw/online_retail.xlsx")
PROCESSED_DIR = Path("data/processed")
FIG_DIR = Path("reports/figures")
TABLE_DIR = Path("reports/tables")


def ensure_dirs():
    """Create required directories if they do not exist."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
