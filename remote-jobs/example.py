"""Himalayas, We Work Remotely, Jobicy & Working Nomads API example in Python: Remote Jobs Scraper.

Runs the hosted actor https://apify.com/realrakhat/remote-jobs-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "keywords": [
        "python",
        "data engineer"
    ],
    "sources": [
        "himalayas",
        "weworkremotely",
        "jobicy",
        "workingnomads"
    ],
    "postedWithinDays": 2,
    "location": "Germany",
    "minYearlySalary": 60000,
    "maxItems": 500
}

run = client.actor("realrakhat/remote-jobs-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("remote-jobs.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
