import csv
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter

root = Path(__file__).resolve().parents[1]
processed = root / "data/processed"
charts = root / "outputs/charts"
charts.mkdir(parents=True, exist_ok=True)

bands = {
    "2": ("2 stars", "#0072B2"),
    "3": ("3 stars", "#009E73"),
    "4": ("4 stars", "#A35990"),
    "5": ("5 stars", "#C45100"),
    "": ("CFBD rating blank", "#667085"),
}


def read_rows(filename):
    with (processed / filename).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def style_axis(ax):
    ax.invert_yaxis()
    ax.set_axisbelow(True)
    ax.grid(axis="x", alpha=0.25)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)


rankings = read_rows("qb_passing_top10_by_star_2025.csv")
fig, axes = plt.subplots(3, 2, figsize=(13, 12), layout="constrained")
fig.suptitle("2025 senior QB passing-score leaders by recruiting band", fontsize=16)

for ax, (stars, (label, color)) in zip(axes.flat, bands.items()):
    group = sorted(
        (row for row in rankings if row["cfbd_stars"].strip() == stars),
        key=lambda row: int(row["rank_in_band"]),
    )
    scores = [float(row["passing_score"]) for row in group]
    bars = ax.barh([row["player"] for row in group], scores, color=color)
    ax.bar_label(bars, labels=[f"{score:.1f}" for score in scores], padding=3)
    ax.set(title=label, xlabel="Passing score", xlim=(0, 108))
    ax.set_xticks(range(0, 101, 20))
    style_axis(ax)

fig.delaxes(axes.flat[-1])
fig.savefig(charts / "qb_passing_score_by_star_2025.png", dpi=180)
plt.close(fig)

stats = read_rows("qb_senior_stats_2025_metrics.csv")
top_yards = sorted(
    (row for row in stats if row["pass_yards"].strip()),
    key=lambda row: (-float(row["pass_yards"]), row["player"]),
)[:10]

yards = [float(row["pass_yards"]) for row in top_yards]
labels = [
    f"{row['player']} · {bands[row['cfbd_stars'].strip()][0]}"
    for row in top_yards
]
colors = [bands[row["cfbd_stars"].strip()][1] for row in top_yards]

fig, ax = plt.subplots(figsize=(11, 6), layout="constrained")
bars = ax.barh(labels, yards, color=colors)
ax.bar_label(bars, labels=[f"{value:,.0f}" for value in yards], padding=4)
ax.set(
    title="2025 senior QBs · Top 10 by total passing yards",
    xlabel="Passing yards",
)
ax.set_xlim(0, max(yards) * 1.13)
ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
style_axis(ax)
fig.savefig(charts / "qb_top10_passing_yards_2025.png", dpi=180)
plt.close(fig)

print(f"Charts saved to {charts.relative_to(root)}")