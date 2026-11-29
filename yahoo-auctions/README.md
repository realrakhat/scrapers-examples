# Yahoo Auctions Japan (ヤフオク) API: Python and JavaScript examples

Yahoo Auctions Japan Scraper is an unofficial Yahoo! Auctions API (ヤフオク!, auctions.yahoo.co.jp), the largest auction and resale marketplace in Japan. Type keywords in Japanese or English, or paste any search URL, and get every auction as clean data: title, current price, buy-now price, start price, bids, watchers, page views, end time, condition, shipping fee, category path, seller prefecture, store or private seller and photo.

These examples run the hosted [Yahoo Auctions Japan Scraper](https://apify.com/realrakhat/yahoo-auctions-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~yahoo-auctions-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchQueries": ["seiko 5", "ポケモンカード"], "minPrice": 3000, "maxPrice": 50000, "maxItems": 1000}'
```

## Input

```json
{
  "searchQueries": [
    "seiko 5",
    "ポケモンカード"
  ],
  "minPrice": 3000,
  "maxPrice": 50000,
  "maxItems": 1000
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/yahoo-auctions-scraper).

## What data you get

- 🔎 **Keywords or search URLs**: `nintendo switch`, `ポケモンカード`, `seiko 5`, or a URL with category and price filters.
- 📚 **All results**: large searches are split by price automatically, so you are not stuck at the first pages.
- 🔔 **Monitoring**: schedule it hourly or daily and get only **new auctions and price, bid or buy-now changes**.
- ⚡ **Fast and light**: no browser, no login, no proxy. About 300 auctions per minute in our tests.
- 💰 **$1.50 per 1,000 auctions**, platform usage included. The free $5 Apify credit covers about 3,300 auctions.
- 🤖 **Ready for AI agents**: works as an MCP tool and via API, returns flat JSON with English labels for condition and prefecture.

## Output example

```json
{
  "auctionId": "p1239253408",
  "title": "【稼働/自動巻き】SEIKO 5SPORTS セイコー5スポーツ speed timer 6139-7020",
  "price": 23000,
  "buyNowPrice": null,
  "startPrice": 1,
  "currency": "JPY",
  "bidCount": 36,
  "watchCount": 51,
  "pageViews": 102,
  "endTime": "2026-11-29T22:26:30+09:00",
  "hoursLeft": 21.4,
  "condition": "No visible scratches or stains",
  "conditionCode": "USED20",
  "shippingFee": 230,
  "categoryPath": "アクセサリー、時計 > ブランド腕時計 > さ行 > セイコー > その他",
  "prefecture": "Hyogo",
  "sellerIsStore": false,
  "sellerPositiveRating": "98.8%",
  "url": "https://page.auctions.yahoo.co.jp/jp/auction/p1239253408"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/yahoo-auctions-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/yahoo-auctions-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
