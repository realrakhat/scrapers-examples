"""OLX (Kazakhstan, Poland, Ukraine, Romania) API example in Python: OLX Scraper.

Runs the hosted actor https://apify.com/realrakhat/olx-scraper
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
            "url": "https://www.olx.kz/elektronika/telefony-i-aksesuary/alma-ata/q-iphone/"
        }
    ],
    "searchQueries": [
        "toyota camry"
    ],
    "country": "kz",
    "maxItemsPerSearch": 200,
    "onlyNewListings": False
}

run = client.actor("realrakhat/olx-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("olx.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
