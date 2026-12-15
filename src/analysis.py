"""Cleaning and analysis by genre, rating, budget, revenue and year."""
import numpy as np
import pandas as pd

REQUIRED = ["movie_id", "title", "genre", "year", "rating", "budget_musd", "revenue_musd"]

def clean(raw):
    missing = set(REQUIRED) - set(raw.columns)
    if missing:
        raise ValueError(f"Input is missing columns: {sorted(missing)}")
    df = raw.drop_duplicates("movie_id").copy()
    for c in ["year", "rating", "budget_musd", "revenue_musd"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df["genre"] = df["genre"].astype("string").str.strip()
    # Money and year cannot be guessed: drop. Missing rating: genre median.
    df = df.dropna(subset=["genre", "year", "budget_musd", "revenue_musd"])
    df = df[(df.budget_musd > 0) & (df.revenue_musd >= 0)].copy()
    df["rating"] = df["rating"].fillna(df.groupby("genre")["rating"].transform("median"))
    df["year"] = df["year"].astype(int)
    df["profit_musd"] = (df.revenue_musd - df.budget_musd).round(1)
    df["roi"] = df.profit_musd / df.budget_musd
    df["rating_band"] = pd.cut(df.rating, [0, 5, 6, 7, 8, 10], right=False,
                               labels=["<5", "5-6", "6-7", "7-8", "8+"]).astype(str)
    df.loc[df.rating == 10, "rating_band"] = "8+"
    df["budget_band"] = np.select([df.budget_musd < 30, df.budget_musd < 100],
                                  ["Low (<30M)", "Mid (30-100M)"], "High (100M+)")
    return df.reset_index(drop=True)

def summarize(df, by):
    s = df.groupby(by).agg(movie_count=("movie_id", "count"), avg_rating=("rating", "mean"),
                           budget_musd=("budget_musd", "sum"), revenue_musd=("revenue_musd", "sum"))
    s["roi"] = (s.revenue_musd - s.budget_musd) / s.budget_musd
    return s.round(3).reset_index()

def kpis(df):
    budget, revenue = df.budget_musd.sum(), df.revenue_musd.sum()
    return {"Movie Count": len(df), "Avg Rating": round(df.rating.mean(), 2),
            "Revenue ($M)": round(revenue, 1), "ROI": round((revenue - budget) / budget, 3),
            "Top Genre (by revenue)": df.groupby("genre").revenue_musd.sum().idxmax()}
