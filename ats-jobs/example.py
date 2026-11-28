"""Greenhouse, Lever, Ashby & 8 more ATS API example in Python: Greenhouse, Lever & Ashby Jobs Scraper.

Runs the hosted actor https://apify.com/realrakhat/ats-jobs-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "companies": [
        "stripe",
        "https://jobs.lever.co/palantir",
        "https://jobs.ashbyhq.com/openai"
    ],
    "keywords": [
        "engineer",
        "data"
    ],
    "locations": [
        "remote",
        "london"
    ],
    "postedWithinDays": 30,
    "maxJobsPerCompany": 0
}

run = client.actor("realrakhat/ats-jobs-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("ats-jobs.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
