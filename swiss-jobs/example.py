"""jobs.ch, jobup.ch & JobScout24 (Swiss jobs) API example in Python: Jobs.ch, Jobup.ch & JobScout24 Scraper.

Runs the hosted actor https://apify.com/realrakhat/swiss-jobs-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "searchQueries": [
        "data engineer",
        "software engineer"
    ],
    "location": "Zürich",
    "sites": [
        "jobs.ch",
        "jobup.ch",
        "jobscout24.ch"
    ],
    "postedWithinDays": 7,
    "includeDetails": True,
    "maxItems": 500
}

run = client.actor("realrakhat/swiss-jobs-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("swiss-jobs.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
