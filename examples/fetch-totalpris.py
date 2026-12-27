"""Print today's total electricity price for a Swedish municipality.

Usage: python fetch-totalpris.py [slug]    (default: kiruna)
Slugs: https://elvader.se/api/v1/kommuner.json
Needs Python 3.7 or later, and no packages.
"""
import json
import sys
from datetime import datetime, timezone
from urllib.request import Request, urlopen

slug = sys.argv[1] if len(sys.argv) > 1 else "kiruna"
url = f"https://elvader.se/api/v1/kommun/{slug}/today.json"

request = Request(url, headers={"User-Agent": "elvader-api-example"})
with urlopen(request, timeout=10) as response:
    data = json.load(response)

if data["status"] != "ok":
    sys.exit(f"No prices for {data['name']} right now (status: {data['status']}).")

now = datetime.now(timezone.utc)
current = next(
    (
        row["total_ore_inc_vat"]
        for row in data["intervals"]
        if datetime.fromisoformat(row["time_start"]) <= now < datetime.fromisoformat(row["time_end"])
    ),
    None,
)

print(f"{data['name']} ({data['area']}), {data['date']}")
if current is not None:
    print(f"Now:     {current:.2f} öre/kWh")
print(f"Average: {data['summary']['avg_total_ore_inc_vat']:.2f} öre/kWh")
print("Source: Elväder (https://elvader.se)")
