"""Cohort retention analysis."""
import pandas as pd


def cohort_retention(df):
    """
    Build cohort retention: cohort_month x cohort_index (months since start).
    Returns (retention_pct_df, retention_counts_df).
    """
    df = df.copy()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["order_month"] = df["InvoiceDate"].dt.to_period("M")
    # First purchase month per customer
    cohort = df.groupby("CustomerID")["order_month"].min().rename("cohort_month")
    df = df.merge(cohort, left_on="CustomerID", right_index=True)
    df["cohort_index"] = (df["order_month"].astype("int64") - df["cohort_month"].astype("int64")).astype(int)
    # Unique customers per cohort_month x cohort_index
    retention_counts = (
        df.groupby(["cohort_month", "cohort_index"])["CustomerID"]
        .nunique()
        .unstack(fill_value=0)
    )
    # Retention as percentage of cohort size (month 0)
    cohort_sizes = retention_counts.iloc[:, 0]
    retention_pct = retention_counts.div(cohort_sizes, axis=0) * 100
    retention_pct = retention_pct.round(2)
    return retention_pct, retention_counts
