"""TED (EU tenders) API example in Python: TED Tenders Scraper.

Runs the hosted actor https://apify.com/realrakhat/ted-tenders-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "stage": "tender",
    "daysBack": 7,
    "countries": [
        "DEU",
        "AUT",
        "NLD"
    ],
    "cpvCodes": [
        "72",
        "48"
    ],
    "minValue": 200000,
    "onlyOpen": True,
    "language": "eng",
    "maxItems": 100
}

run = client.actor("realrakhat/ted-tenders-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("ted-tenders.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
