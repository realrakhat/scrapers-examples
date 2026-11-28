"""Apple App Store API example in Python: App Store Scraper.

Runs the hosted actor https://apify.com/realrakhat/app-store-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "apps": [
        "324684580",
        "https://apps.apple.com/us/developer/spotify/id324684583"
    ],
    "topCharts": [
        "top-paid"
    ],
    "country": "us"
}

run = client.actor("realrakhat/app-store-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("app-store.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
