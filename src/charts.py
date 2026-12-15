"""Matplotlib dashboard image."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from analysis import kpis, summarize

def dashboard(df, path):
    fig, ax = plt.subplots(3, 2, figsize=(16, 14), layout="constrained")
    k = kpis(df)
    fig.suptitle("Movie Analytics Dashboard\n" + "   |   ".join(
        (f"{n}: {v}" if isinstance(v, str) else f"{n}: {v:,}") if n != "ROI" else f"ROI: {v:.1%}" for n, v in k.items()), fontsize=13)
    g = summarize(df, "genre").sort_values("revenue_musd")
    y = summarize(df, "year")
    ax[0, 0].barh(g.genre, g.revenue_musd); ax[0, 0].set_title("Revenue by genre ($M)")
    ax[0, 1].barh(g.genre, g.roi * 100, color="seagreen"); ax[0, 1].set_title("ROI by genre (%)")
    ax[1, 0].plot(y.year, y.budget_musd, marker="o", label="Budget")
    ax[1, 0].plot(y.year, y.revenue_musd, marker="o", label="Revenue")
    ax[1, 0].set_title("Budget vs revenue by year ($M)"); ax[1, 0].legend()
    ax[1, 1].bar(y.year, y.movie_count, color="slategray"); ax[1, 1].set_title("Movies per year")
    ax[2, 0].hist(df.rating, bins=20, color="darkorange"); ax[2, 0].set_title("Rating distribution")
    ax[2, 1].scatter(df.budget_musd, df.revenue_musd, s=12, alpha=.5)
    ax[2, 1].set(title="Budget vs revenue per movie (log, $M)", xscale="log", yscale="log",
                 xlabel="Budget", ylabel="Revenue")
    fig.savefig(path, dpi=130)
    plt.close(fig)
