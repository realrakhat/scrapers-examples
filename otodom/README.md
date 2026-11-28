# Otodom, Storia.ro & Imovirtual API: Python and JavaScript examples

Otodom Scraper is an unofficial Otodom API that extracts real estate listings from the three biggest property portals of OLX Group:

These examples run the hosted [Otodom Scraper](https://apify.com/realrakhat/otodom-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~otodom-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls": [{"url": "https://www.otodom.pl/pl/wyniki/sprzedaz/mieszkanie/mazowieckie/warszawa/warszawa/warszawa?by=LATEST&direction=DESC"}, {"url": "https://www.storia.ro/ro/rezultate/vanzare/apartament/bucuresti"}, {"url": "https://www.imovirtual.com/pt/resultados/comprar/apartamento/lisboa"}], "maxItemsPerSearch": 200, "includeDetails": false}'
```

## Input

```json
{
  "startUrls": [
    {
      "url": "https://www.otodom.pl/pl/wyniki/sprzedaz/mieszkanie/mazowieckie/warszawa/warszawa/warszawa?by=LATEST&direction=DESC"
    },
    {
      "url": "https://www.storia.ro/ro/rezultate/vanzare/apartament/bucuresti"
    },
    {
      "url": "https://www.imovirtual.com/pt/resultados/comprar/apartamento/lisboa"
    }
  ],
  "maxItemsPerSearch": 200,
  "includeDetails": false
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/otodom-scraper).

## What data you get

- 🇵🇱 [otodom.pl](https://www.otodom.pl) (Poland)
- 🇷🇴 [storia.ro](https://www.storia.ro) (Romania)
- 🇵🇹 [imovirtual.com](https://www.imovirtual.com) (Portugal)

Paste any search URL and get clean, structured data for every flat, house, plot, room or commercial property: **price, price per m², area, rooms, floor, monthly fee, city, district, agency or developer, photos and dates**. Turn on *Include full details* to also get the description, all attributes (year built, heating, condition, parking…), amenities and coordinates.

- 🔗 **Any search URL** with the filters you set on the website, from any of the 3 sites.
- 📚 **No result cap**: every page of results is collected.
- 🔔 **Monitoring mode**: only **new listings and price changes** since the previous run.
- ⚡ **Fast and cheap**: no browser, no login, no proxy.
- 💰 **$1.50 per 1,000 listings**, platform usage included.

## Output example

```json
{
  "id": 68545131,
  "url": "https://www.otodom.pl/pl/oferta/dwustronne-z-garderoba-i-duzym-balkonem-ID4DBID",
  "site": "otodom.pl",
  "country": "pl",
  "title": "Dwustronne, z garderobą i dużym balkonem.",
  "propertyType": "flat",
  "transaction": "sell",
  "price": 635000,
  "currency": "PLN",
  "pricePerSqm": 11869.16,
  "monthlyFee": 888,
  "areaSqm": 53.5,
  "rooms": 2,
  "floor": 1,
  "province": "mazowieckie",
  "city": "Warszawa",
  "district": "Białołęka",
  "street": "ul. Żeglugi Wiślanej",
  "sellerType": "agency",
  "companyName": "ForHouse Nieruchomości",
  "tags": ["BALCONY", "PARKING_SPOT", "SECURE_BUILDING"],
  "createdAt": "2026-10-20T06:20:34+00:00",
  "photoCount": 16,
  "thumbnail": "https://ireland.apollo.olxcdn.com/v1/files/…/image"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/otodom-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/otodom-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
