# Find a Tender & Contracts Finder (UK tenders) API: Python and JavaScript examples

UK Tenders Scraper collects UK public sector tenders and contract awards from the two official government portals, Find a Tender (FTS) and Contracts Finder, in one run. It reads their official OCDS APIs and returns clean, flat data: title, buyer, estimated value, bid deadline, CPV code, region, procedure, SME suitability, winning supplier and award value.

These examples run the hosted [UK Tenders Scraper](https://apify.com/realrakhat/uk-tenders-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~uk-tenders-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"sources": ["find-a-tender", "contracts-finder"], "stage": "tender", "daysBack": 7, "keywords": ["software", "cloud", "cyber"], "cpvCodes": ["72", "48"], "minValue": 100000, "onlyOpen": true, "maxItems": 100}'
```

## Input

```json
{
  "sources": [
    "find-a-tender",
    "contracts-finder"
  ],
  "stage": "tender",
  "daysBack": 7,
  "keywords": [
    "software",
    "cloud",
    "cyber"
  ],
  "cpvCodes": [
    "72",
    "48"
  ],
  "minValue": 100000,
  "onlyOpen": true,
  "maxItems": 100
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/uk-tenders-scraper).

## What data you get

- 🇬🇧 **Both portals in one place**: Find a Tender (all notices under the Procurement Act 2023 and above-threshold tenders) and Contracts Finder (lower-value contracts).
- 🎯 **Filters that bid teams need**: keywords, CPV codes, minimum value, only tenders still open for bids, open tenders or awarded contracts.
- 🔔 **Tender alerts**: schedule it daily and get **only new or changed notices** (new deadline, value, status or winner).
- 🏆 **Awards and competitors**: switch to *Awarded contracts* to see who wins which contracts and for how much.
- ⚡ **Fast and reliable**: official APIs, no browser, no login, no proxy. About 150 notices in 12 seconds in our tests.
- 💰 **$3 per 1,000 notices**, platform usage included. The free $5 Apify credit covers about 1,600 notices a month.

## Output example

```json
{
  "source": "Find a Tender",
  "stage": "tender",
  "noticeType": "tender",
  "title": "Strategic Development and Investment Partner Opportunity, Shawfield, Glasgow",
  "buyerName": "Clyde Gateway Developments Limited",
  "valueAmount": 50000000,
  "currency": "GBP",
  "deadline": "2027-01-08T12:00:00Z",
  "status": "active",
  "cpvCode": "70112000",
  "cpvDescription": "Development of non-residential real estate",
  "allCpvCodes": ["70112000"],
  "category": "services",
  "procurementMethod": "Competitive procedure with negotiation",
  "publishedAt": "2026-11-27T15:37:52Z",
  "contractDurationDays": 1080,
  "lotsCount": 1,
  "deliveryRegions": ["UKM95"],
  "buyerTown": "Glasgow",
  "buyerPostcode": "G40 2AJ",
  "buyerWebsite": "http://www.clydegateway.com",
  "awardedSuppliers": null,
  "noticeUrl": "https://www.find-tender.service.gov.uk/Notice/112723-2026",
  "noticeId": "112723-2026",
  "ocid": "ocds-h6vhtk-07c605"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/uk-tenders-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/uk-tenders-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
