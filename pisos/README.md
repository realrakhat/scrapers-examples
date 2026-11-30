# pisos.com (Spain real estate) API: Python and JavaScript examples

Pisos.com Scraper is an unofficial pisos.com API for one of the largest Spanish real estate portals (sale and rent, flats, houses, penthouses, new developments, premises and garages). Type a city or province, or paste a pisos.com search URL, and get every ad as clean data: price, price per m², area, bedrooms, bathrooms, floor, neighbourhood, district, GPS, agency or private seller, photos, and with details on, built and usable area, condition, building age, community fees, energy class and consumption, orientation, elevator, terrace, heating and the full description.

These examples run the hosted [Pisos.com Scraper](https://apify.com/realrakhat/pisos-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~pisos-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"locations": ["Madrid Capital", "Valencia"], "transaction": "buy", "propertyType": "pisos", "maxPrice": 350000, "includeDetails": true, "maxItems": 500}'
```

## Input

```json
{
  "locations": [
    "Madrid Capital",
    "Valencia"
  ],
  "transaction": "buy",
  "propertyType": "pisos",
  "maxPrice": 350000,
  "includeDetails": true,
  "maxItems": 500
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/pisos-scraper).

## What data you get

- 📍 **Just type a place**: `Madrid Capital`, `Barcelona Capital`, `Valencia`, `Malaga`, `Marbella`, or paste any search URL with your filters.
- 🏙️ **All ads, not just the first pages**: pisos.com shows at most about 3,000 ads per search, so big searches are split by price automatically and merged without duplicates.
- 💶 **Price per m²** calculated for every ad, ready for valuation and yield analysis.
- 🔔 **Monitoring**: schedule it daily and get only **new ads and price drops**.
- ⚡ **Fast and light**: no browser, no login, no proxy. About 700 ads per minute without details.
- 💰 **$2 per 1,000 ads**, platform usage included. The free $5 Apify credit covers about 2,500 ads.
- 🤖 **Ready for AI agents**: works as an MCP tool and via API, returns flat JSON.

## Output example

```json
{
  "id": "66753956760.511768",
  "title": "Piso en calle de Josué Lillo",
  "transaction": "sale",
  "price": 275000,
  "pricePerSquareMeter": 4583,
  "areaM2": 60,
  "rooms": 2,
  "bathrooms": 1,
  "floor": "2ª planta",
  "neighbourhood": "San Diego",
  "district": "Puente de Vallecas",
  "city": "Madrid Capital",
  "latitude": 40.3847548,
  "longitude": -3.6695974,
  "sellerType": "agency",
  "agency": "INTEGRAToledo",
  "builtAreaM2": 60,
  "usableAreaM2": 50,
  "condition": "En buen estado",
  "age": "Más de 50 años",
  "communityFeesMonthly": 40,
  "terrace": true,
  "url": "https://www.pisos.com/comprar/piso-puente_de_vallecas_san_diego28053-66753956760_511768/"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/pisos-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/pisos-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
