import csv
from pathlib import Path

root = Path(__file__).resolve().parents[1]
source = root / "data/raw/qb_senior_stats_2025_rechecked.csv"
output = root / "data/processed/qb_senior_stats_2025_metrics.csv"


def read_int(row, field):
    value = row[field].strip()
    return int(value) if value else None


with source.open(encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    fields = list(reader.fieldnames or [])
    rows = list(reader)

for row in rows:
    games = read_int(row, "games")
    attempts = read_int(row, "pass_attempts")
    yards = read_int(row, "pass_yards")
    completions = read_int(row, "pass_completions")
    touchdowns = read_int(row, "pass_tds")
    interceptions = read_int(row, "interceptions")

    row["ncaa_passing_efficiency"] = ""
    if attempts and all(v is not None for v in (yards, completions, touchdowns, interceptions)):
        points = 8.4 * yards + 100 * completions + 330 * touchdowns - 200 * interceptions
        row["ncaa_passing_efficiency"] = round(points / attempts, 4)

    row["pass_yards_per_game"] = round(yards / games, 4) if games and yards is not None else ""

metrics = ["ncaa_passing_efficiency", "pass_yards_per_game"]
output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields + metrics)
    writer.writeheader()
    writer.writerows(rows)

print(f"Rows saved: {len(rows)}")
print(f"Rows with both metrics: {sum(all(row[m] != '' for m in metrics) for row in rows)}")