"""Bien'ici (France real estate) API example in Python: Bien'ici Scraper.

Runs the hosted actor https://apify.com/realrakhat/bienici-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "locations": [
        "Lyon",
        "75011"
    ],
    "transaction": "buy",
    "propertyTypes": [
        "flat",
        "house"
    ],
    "maxPrice": 400000,
    "minArea": 40,
    "maxItems": 1000
}

run = client.actor("realrakhat/bienici-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("bienici.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
