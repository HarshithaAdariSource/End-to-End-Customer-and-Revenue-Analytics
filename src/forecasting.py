"""Time series forecasting for daily revenue."""
import pandas as pd
import numpy as np


def build_daily_series(df):
    """Build daily revenue time series indexed by date."""
    df = df.copy()
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["Date"] = df["InvoiceDate"].dt.date
    daily = df.groupby("Date")["TotalPrice"].sum()
    daily.index = pd.to_datetime(daily.index)
    return daily.sort_index()


def train_test_split_time_series(series, test_days=60):
    """Split series: last test_days as test, rest as train."""
    n = len(series)
    if n <= test_days:
        train = series
        test = pd.Series(dtype=float)
        return train, test
    train = series.iloc[:-test_days]
    test = series.iloc[-test_days:]
    return train, test


def baseline_forecast_naive(train, test, seasonal_period=7):
    """
    Seasonal naive: forecast = value from same day in previous week.
    If not enough history, use last known value.
    """
    preds = []
    for i, dt in enumerate(test.index):
        if seasonal_period is not None and len(train) >= seasonal_period:
            # Same weekday in previous week
            lag_date = dt - pd.Timedelta(days=seasonal_period)
            if lag_date in train.index:
                preds.append(train.loc[lag_date])
            else:
                preds.append(train.iloc[-1])
        else:
            preds.append(train.iloc[-1])
    return pd.Series(preds, index=test.index)


def model_forecast_sarimax(train, test, seasonal_order=(0, 0, 0, 7)):
    """
    Fit SARIMAX with weekly seasonality. Returns predictions for test index.
    On failure returns None (caller should use fallback).
    """
    try:
        from statsmodels.tsa.statespace.sarimax import SARIMAX
    except ImportError:
        return None
    try:
        model = SARIMAX(
            train,
            order=(1, 0, 1),
            seasonal_order=seasonal_order,
            enforce_stationarity=False,
            enforce_invertibility=False,
        )
        fitted = model.fit(disp=False)
        # Forecast steps = len(test)
        forecast = fitted.forecast(steps=len(test))
        return pd.Series(forecast.values, index=test.index)
    except Exception:
        return None


def evaluate_forecast(y_true, y_pred):
    """Compute MAE, RMSE, MAPE (avoid div by zero)."""
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    mae = np.mean(np.abs(y_true - y_pred))
    rmse = np.sqrt(np.mean((y_true - y_pred) ** 2))
    mask = y_true != 0
    mape = np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100 if mask.any() else float("nan")
    return {"MAE": mae, "RMSE": rmse, "MAPE": mape}
