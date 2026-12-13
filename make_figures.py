"""Free sample: 2 of the 12 publication-ready figure templates.

Run:  python make_figures.py [theme]
Themes: journal (default) | nature | dark | mono
Data is synthetic sample data in data/ — swap in your own CSV columns.
Full pack (12 figure types, 4 themes): https://azuhanjun.gumroad.com/l/nthnzo
"""
import csv
import math
import os
import sys
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from figure_style import apply_style, save, palette

OUT = "examples"
os.makedirs(OUT, exist_ok=True)


def fig01_line_band():
    """Line + uncertainty band, from data/example_timeseries.csv.

    Columns: day, treatment_a, treatment_b. Band width grows with day
    (illustrative ± uncertainty — replace with your CI/SD column logic).
    """
    rows = list(csv.DictReader(open("data/example_timeseries.csv")))
    x = [float(r["day"]) for r in rows]
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    for col, label, color in [("treatment_a", "Treatment A", palette()[0]),
                              ("treatment_b", "Treatment B", palette()[1])]:
        y = [float(r[col]) for r in rows]
        band = [0.8 + 0.05 * d for d in x]
        ax.plot(x, y, label=label, color=color)
        ax.fill_between(x, [v - w for v, w in zip(y, band)],
                        [v + w for v, w in zip(y, band)], alpha=0.18, color=color)
    ax.set_xlabel("Day"); ax.set_ylabel("Response (units)")
    ax.set_title("Line + uncertainty band"); ax.legend()
    save(fig, f"{OUT}/fig01_line_band"); plt.close(fig)


def _mean_sem(vals):
    n = len(vals)
    mean = sum(vals) / n
    var = sum((v - mean) ** 2 for v in vals) / (n - 1)
    return mean, math.sqrt(var / n)


def fig02_bar_error():
    """Bar + SEM error bars + significance vs Control.

    From data/example_groups.csv (long format: group, value).
    Stars from a Welch-style z on mean difference: * p<.05, ** p<.01, *** p<.001.
    """
    groups = defaultdict(list)
    for row in csv.DictReader(open("data/example_groups.csv")):
        groups[row["group"]].append(float(row["value"]))
    labels = ["Control", "Low", "Mid", "High"]
    stats = {g: _mean_sem(groups[g]) for g in labels}
    vals = [stats[g][0] for g in labels]
    errs = [stats[g][1] for g in labels]
    c_mean, c_sem = stats["Control"]
    stars = [""]
    for g in labels[1:]:
        m, sem = stats[g]
        z = abs(m - c_mean) / math.sqrt(sem ** 2 + c_sem ** 2)
        stars.append("***" if z > 3.29 else "**" if z > 2.58 else "*" if z > 1.96 else "")
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    ax.bar(labels, vals, yerr=errs, width=0.58,
           color=palette()[:len(labels)], error_kw={"elinewidth": 1.2})
    for x, v, e, s in zip(range(len(labels)), vals, errs, stars):
        if s:
            ax.text(x, v + e + 0.25, s, ha="center", fontsize=12)
    ax.set_ylabel("Yield (g)")
    ax.set_title("Bar + error bars + significance")
    save(fig, f"{OUT}/fig02_bar_error"); plt.close(fig)


if __name__ == "__main__":
    apply_style(sys.argv[1] if len(sys.argv) > 1 else "journal")
    fig01_line_band()
    fig02_bar_error()
    print(f"Wrote {OUT}/fig01_line_band.png/.pdf and {OUT}/fig02_bar_error.png/.pdf")
