"""Data cleaning for Online Retail dataset."""
import pandas as pd


def clean_retail_df(df):
    """
    Clean the retail DataFrame:
    - Standardize column names (strip spaces)
    - Parse InvoiceDate to datetime
    - Remove canceled invoices (InvoiceNo starting with 'C')
    - Remove rows with Quantity <= 0 or UnitPrice <= 0
    - Drop rows with missing CustomerID
    - Create TotalPrice = Quantity * UnitPrice
    - Create Date = InvoiceDate.dt.date
    """
    df = df.copy()
    # Standardize column names
    df.columns = [c.strip() if isinstance(c, str) else c for c in df.columns]
    # Parse InvoiceDate
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    df = df.dropna(subset=["InvoiceDate"])
    # Remove canceled invoices
    df = df[~df["InvoiceNo"].astype(str).str.strip().str.upper().str.startswith("C")]
    # Remove invalid quantities and prices
    df = df[df["Quantity"] > 0]
    df = df[df["UnitPrice"] > 0]
    # Drop missing CustomerID
    df = df.dropna(subset=["CustomerID"])
    df["CustomerID"] = df["CustomerID"].astype(int)
    # TotalPrice and Date
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]
    df["Date"] = df["InvoiceDate"].dt.date
    return df.reset_index(drop=True)
