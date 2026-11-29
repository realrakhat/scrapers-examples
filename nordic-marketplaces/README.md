# Blocket, FINN, Tori & DBA API: Python and JavaScript examples

Blocket, FINN, Tori & DBA Scraper is an unofficial Blocket API, FINN.no API, Tori.fi API and DBA.dk API in one Actor. These four sites are the biggest marketplaces of Sweden, Norway, Finland and Denmark and run on the same platform, so one scraper covers all of them. Paste any search URL and get every listing as clean data: title, price, currency, location, coordinates, published date, photos, private or dealer, and for cars make, model, version, year, mileage in km, fuel and gearbox.

These examples run the hosted [Blocket, FINN, Tori & DBA Scraper](https://apify.com/realrakhat/nordic-marketplaces-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~nordic-marketplaces-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls": [{"url": "https://www.blocket.se/recommerce/forsale/search?q=cykel"}, {"url": "https://www.finn.no/mobility/search/car?make=0.749"}], "searchQueries": ["iphone 15"], "sites": ["tori.fi", "dba.dk"], "maxPrice": 10000, "maxItems": 1000}'
```

## Input

```json
{
  "startUrls": [
    {
      "url": "https://www.blocket.se/recommerce/forsale/search?q=cykel"
    },
    {
      "url": "https://www.finn.no/mobility/search/car?make=0.749"
    }
  ],
  "searchQueries": [
    "iphone 15"
  ],
  "sites": [
    "tori.fi",
    "dba.dk"
  ],
  "maxPrice": 10000,
  "maxItems": 1000
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/nordic-marketplaces-scraper).

## What data you get

- 🔗 **Just paste a search URL**: set filters on Blocket, FINN, Tori or DBA (category, region, price, make, model), copy the address, paste it. All pages are collected for you. Mix sites in one run.
- 📚 **More than the site shows**: a search on these sites stops at 50 pages (about 2,500 listings). The Actor splits large searches by price automatically, so you get **all** listings, for example all 19,830 bikes on Blocket.
- 🚗 **For sale and vehicles**: "Till salu / Torget / Myydään / Til salg" plus cars, motorcycles, boats and other vehicle searches.
- 🔔 **Monitoring**: schedule it daily and get only **new listings and price changes** since the last run.
- ⚡ **Fast and light**: no browser, no login, no proxy. About 300 listings per minute in our tests.
- 💰 **$1.20 per 1,000 listings**, platform usage included. The free $5 Apify credit covers about 4,000 listings.
- 🤖 **Ready for AI agents**: works as an MCP tool and via API, returns flat JSON.

## Output example

```json
{
  "site": "FINN",
  "country": "NO",
  "id": "480465805",
  "title": "BMW 318d",
  "price": 101942,
  "currency": "NOK",
  "location": "Egersund",
  "latitude": 58.4216,
  "longitude": 6.02822,
  "publishedAt": "2026-11-28T15:14:44.000Z",
  "category": "Bil",
  "sellerType": "business",
  "dealerSegment": "Forhandler",
  "sellerName": "Car4Sale AS",
  "make": "BMW",
  "model": "318d",
  "modelSpecification": "Touring Automat",
  "year": 2011,
  "mileageKm": 195000,
  "fuel": "Diesel",
  "transmission": "Automat",
  "bodyType": "Personbil",
  "imageCount": 19,
  "image": "https://images.finncdn.no/dynamic/default/item/480465805/5197e1f6-6125-4cfc-b27c-fb309e3dcb7e",
  "url": "https://www.finn.no/mobility/item/480465805",
  "scrapedAt": "2026-11-28T15:50:42.471Z"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/nordic-marketplaces-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/nordic-marketplaces-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
