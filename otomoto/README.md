# Otomoto, Autovit & Standvirtual API: Python and JavaScript examples

Otomoto Scraper is an unofficial Otomoto API that extracts car listings from the three biggest car marketplaces of OLX Group:

These examples run the hosted [Otomoto Scraper](https://apify.com/realrakhat/otomoto-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~otomoto-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls": [{"url": "https://www.otomoto.pl/osobowe/toyota/corolla?search%5Border%5D=created_at_first%3Adesc"}, {"url": "https://www.autovit.ro/autoturisme/dacia"}, {"url": "https://www.standvirtual.com/carros/bmw"}], "maxItemsPerSearch": 200, "includeDetails": false}'
```

## Input

```json
{
  "startUrls": [
    {
      "url": "https://www.otomoto.pl/osobowe/toyota/corolla?search%5Border%5D=created_at_first%3Adesc"
    },
    {
      "url": "https://www.autovit.ro/autoturisme/dacia"
    },
    {
      "url": "https://www.standvirtual.com/carros/bmw"
    }
  ],
  "maxItemsPerSearch": 200,
  "includeDetails": false
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/otomoto-scraper).

## What data you get

- 🇵🇱 [otomoto.pl](https://www.otomoto.pl) (Poland)
- 🇷🇴 [autovit.ro](https://www.autovit.ro) (Romania)
- 🇵🇹 [standvirtual.com](https://www.standvirtual.com) (Portugal)

Paste any search URL and get clean, structured data for every car: **make, model, version, year, mileage, fuel, gearbox, engine capacity and power, price, the portal's price rating (below / at / above market), recent price drops, city, dealer and photos**. Turn on *Include full details* to also get the description, color, body type, doors, seats, accident-free and service history flags, the full equipment list, all photos and the dealer's address.

- 🔗 **Any search URL** with the filters you set on the website, from any of the 3 sites.
- 📚 **All result pages** are collected, not only the first one.
- 🔔 **Monitoring mode**: only **new listings and price changes** since the previous run.
- ⚡ **Fast and cheap**: no browser, no login, no proxy.
- 💰 **$1.50 per 1,000 listings**, platform usage included.

## Output example

```json
{
  "id": "8097768660",
  "url": "https://www.standvirtual.com/carros/anuncio/bmw-116-ver-d-auto-ID8Q1pxV.html",
  "site": "standvirtual.com",
  "country": "pt",
  "title": "BMW 116 d Auto",
  "make": "BMW",
  "model": "116",
  "version": "d Auto",
  "year": 2022,
  "mileageKm": 51820,
  "fuelType": "Diesel",
  "gearbox": "Automática",
  "engineCapacityCm3": 1496,
  "enginePowerHp": 116,
  "price": 23490,
  "currency": "EUR",
  "priceIsGross": true,
  "priceEvaluation": "market_price",
  "priceDropPercent": null,
  "city": "Cete",
  "region": "Porto",
  "sellerType": "dealer",
  "dealerName": "Carby",
  "dealerWebsite": "https://carby.standvirtual.com",
  "isPromoted": false,
  "createdAt": "2026-11-24T01:21:16Z",
  "thumbnail": "https://ireland.apollo.olxcdn.com/v1/files/o0ovwyp9yaoq-STDVTLPT/image;s=640x480"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/otomoto-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/otomoto-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
