# Prozorro (Ukraine tenders) API: Python and JavaScript examples

Prozorro Scraper extracts Ukrainian public procurement tenders from Prozorro, the official e-procurement system of Ukraine, through its official open API. You get one clean row per tender: title, buyer and its EDRPOU code, expected value, bid deadline, CPV code (ДК 021:2015), region, procedure type, number of bids, winners and award value.

These examples run the hosted [Prozorro Scraper](https://apify.com/realrakhat/prozorro-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~prozorro-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"status": "open", "createdWithinDays": 3, "keywords": ["генератор", "інвертор"], "cpvCodes": ["31"], "regions": ["Київ"], "minValue": 100000, "skipDirectContracts": true, "maxItems": 100}'
```

## Input

```json
{
  "status": "open",
  "createdWithinDays": 3,
  "keywords": [
    "генератор",
    "інвертор"
  ],
  "cpvCodes": [
    "31"
  ],
  "regions": [
    "Київ"
  ],
  "minValue": 100000,
  "skipDirectContracts": true,
  "maxItems": 100
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/prozorro-scraper).

## What data you get

- 🔎 **Find tenders to bid on**: open tenders (enquiries and tendering) created in the last days, filtered by keywords, CPV codes, buyer region and minimum value.
- 🏆 **See who wins**: switch to *Completed* to get winning suppliers, their EDRPOU codes and award values.
- 🔔 **Tender alerts**: schedule it daily and get **only new tenders and changes** (status, value, deadline, winner).
- ⚡ **Official and reliable**: Prozorro's open API, no browser, no login, no proxy. About 100 detailed tenders in 15 seconds in our tests.
- 🛡️ **No personal data**: contact persons, phones, e-mails and individual entrepreneurs' names are removed.
- 💰 **$3 per 1,000 tenders**, platform usage included. The free $5 Apify credit covers about 1,600 tenders.

## Output example

```json
{
  "tenderId": "UA-2026-11-28-001127-a",
  "title": "Бензопили ланцюгові Dnipro-M NSG-52H",
  "status": "active.tendering",
  "procurementMethod": "priceQuotation",
  "category": "goods",
  "valueAmount": 91740,
  "currency": "UAH",
  "deadline": "2026-12-03T13:00:00+02:00",
  "cpvCode": "42650000-7",
  "cpvDescription": "Ручні інструменти пневматичні чи моторизовані",
  "buyerName": "В/ч А 2738",
  "buyerCode": "26621573",
  "buyerRegion": "Хмельницька область",
  "buyerKind": "defense",
  "awardedSuppliers": null,
  "createdAt": "2026-11-28T17:19:52+02:00",
  "url": "https://prozorro.gov.ua/tender/UA-2026-11-28-001127-a"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/prozorro-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/prozorro-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
