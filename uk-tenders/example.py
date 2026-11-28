"""Find a Tender & Contracts Finder (UK tenders) API example in Python: UK Tenders Scraper.

Runs the hosted actor https://apify.com/realrakhat/uk-tenders-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "sources": [
        "find-a-tender",
        "contracts-finder"
    ],
    "stage": "tender",
    "daysBack": 7,
    "keywords": [
        "software",
        "cloud",
        "cyber"
    ],
    "cpvCodes": [
        "72",
        "48"
    ],
    "minValue": 100000,
    "onlyOpen": True,
    "maxItems": 100
}

run = client.actor("realrakhat/uk-tenders-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("uk-tenders.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
