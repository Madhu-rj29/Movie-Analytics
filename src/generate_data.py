"""Create a SYNTHETIC raw dataset (fictional titles) with some dirty rows."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

def generate(n=600, seed=42):
    rng = np.random.default_rng(seed)
    # genre: (median budget $M, median revenue multiple, mean rating)
    genres = {"Action": (90, 2.3, 6.3), "Adventure": (100, 2.5, 6.6), "Animation": (80, 2.7, 7.0),
              "Comedy": (30, 2.2, 6.2), "Drama": (25, 1.8, 7.1), "Horror": (10, 3.2, 5.8),
              "Romance": (20, 2.0, 6.4), "Sci-Fi": (85, 2.1, 6.7), "Thriller": (35, 2.0, 6.5)}
    g = rng.choice(list(genres), n)
    base = np.array([genres[x] for x in g])
    budget = (base[:, 0] * rng.lognormal(0, .5, n)).round(1)
    rating = np.clip(rng.normal(base[:, 2], .8), 1, 10).round(1)
    multiple = base[:, 1] * rng.lognormal(0, .6, n) * np.exp((rating - 6.5) * .2)
    a = ["Silent", "Crimson", "Last", "Hidden", "Golden", "Broken", "Midnight", "Iron", "Lost", "Electric"]
    b = ["Horizon", "Echo", "River", "Kingdom", "Signal", "Garden", "Voyage", "Promise", "Shadow", "Orbit"]
    df = pd.DataFrame({
        "movie_id": np.arange(1, n + 1),
        "title": [f"{rng.choice(a)} {rng.choice(b)} {i}" for i in range(1, n + 1)],
        "genre": g, "year": rng.integers(2015, 2026, n), "rating": rating,
        "budget_musd": budget, "revenue_musd": (budget * multiple).round(1)})
    df.loc[rng.choice(n, 12, replace=False), "rating"] = np.nan
    df.loc[rng.choice(n, 8, replace=False), "budget_musd"] = np.nan
    df = pd.concat([df, df.sample(10, random_state=seed)], ignore_index=True)
    (ROOT / "data").mkdir(exist_ok=True)
    df.to_csv(ROOT / "data" / "movies_raw.csv", index=False)

if __name__ == "__main__":
    generate()
