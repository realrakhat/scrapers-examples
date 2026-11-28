"""Marktplaats & 2dehands API example in Python: Marktplaats & 2dehands Scraper.

Runs the hosted actor https://apify.com/realrakhat/marktplaats-scraper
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
            "url": "https://www.marktplaats.nl/l/auto-s/volkswagen/"
        },
        {
            "url": "https://www.2dehands.be/q/fiets/"
        }
    ],
    "searchQueries": [
        "iphone 13"
    ],
    "site": "marktplaats",
    "minPrice": 100,
    "maxPrice": 25000,
    "maxItems": 500
}

run = client.actor("realrakhat/marktplaats-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("marktplaats.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
