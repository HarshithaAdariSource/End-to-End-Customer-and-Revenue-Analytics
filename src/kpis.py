"""KPI and aggregation utilities."""
import pandas as pd

_FREQ_ALIASES = {
    "M": "ME",   # month-end
    "Q": "QE",   # quarter-end (optional)
    "Y": "YE",   # year-end (optional)
}

def revenue_over_time(df: pd.DataFrame, freq: str = "D") -> pd.DataFrame:
    df = df.copy()
    freq = _FREQ_ALIASES.get(freq, freq)

    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    g = df.groupby(pd.Grouper(key="InvoiceDate", freq=freq))["TotalPrice"].sum()
    return g.reset_index().rename(columns={"InvoiceDate": "Date", "TotalPrice": "Revenue"})

def top_products(df, n=10):
    """Return top n products by revenue and by quantity."""
    by_revenue = (
        df.groupby("Description")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
        .head(n)
        .reset_index()
    )
    by_quantity = (
        df.groupby("Description")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(n)
        .reset_index()
    )
    return {"by_revenue": by_revenue, "by_quantity": by_quantity}


def top_countries(df, n=10):
    """Return top n countries by revenue."""
    return (
        df.groupby("Country")["TotalPrice"]
        .sum()
        .sort_values(ascending=False)
        .head(n)
        .reset_index()
        .rename(columns={"TotalPrice": "Revenue"})
    )


def basic_kpis(df):
    """Compute basic KPIs: total revenue, #orders, #customers, AOV, items/order, revenue/customer."""
    total_revenue = df["TotalPrice"].sum()
    n_orders = df["InvoiceNo"].nunique()
    n_customers = df["CustomerID"].nunique()
    aov = total_revenue / n_orders if n_orders > 0 else 0
    total_items = df["Quantity"].sum()
    items_per_order = total_items / n_orders if n_orders > 0 else 0
    revenue_per_customer = total_revenue / n_customers if n_customers > 0 else 0
    return {
        "total_revenue": total_revenue,
        "n_orders": n_orders,
        "n_customers": n_customers,
        "aov": aov,
        "items_per_order": items_per_order,
        "revenue_per_customer": revenue_per_customer,
    }
