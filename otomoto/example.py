"""Otomoto, Autovit & Standvirtual API example in Python: Otomoto Scraper.

Runs the hosted actor https://apify.com/realrakhat/otomoto-scraper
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
            "url": "https://www.otomoto.pl/osobowe/toyota/corolla?search%5Border%5D=created_at_first%3Adesc"
        },
        {
            "url": "https://www.autovit.ro/autoturisme/dacia"
        },
        {
            "url": "https://www.standvirtual.com/carros/bmw"
        }
    ],
    "maxItemsPerSearch": 200,
    "includeDetails": False
}

run = client.actor("realrakhat/otomoto-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("otomoto.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
