"""SAM.gov (US federal contracts) API example in Python: SAM.gov Scraper.

Runs the hosted actor https://apify.com/realrakhat/sam-gov-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "noticeTypes": [
        "o",
        "k",
        "r"
    ],
    "naicsCodes": [
        "541512",
        "541519"
    ],
    "setAsides": [
        "SBA"
    ],
    "postedWithinDays": 14,
    "onlyOpen": True,
    "includeDetails": True,
    "maxItems": 100
}

run = client.actor("realrakhat/sam-gov-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("sam-gov.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
