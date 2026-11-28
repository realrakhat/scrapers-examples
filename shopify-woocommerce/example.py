"""Shopify & WooCommerce stores API example in Python: Shopify & WooCommerce Products Scraper.

Runs the hosted actor https://apify.com/realrakhat/shop-products-scraper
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
            "url": "https://www.allbirds.com"
        },
        {
            "url": "https://porterandyork.com"
        }
    ],
    "maxProductsPerStore": 0,
    "includeDescription": False
}

run = client.actor("realrakhat/shop-products-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("shopify-woocommerce.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
