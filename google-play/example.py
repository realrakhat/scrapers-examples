"""Google Play API example in Python: Google Play Scraper.

Runs the hosted actor https://apify.com/realrakhat/google-play-scraper
and prints the results. Install: pip install apify-client
Get a free API token: Apify Console -> Settings -> API & Integrations.
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "apps": [
        "com.spotify.music",
        "https://play.google.com/store/apps/developer?id=Spotify+AB",
        "https://play.google.com/store/apps/category/FINANCE"
    ],
    "country": "us",
    "language": "en",
    "includeRelatedApps": False
}

run = client.actor("realrakhat/google-play-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Got {len(items)} items")
for item in items[:5]:
    print(json.dumps(item, ensure_ascii=False, indent=2))

# Save everything to a file
with open("google-play.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)
