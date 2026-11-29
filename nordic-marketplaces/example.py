"""Blocket, FINN, Tori & DBA API example in Python: Blocket, FINN, Tori & DBA Scraper.

Runs the hosted actor https://apify.com/realrakhat/nordic-marketplaces-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "startUrls": [
        {
            "url": "https://www.blocket.se/recommerce/forsale/search?q=cykel"
        },
        {
            "url": "https://www.finn.no/mobility/search/car?make=0.749"
        }
    ],
    "searchQueries": [
        "iphone 15"
    ],
    "sites": [
        "tori.fi",
        "dba.dk"
    ],
    "maxPrice": 10000,
    "maxItems": 1000
}

run = client.actor("realrakhat/nordic-marketplaces-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("nordic-marketplaces.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
