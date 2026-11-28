# Marktplaats & 2dehands API: Python and JavaScript examples

Marktplaats & 2dehands Scraper is an unofficial Marktplaats API for the Netherlands and Belgium in one Actor. Paste any search or category URL from Marktplaats.nl, 2dehands.be or 2ememain.be and get every listing as clean data: title, price, price type, city, posting date, category, item attributes (car, bike, phone specs), photos, and whether the seller is a business or a private person.

These examples run the hosted [Marktplaats & 2dehands Scraper](https://apify.com/realrakhat/marktplaats-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~marktplaats-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls": [{"url": "https://www.marktplaats.nl/l/auto-s/volkswagen/"}, {"url": "https://www.2dehands.be/q/fiets/"}], "searchQueries": ["iphone 13"], "site": "marktplaats", "minPrice": 100, "maxPrice": 25000, "maxItems": 500}'
```

## Input

```json
{
  "startUrls": [
    {
      "url": "https://www.marktplaats.nl/l/auto-s/volkswagen/"
    },
    {
      "url": "https://www.2dehands.be/q/fiets/"
    }
  ],
  "searchQueries": [
    "iphone 13"
  ],
  "site": "marktplaats",
  "minPrice": 100,
  "maxPrice": 25000,
  "maxItems": 500
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/marktplaats-scraper).

## What data you get

- 🇳🇱🇧🇪 **Three sites, one Actor**: Marktplaats (NL), 2dehands (BE, Dutch) and 2ememain (BE, French) share one platform, so you get the same fields everywhere.
- 🔗 **Paste a URL or type keywords**: category pages like `/l/auto-s/volkswagen/`, searches like `/q/fiets/`, or just keywords.
- 🚗 **Item attributes**: year, mileage, fuel and gearbox for cars, brand and condition for bikes and phones, all in an `attributes` object.
- 🔔 **Monitoring**: schedule it and get only **new listings and price changes** since the last run. Great for deal alerts and dealer stock tracking.
- ⚡ **Light**: no browser, no login, no proxy. About 250 listings in 20 seconds in our tests.
- 💰 **$1.20 per 1,000 listings**, platform usage included. The free $5 Apify credit covers about 4,000 listings.

## Output example

```json
{
  "site": "2dehands",
  "id": "m2080228350",
  "title": "Grote verkoop van nieuwe en tweedehandsfietsen",
  "price": null,
  "currency": "EUR",
  "priceType": "SEE_DESCRIPTION",
  "city": "Gent",
  "country": "België",
  "postedDate": "2026-11-28",
  "category": "fietsen-dames-damesfietsen",
  "mainCategory": "fietsen-en-brommers",
  "attributes": { "condition": "Zo goed als nieuw", "delivery": "Ophalen" },
  "sellerType": "business",
  "sellerName": "Ebiker",
  "isPromoted": true,
  "imageCount": 4,
  "image": "https://images.2dehands.com/api/v1/hz-twh-pro-listing/images/d8/d882e4c7-….jpg",
  "url": "https://www.2dehands.be/v/fietsen-en-brommers/fietsen-dames-damesfietsen/m2080228350-grote-verkoop-van-nieuwe-en-tweedehandsfietsen"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/marktplaats-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/marktplaats-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
