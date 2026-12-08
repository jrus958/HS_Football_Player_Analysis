import csv
from bisect import bisect_left, bisect_right
from pathlib import Path

root = Path(__file__).resolve().parents[1]
source = root / "data/processed/qb_senior_stats_2025_metrics.csv"
output = root / "data/processed/qb_passing_top10_by_star_2025.csv"

efficiency = "ncaa_passing_efficiency"
yards_per_game = "pass_yards_per_game"

with source.open(encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    fields = reader.fieldnames
    rows = [
        row for row in reader
        if row[efficiency] != "" and row[yards_per_game] != ""
    ]

if len(rows) < 2:
    raise SystemExit("Need at least two players with both metrics.")

efficiency_values = sorted(float(row[efficiency]) for row in rows)
yards_values = sorted(float(row[yards_per_game]) for row in rows)


def percentile(value, values):
    first = bisect_left(values, value)
    last = bisect_right(values, value) - 1
    average_rank = (first + last) / 2
    return 100 * average_rank / (len(values) - 1)


for row in rows:
    eff_pct = percentile(float(row[efficiency]), efficiency_values)
    yards_pct = percentile(float(row[yards_per_game]), yards_values)
    row["efficiency_percentile"] = eff_pct
    row["yards_per_game_percentile"] = yards_pct
    row["passing_score"] = 0.60 * eff_pct + 0.40 * yards_pct

top_players = []
for band in ("2", "3", "4", "5", ""):
    group = [row for row in rows if row["cfbd_stars"].strip() == band]
    group.sort(key=lambda row: (
        -row["passing_score"], -float(row[efficiency]), row["player"]
    ))

    for rank, row in enumerate(group[:10], start=1):
        row["rank_in_band"] = rank
        top_players.append(row)

    print(f"{band or 'CFBD rating blank'}: {min(10, len(group))} of {len(group)}")

with output.open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields + [
        "efficiency_percentile", "yards_per_game_percentile",
        "passing_score", "rank_in_band",
    ])
    writer.writeheader()
    writer.writerows(top_players)

print(f"Saved {len(top_players)} rankings to {output.relative_to(root)}")