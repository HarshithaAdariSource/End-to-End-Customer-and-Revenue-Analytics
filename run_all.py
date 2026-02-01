"""
Run all notebooks in order and save executed versions to notebooks/_executed/.
Requires: run from project root; dataset at data/raw/online_retail.xlsx.
Does not install dependencies; exits with a helpful message if imports fail.
"""
import os
import sys
from pathlib import Path

def main():
    project_root = Path(__file__).resolve().parent
    if project_root != Path.cwd():
        print("Running from project root:", project_root)
    os.chdir(project_root)

    # Verify structure and dataset
    raw_xlsx = Path("data/raw/online_retail.xlsx")
    if not raw_xlsx.exists():
        print("ERROR: Dataset not found at data/raw/online_retail.xlsx")
        sys.exit(1)
    for d in ["data/processed", "reports/figures", "reports/tables", "notebooks"]:
        Path(d).mkdir(parents=True, exist_ok=True)
    out_dir = Path("notebooks/_executed")
    out_dir.mkdir(parents=True, exist_ok=True)

    # Check dependencies
    try:
        import nbconvert
        import jupyter_core
        import pandas
        import matplotlib
        import openpyxl
        import sklearn
        import statsmodels
    except ImportError as e:
        print("ERROR: Missing dependency. Install with: pip install -r requirements.txt")
        print("Details:", e)
        sys.exit(1)

    from nbconvert.preprocessors import ExecutePreprocessor
    from nbconvert import NotebookExporter
    import nbformat

    notebooks = [
        "01_data_exploration_and_cleaning.ipynb",
        "02_kpi_and_cohort_analysis.ipynb",
        "03_rfm_segmentation.ipynb",
        "04_forecasting_daily_revenue.ipynb",
    ]
    ep = ExecutePreprocessor(timeout=600)

    for nb_name in notebooks:
        nb_path = Path("notebooks") / nb_name
        if not nb_path.exists():
            print("ERROR: Notebook not found:", nb_path)
            sys.exit(1)
        print("Executing:", nb_name)
        try:
            with open(nb_path, "r", encoding="utf-8") as f:
                nb = nbformat.read(f, as_version=4)
            ep.preprocess(nb, {"metadata": {"path": str(project_root)}})
            out_path = out_dir / nb_name
            with open(out_path, "w", encoding="utf-8") as f:
                nbformat.write(nb, f)
            print("  -> saved to", out_path)
        except Exception as e:
            print("FAILED:", nb_name)
            raise

    print("Done. Executed notebooks are in notebooks/_executed/.")

if __name__ == "__main__":
    main()
