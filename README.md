# Online Retail Analytics

End-to-end analytics project on the **UCI Online Retail** dataset (2010–2011): exploration, cleaning, KPIs, cohort retention, RFM segmentation, and daily revenue forecasting. This project uses real transactional data from an online retail company to explore how raw customer and sales data can be transformed into meaningful business insights. The goal is to understand purchasing behavior, identify key performance metrics, segment customers based on value and engagement, and use historical trends to forecast future revenue in order to support data-driven decision making.

## Dataset

- **Source:** [UCI Machine Learning Repository – Online Retail](https://archive.ics.uci.edu/ml/datasets/Online+Retail)
- **Content:** Transaction-level data (invoice, product, quantity, price, country, customer ID, date).
- **Location:** `data/raw/online_retail.xlsx`
- **Transferability:** The pipeline and code are generic; you can swap in another retail-style dataset with similar columns (InvoiceNo, InvoiceDate, CustomerID, Quantity, UnitPrice, Country, Description/StockCode) for your own analyses.

## How to run

1. **Install dependencies** (from project root):

   ```bash
   pip install -r requirements.txt
   ```

2. **Run all notebooks in order** (executes and saves outputs):

   ```bash
   python run_all.py
   ```

   This will:

   - Check that `data/raw/online_retail.xlsx` and required directories exist.
   - Run the four notebooks in sequence (no automatic install; if a dependency is missing, you’ll get a clear error and should run `pip install -r requirements.txt`).
   - Write executed notebooks to `notebooks/_executed/` with the same names.

Run `run_all.py` from the **project root** so that relative paths (e.g. `data/raw/`, `reports/figures/`) resolve correctly.

## Repository structure

- `data/raw/` – Raw data (e.g. `online_retail.xlsx`).
- `data/processed/` – Cleaned datasets (e.g. `online_retail_clean.csv`).
- `notebooks/` – Analysis notebooks (01–04); executed copies in `notebooks/_executed/`.
- `reports/figures/` – Saved plots.
- `reports/tables/` – Saved tables (CSV).
- `src/` – Shared code (config, I/O, cleaning, KPIs, cohorts, RFM, forecasting).
- `run_all.py` – Runner that executes all notebooks in order.
- `requirements.txt` – Python dependencies.

## Analyses

1. **01 – Data exploration and cleaning**  
   Load raw data, inspect schema and missingness, run data quality checks (cancellations, negative quantities, missing CustomerID), clean with `src.cleaning`, save cleaned data and a data dictionary. Outputs: `data/processed/online_retail_clean.csv`, `reports/tables/data_dictionary.csv`, and figures (e.g. missing values, pre vs post-clean daily revenue, top countries).

2. **02 – KPI and cohort analysis**  
   Load cleaned data, compute basic KPIs (revenue, orders, customers, AOV, items/order, revenue/customer), revenue trends (day/week/month), top products and countries, cohort retention (cohort_month × cohort_index). Outputs: retention tables and heatmap in `reports/tables/` and `reports/figures/`.

3. **03 – RFM segmentation**  
   Build RFM (recency, frequency, monetary), score and segment, cluster with KMeans on standardized RFM. Outputs: `rfm_customers.csv`, `rfm_cluster_summary.csv`, and figures (RFM distributions, cluster scatter).

4. **04 – Forecasting daily revenue**  
   Build daily revenue series, train/test split (e.g. last 60 days), fit SARIMAX with weekly seasonality (or fallback to seasonal naive), evaluate (MAE, RMSE, MAPE), plot and save. Outputs: `reports/tables/forecast_results.csv`, `reports/figures/forecast_daily_revenue.png`.

## Outputs (paths)

- **Figures:** `reports/figures/` (e.g. `01_missing_values.png`, `01_daily_revenue_pre_vs_post.png`, `01_top_countries_revenue.png`, `02_revenue_trends.png`, `02_top_products.png`, `02_cohort_retention_heatmap.png`, `03_rfm_distributions.png`, `03_rfm_cluster_scatter.png`, `forecast_daily_revenue.png`).
- **Tables:** `reports/tables/` (e.g. `data_dictionary.csv`, `retention_counts.csv`, `retention_rates.csv`, `rfm_customers.csv`, `rfm_cluster_summary.csv`, `forecast_results.csv`).
- **Processed data:** `data/processed/online_retail_clean.csv`.

## Business insights (placeholders)

- **Revenue and growth:** Overall revenue and trend; impact of cleaning (e.g. cancellations, invalid rows) on daily revenue and top-country views.
- **Cohort retention:** How retention evolves by cohort and over time; which cohorts retain best.
- **Customer segments:** RFM segments and clusters; high-value vs at-risk segments; targeting opportunities.
- **Forecasting:** Daily revenue forecast accuracy (MAE, RMSE, MAPE); usefulness of weekly seasonality; next steps (e.g. external regressors, other models).
- **Products and geography:** Top products by revenue and quantity; revenue by country; opportunities for assortment and regional strategy.

After running the pipeline, you can replace these bullets with concrete numbers and conclusions from the generated tables and figures.
