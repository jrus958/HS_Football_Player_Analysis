import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[1]

with (root / "data/raw/cfbd_recruits_2026_national.json").open(encoding="utf-8-sig") as file:
    recruits = json.load(file)

with (root / "data/raw/qb_senior_stats_2025.csv").open(
    encoding="utf-8-sig", newline=""
) as file:
    stats = list(csv.DictReader(file))


def normalize(value):
    return re.sub(r"[^a-z0-9]", "", (value or "").lower())


# The stats CSV says Centennial. CFBD includes the city in the school name.
school_aliases = {("CA", "centennial"): "coronacentennial"}


def school_key(school, state):
    normalized = normalize(school)
    return school_aliases.get((state, normalized), normalized)


recruits_by_key = defaultdict(list)
for recruit in recruits:
    state = recruit.get("stateProvince")
    key = (
        normalize(recruit.get("name")),
        school_key(recruit.get("school"), state),
        state,
        str(recruit.get("year")),
    )
    recruits_by_key[key].append(recruit)

for row in stats:
    key = (
        normalize(row["player"]),
        school_key(row["school"], row["state"]),
        row["state"],
        row["recruit_class"],
    )
    matches = recruits_by_key.get(key, [])
    recruit = matches[0] if len(matches) == 1 else {}

    row["cfbd_recruit_id"] = recruit.get("id")
    row["cfbd_stars"] = recruit.get("stars")
    if len(matches) > 1:
        row["match_status"] = "ambiguous"
    elif not matches:
        row["match_status"] = "unmatched"
    elif recruit.get("stars") is None:
        row["match_status"] = "matched_rating_blank"
    else:
        row["match_status"] = "matched"

output = root / "data/processed/qb_senior_stats_2025_matched.csv"
output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=list(stats[0]))
    writer.writeheader()
    writer.writerows(stats)

print(f"Saved {len(stats)} rows to {output.relative_to(root)}")
for status, count in Counter(row["match_status"] for row in stats).items():
    print(f"{status}: {count}")

for row in stats:
    if row["match_status"] != "matched":
        print(f"  {row['player']} | {row['school']} | {row['match_status']}")