"""Yahoo Auctions Japan (ヤフオク) API example in Python: Yahoo Auctions Japan Scraper.

Runs the hosted actor https://apify.com/realrakhat/yahoo-auctions-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "searchQueries": [
        "seiko 5",
        "ポケモンカード"
    ],
    "minPrice": 3000,
    "maxPrice": 50000,
    "maxItems": 1000
}

run = client.actor("realrakhat/yahoo-auctions-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("yahoo-auctions.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
