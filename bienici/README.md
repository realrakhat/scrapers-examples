# Bien'ici (France real estate) API: Python and JavaScript examples

Bien'ici Scraper is an unofficial Bien'ici API for bienici.com, one of the largest French real estate portals (sale and rent, old and new builds). Type a city or postal code, or paste a Bien'ici search URL, and get every ad as clean data: price, price per m², surface, rooms, bedrooms, floor, DPE energy class and GES, heating, charges, district, approximate GPS, agency and photos.

These examples run the hosted [Bien'ici Scraper](https://apify.com/realrakhat/bienici-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~bienici-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"locations": ["Lyon", "75011"], "transaction": "buy", "propertyTypes": ["flat", "house"], "maxPrice": 400000, "minArea": 40, "maxItems": 1000}'
```

## Input

```json
{
  "locations": [
    "Lyon",
    "75011"
  ],
  "transaction": "buy",
  "propertyTypes": [
    "flat",
    "house"
  ],
  "maxPrice": 400000,
  "minArea": 40,
  "maxItems": 1000
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/bienici-scraper).

## What data you get

- 📍 **Just type a place**: `Lyon`, `75011`, `Bordeaux`, `Haute-Savoie` or a whole region. Or paste a search URL from bienici.com.
- 📚 **All ads, not just the first pages**: large searches are split by price automatically, so you get every ad (for example all 3,400+ flats and houses for sale in Lyon).
- 🔔 **Monitoring**: schedule it daily and get only **new ads and price changes** since the last run, plus a `priceHasDecreased` flag from the site.
- ⚡ **Fast and light**: no browser, no login, no proxy. About 300 ads per minute in our tests.
- 💰 **$1.20 per 1,000 ads**, platform usage included. The free $5 Apify credit covers about 4,000 ads.
- 🤖 **Ready for AI agents**: works as an MCP tool and via API, returns flat JSON.

## Output example

```json
{
  "id": "laforet-immo-facile-53045399",
  "title": "Appartement Paris 1 pièce(s) 29.57 m2",
  "transaction": "rent",
  "propertyType": "flat",
  "price": 1260,
  "pricePerSquareMeter": 43,
  "priceHasDecreased": false,
  "currency": "EUR",
  "surfaceArea": 29.57,
  "rooms": 1,
  "floor": 7,
  "floorsInBuilding": 8,
  "energyClass": "D",
  "energyValue": 212,
  "ghgClass": "D",
  "heating": "collectif",
  "elevator": true,
  "city": "Paris 11e",
  "postalCode": "75011",
  "district": "République - Saint-Ambroise",
  "latitude": 48.85881708600296,
  "longitude": 2.3733347788120285,
  "sellerType": "agency",
  "agencyName": "LAFORET SAINT AMBROISE",
  "publishedAt": "2026-11-27T18:47:15.067Z",
  "imageCount": 11,
  "url": "https://www.bienici.com/annonce/location/paris-11e/appartement/1piece/laforet-immo-facile-53045399"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/bienici-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/bienici-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
