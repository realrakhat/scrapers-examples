# Apple App Store API: Python and JavaScript examples

App Store Scraper is an unofficial Apple App Store API for app data. Enter app IDs, paste App Store links or pick Apple's top charts, and get each iOS app's title, developer, rating, number of ratings, stars histogram, price, in-app purchases, category, chart rank, version, update date, size, age rating, languages, screenshots and description.

These examples run the hosted [App Store Scraper](https://apify.com/realrakhat/app-store-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~app-store-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"apps": ["324684580", "https://apps.apple.com/us/developer/spotify/id324684583"], "topCharts": ["top-paid"], "country": "us"}'
```

## Input

```json
{
  "apps": [
    "324684580",
    "https://apps.apple.com/us/developer/spotify/id324684583"
  ],
  "topCharts": [
    "top-paid"
  ],
  "country": "us"
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/app-store-scraper).

## What data you get

- 🔗 **Any input**: an app ID (`324684580`), an app URL or a **developer page** (all apps of a developer).
- 🏆 **Top charts**: Apple's official **top free** and **top paid** charts (top 100) for any country, with the chart position of each app.
- 🌍 **Any country**: prices, currency, charts and texts of `us`, `gb`, `de`, `jp`, `br` and every other App Store.
- 🧭 **Competitor research**: optionally add the **similar apps** and **apps by the same developer** shown on each app page.
- 📈 **Monitoring**: only apps whose **rating, version, price or chart rank changed** since the previous run.
- ⚡ **Fast and cheap**: no browser, no login, no proxy. About 100 apps in 30 seconds.
- 💰 **$1 per 1,000 apps**, platform usage included, with discounts on paid Apify plans.

## Output example

```json
{
  "appId": "932747118",
  "bundleId": "com.liguangming.Shadowrocket",
  "title": "Shadowrocket",
  "subtitle": "Rule based proxy utility",
  "url": "https://apps.apple.com/us/app/shadowrocket/id932747118",
  "developer": "Shadow Launch Technology Limited",
  "developerId": "687237009",
  "category": "Utilities",
  "rating": 4.5,
  "ratingsCount": 12390,
  "ratingHistogram": { "1": 991, "2": 236, "3": 435, "4": 859, "5": 9869 },
  "price": 2.99,
  "currency": "USD",
  "free": false,
  "inAppPurchases": false,
  "chartRank": 1,
  "chartName": "top-paid us",
  "ageRating": "4+",
  "size": "55.8 MB",
  "languages": "English and 13 more",
  "compatibility": "Requires iOS 13.0 or later.",
  "version": "2.2.93",
  "updatedAt": "2026-10-29T03:15:39.000Z",
  "similarApps": ["1596063349", "1443988620", "1373567447"],
  "country": "US"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/app-store-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/app-store-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
