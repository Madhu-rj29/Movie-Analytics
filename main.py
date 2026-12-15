"""Run the whole pipeline:  python main.py [--input my_movies.csv]"""
import argparse, sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from analysis import clean, summarize, kpis
from charts import dashboard
from excel_report import build
from generate_data import generate

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", help="your own CSV (same columns as data/movies_raw.csv)")
    src = ap.parse_args().input
    if not src:
        src = ROOT / "data" / "movies_raw.csv"
        if not src.exists():
            generate()
    df = clean(pd.read_csv(src))
    out = ROOT / "outputs"; out.mkdir(exist_ok=True)
    df.to_csv(ROOT / "powerbi" / "movies_clean.csv", index=False)
    for by in ["genre", "year", "rating_band", "budget_band"]:
        summarize(df, by).to_csv(out / f"summary_{by}.csv", index=False)
    dashboard(df, out / "dashboard.png")
    build(df, out / "Movie_Dashboard.xlsx")
    for k, v in kpis(df).items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()
