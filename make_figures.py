"""Figures and summary numbers for the Jhelum-Chenab WEAP irrigation study.

    python make_figures.py

Reads the CSV files in data/ and writes PNG files to figures/.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
DATA, FIGURES = HERE / "data", HERE / "figures"
YEARS = [2021, 2022, 2023]
BLUE, GREEN, RED = "#2a6fbb", "#3a9a5b", "#c8453b"


def save(fig, name):
    fig.savefig(FIGURES / name, dpi=200, bbox_inches="tight")
    plt.close(fig)


def heatmap(ax, table, title, unit, fmt=".2f", cmap="YlGnBu"):
    """Annotated heatmap; rows are canals and columns are years."""
    im = ax.imshow(table.to_numpy(), aspect="auto", cmap=cmap)
    ax.set_xticks(range(table.shape[1]), table.columns)
    ax.set_yticks(range(table.shape[0]), table.index)
    ax.set_title(title, fontsize=11)
    middle = (table.to_numpy().min() + table.to_numpy().max()) / 2
    for (i, j), v in np.ndenumerate(table.to_numpy()):
        ax.text(j, i, format(v, fmt), ha="center", va="center", fontsize=8, color="white" if v > middle else "black")
    ax.figure.colorbar(im, ax=ax, label=unit, shrink=0.9, pad=0.02)


def plot_climate(d):
    """Crop evapotranspiration, precipitation and effective precipitation."""
    fig, axes = plt.subplots(1, 3, figsize=(14, 5), layout="constrained")
    for ax, column, title, unit, fmt in zip(
            axes, ["etc_bcm", "precipitation_mm", "effective_precipitation_bcm"],
            ["Crop evapotranspiration", "Precipitation", "Effective precipitation"], ["BCM", "mm", "BCM"], [".2f", ".0f", ".2f"]):
        heatmap(ax, d.pivot(index="canal", columns="year", values=column), title, unit, fmt)
    save(fig, "climate.png")


def plot_grouped(d, columns, name):
    """One panel per year with grouped bars. columns: {column: (label, colour)}."""
    fig, axes = plt.subplots(len(YEARS), 1, figsize=(10, 9), sharex=True, sharey=True, layout="constrained")
    width = 0.8 / len(columns)
    for ax, year in zip(axes, YEARS):
        t = d[d.year == year].set_index("canal")
        x = np.arange(len(t))
        for k, (column, (label, colour)) in enumerate(columns.items()):
            ax.bar(x + (k - (len(columns) - 1) / 2) * width, t[column], width, label=label, color=colour)
        ax.set(title=str(year), ylabel="BCM")
        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)
        ax.set_xticks(x, t.index, rotation=45, ha="right")
    axes[0].legend(ncols=len(columns), frameon=False)
    save(fig, name)


def plot_bars(ax, labels, values, xlabel, colour):
    bars = ax.barh(labels, values, color=colour)
    ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=8)
    ax.set_xlabel(xlabel)
    ax.margins(x=0.12)
    ax.invert_yaxis()
    ax.spines[["top", "right"]].set_visible(False)


def metrics(simulated, observed):
    """R2 (squared Pearson correlation), RMSE and Nash-Sutcliffe efficiency."""
    s, o = np.asarray(simulated, float), np.asarray(observed, float)
    error = ((s - o) ** 2).sum()
    return {"R2": np.corrcoef(s, o)[0, 1] ** 2, "RMSE": np.sqrt(error / len(o)), "NSE": 1 - error / ((o - o.mean()) ** 2).sum()}


def main():
    FIGURES.mkdir(exist_ok=True)
    d = pd.read_csv(DATA / "canal_year.csv")
    pumpage = pd.read_csv(DATA / "groundwater_pumpage.csv")
    scenarios = pd.read_csv(DATA / "scenarios.csv", dtype={"scenario": str})

    plot_climate(d)
    plot_grouped(d, {"requirement_bcm": ("Requirement", BLUE), "applied_bcm": ("Applied", GREEN), "shortfall_bcm": ("Shortfall", RED)}, "water_balance.png")
    plot_grouped(d, {"canal_irrigation_bcm": ("Canal", BLUE), "groundwater_irrigation_bcm": ("Groundwater", GREEN)}, "irrigation_sources.png")

    fig, ax = plt.subplots(figsize=(7, 4.5))
    p = pumpage.sort_values("pumpage_m3s", ascending=False)
    plot_bars(ax, p.canal, p.pumpage_m3s, "Groundwater pumpage (m³/s)", BLUE)
    save(fig, "groundwater_pumpage.png")

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), layout="constrained")
    plot_bars(axes[0], scenarios.scenario, scenarios.shortfall_decrease_pct, "Decrease in irrigation shortfall (%)", BLUE)
    plot_bars(axes[1], scenarios.scenario, scenarios.market_value_increase_pct, "Increase in crop market value (%)", GREEN)
    axes[0].set_ylabel("Scenario")
    save(fig, "scenarios.png")

    print("Average of the yearly totals for all 13 canal commands (BCM):")
    print(d.drop(columns=["canal", "precipitation_mm"]).groupby("year").sum().mean().round(2).to_string())

    # Optional: columns crop, period, canal, simulated, observed
    crop_file = DATA / "crop_production.csv"
    if crop_file.exists():
        c = pd.read_csv(crop_file)
        rows = {k: metrics(g.simulated, g.observed) for k, g in c.groupby(["crop", "period"], sort=False)}
        print("\nModel performance:")
        print(pd.DataFrame(rows).T.round(3).to_string())


if __name__ == "__main__":
    main()
