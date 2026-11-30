"""Job Bank Canada (jobbank.gc.ca) API example in Python: Job Bank Canada Scraper.

Runs the hosted actor https://apify.com/realrakhat/jobbank-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "searchQueries": [
        "software developer",
        "data analyst"
    ],
    "provinces": [
        "ON",
        "BC"
    ],
    "postedWithinDays": 7,
    "includeDetails": True,
    "maxItems": 500
}

run = client.actor("realrakhat/jobbank-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("jobbank-canada.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
