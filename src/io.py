"""I/O utilities for loading and saving data."""
import pandas as pd

from .config import PROCESSED_DIR, TABLE_DIR, ensure_dirs


def load_raw_data(path):
    """Read Excel file into a pandas DataFrame."""
    return pd.read_excel(path, engine="openpyxl")


def save_processed(df, filename):
    """Save DataFrame to data/processed/ as CSV."""
    ensure_dirs()
    out_path = PROCESSED_DIR / filename
    df.to_csv(out_path, index=False)


def save_table(df, filename):
    """Save DataFrame to reports/tables/ as CSV."""
    ensure_dirs()
    out_path = TABLE_DIR / filename
    df.to_csv(out_path, index=False)
