import os
from pathlib import Path

import requests
from dotenv import load_dotenv

project_root = Path(__file__).resolve().parents[1]
load_dotenv(project_root / ".env")

api_key = os.getenv("CFBD_API_KEY")
if not api_key:
    raise SystemExit("Set CFBD_API_KEY in the project's .env file.")

year = 2026
state = "KY"

response = requests.get(
    "https://api.collegefootballdata.com/recruiting/players",
    headers={"Authorization": f"Bearer {api_key}"},
    params={"year": year, "classification": "HighSchool"},
    timeout=30,
)
response.raise_for_status()
recruits = response.json()

output_path = project_root / "data" / "raw" / f"cfbd_recruits_{year}_national.json"
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_bytes(response.content)

quarterbacks = [recruit for recruit in recruits if recruit.get("position") == "QB"]

print(f"Saved {len(recruits)} recruits to {output_path.relative_to(project_root)}")
print(f"QB records: {len(quarterbacks)}")
for qb in quarterbacks:
    print(f"{qb['name']} | {qb['school']} | stars={qb.get('stars')}")