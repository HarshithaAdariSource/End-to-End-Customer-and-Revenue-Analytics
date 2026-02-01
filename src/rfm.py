"""RFM analysis and clustering."""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


def build_rfm(df, as_of_date=None):
    """
    Build RFM table: Recency (days since last purchase), Frequency (#invoices), Monetary (sum TotalPrice).
    as_of_date: reference date (default: max InvoiceDate in data).
    """
    df = df.copy()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    if as_of_date is None:
        as_of_date = df["InvoiceDate"].max()
    else:
        as_of_date = pd.to_datetime(as_of_date)
    rfm = (
        df.groupby("CustomerID")
        .agg(
            Recency=("InvoiceDate", lambda x: (as_of_date - x.max()).days),
            Frequency=("InvoiceNo", "nunique"),
            Monetary=("TotalPrice", "sum"),
        )
        .reset_index()
    )
    return rfm


def score_rfm(rfm):
    """
    Create quantile scores 1-5 for R, F, M (higher is better).
    For Recency, lower is better so we invert: 5 = most recent.
    Add RFM segment label (e.g., R_score, F_score, M_score, RFM_Segment).
    """
    rfm = rfm.copy()
    # R: lower recency = better, so assign 5 to lowest recency quintile
    rfm["R_rank"] = rfm["Recency"].rank(method="first")
    rfm["R_score"] = pd.qcut(rfm["R_rank"], q=5, labels=[5, 4, 3, 2, 1], duplicates="drop").astype(int)
    rfm["F_score"] = pd.qcut(rfm["Frequency"].rank(method="first"), q=5, labels=[1, 2, 3, 4, 5], duplicates="drop").astype(int)
    rfm["M_score"] = pd.qcut(rfm["Monetary"].rank(method="first"), q=5, labels=[1, 2, 3, 4, 5], duplicates="drop").astype(int)
    rfm.drop(columns=["R_rank"], inplace=True)
    rfm["RFM_Segment"] = (
        rfm["R_score"].astype(str)
        + rfm["F_score"].astype(str)
        + rfm["M_score"].astype(str)
    )
    return rfm


def cluster_rfm(rfm, k=4, random_state=42):
    """
    Standardize RFM (Recency, Frequency, Monetary) and fit KMeans.
    Returns (rfm_with_cluster, scaler). rfm_with_cluster has 'Cluster' column.
    """
    rfm = rfm.copy()
    features = ["Recency", "Frequency", "Monetary"]
    X = rfm[features]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    km = KMeans(n_clusters=k, random_state=random_state)
    rfm["Cluster"] = km.fit_predict(X_scaled)
    return rfm, scaler
