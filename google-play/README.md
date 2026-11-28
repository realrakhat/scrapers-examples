# Google Play API: Python and JavaScript examples

Google Play Scraper is an unofficial Google Play API for app data. Enter app IDs or paste Google Play links and get each app's title, developer, rating, number of ratings, installs, price, in-app purchases, ads, category, chart rank, version, release and update dates, screenshots and description.

These examples run the hosted [Google Play Scraper](https://apify.com/realrakhat/google-play-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~google-play-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"apps": ["com.spotify.music", "https://play.google.com/store/apps/developer?id=Spotify+AB", "https://play.google.com/store/apps/category/FINANCE"], "country": "us", "language": "en", "includeRelatedApps": false}'
```

## Input

```json
{
  "apps": [
    "com.spotify.music",
    "https://play.google.com/store/apps/developer?id=Spotify+AB",
    "https://play.google.com/store/apps/category/FINANCE"
  ],
  "country": "us",
  "language": "en",
  "includeRelatedApps": false
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/google-play-scraper).

## What data you get

- 🔗 **Any input**: an app ID (`com.spotify.music`), an app URL, a **developer page** (all apps of a developer) or a **category page** (top apps in a category).
- 🌍 **Any country and language**: prices, currency, charts and texts for `us`, `gb`, `de`, `in`, `br` and every other Play Store.
- 🧭 **Competitor research**: optionally add the **similar apps** and **apps by the same developer** shown on each app page.
- 📈 **Monitoring**: only apps whose **rating, installs, version, price or chart rank changed** since the previous run.
- ⚡ **Fast and cheap**: no browser, no login, no proxy. About 100 apps in 15 seconds.
- 💰 **$1 per 1,000 apps**, platform usage included, with discounts on paid Apify plans.

## Output example

```json
{
  "appId": "com.spotify.music",
  "title": "Spotify: Music and Podcasts",
  "url": "https://play.google.com/store/apps/details?id=com.spotify.music",
  "developer": "Spotify AB",
  "developerWebsite": "https://www.spotify.com",
  "category": "Music & Audio",
  "contentRating": "Teen",
  "installs": "1,000,000,000+",
  "minInstalls": 1000000000,
  "installsEstimate": 3204651632,
  "rating": 4.35,
  "ratingsCount": 36664768,
  "reviewsCount": 1859310,
  "ratingHistogram": { "1": 3745168, "2": 1073121, "3": 1315589, "4": 3103954, "5": 27426914 },
  "free": true,
  "price": 0,
  "currency": "USD",
  "inAppPurchases": true,
  "inAppPriceRange": "$4.99 - $203.88 per item",
  "containsAds": true,
  "chartRank": 1,
  "chartName": "top free music & audio",
  "releasedAt": "2014-05-27T13:12:17.000Z",
  "updatedAt": "2026-11-23T09:17:18.000Z",
  "icon": "https://play-lh.googleusercontent.com/IzQgYCcnCFCD08GR-3bdtcT8xzOvrNkC84avGT5CwTX2VIqmTmKKJcP_Cd4JoBOdmCMlTndlOzV6hrthg2fOWA",
  "relatedApps": ["com.spotify.tv.android", "com.spotify.s4a", "fm.anchor.android"],
  "country": "US",
  "language": "en"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/google-play-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/google-play-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
