"""MyCareersFuture (Singapore jobs) API example in Python: MyCareersFuture Scraper.

Runs the hosted actor https://apify.com/realrakhat/mycareersfuture-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "searchQueries": [
        "data analyst",
        "software engineer"
    ],
    "categories": [
        "Information Technology"
    ],
    "employmentTypes": [
        "Full Time"
    ],
    "minSalary": 6000,
    "postedWithinDays": 7,
    "includeDescription": False,
    "maxItems": 100
}

run = client.actor("realrakhat/mycareersfuture-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("mycareersfuture.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
