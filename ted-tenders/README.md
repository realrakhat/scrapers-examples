# TED (EU tenders) API: Python and JavaScript examples

TED Tenders Scraper extracts European public procurement notices from TED (Tenders Electronic Daily), the online supplement to the Official Journal of the EU, through the official TED Search API. TED publishes every above-threshold public tender of the 27 EU countries plus EEA and others: about 2,500 to 3,500 notices every working day. You get one clean row per notice: title, buyer, country, estimated value, bid deadline, CPV codes, procedure, place of performance (NUTS), and for awards the winners, award value and award date.

These examples run the hosted [TED Tenders Scraper](https://apify.com/realrakhat/ted-tenders-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~ted-tenders-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"stage": "tender", "daysBack": 7, "countries": ["DEU", "AUT", "NLD"], "cpvCodes": ["72", "48"], "minValue": 200000, "onlyOpen": true, "language": "eng", "maxItems": 100}'
```

## Input

```json
{
  "stage": "tender",
  "daysBack": 7,
  "countries": [
    "DEU",
    "AUT",
    "NLD"
  ],
  "cpvCodes": [
    "72",
    "48"
  ],
  "minValue": 200000,
  "onlyOpen": true,
  "language": "eng",
  "maxItems": 100
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/ted-tenders-scraper).

## What data you get

- 🎯 **Filters bid teams need**: buyer countries, CPV codes, keywords, minimum value, only notices still open for bids.
- 🏆 **Award notices**: who won which public contract, for how much, company size of the winner.
- 🔔 **Tender alerts**: schedule it daily and get **only new or updated notices**.
- 🌍 **Multilingual**: title and description in English when available, otherwise in the original language.
- ⚡ **Official and reliable**: TED's public API, no browser, no login, no API key, no proxy. 300 notices in about 20 seconds in our tests.
- 💰 **$3 per 1,000 notices**, platform usage included. The free $5 Apify credit covers about 1,600 notices.

## Output example

```json
{
  "publicationNumber": "820479-2026",
  "noticeType": "cn-standard",
  "title": "Betrieb einer Virtual Private Cloud inklusive Anwendungsbetrieb für die IHK zu Leipzig",
  "buyerName": "Industrie- und Handelskammer zu Leipzig",
  "buyerCountry": "DEU",
  "estimatedValue": 896000,
  "currency": "EUR",
  "deadline": "2026-12-31",
  "cpvCodes": ["72000000", "72212780"],
  "contractNature": "services",
  "procedureType": "open",
  "placeOfPerformance": "DED51",
  "publicationDate": "2026-11-26",
  "url": "https://ted.europa.eu/en/notice/-/detail/820479-2026",
  "pdfUrl": "https://ted.europa.eu/en/notice/820479-2026/pdf"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/ted-tenders-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/ted-tenders-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
