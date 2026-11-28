# OLX (Kazakhstan, Poland, Ukraine, Romania) API: Python and JavaScript examples

OLX Scraper is an unofficial OLX API that extracts classified listings from 7 OLX websites: 🇰🇿 [olx.kz](https://www.olx.kz) (Kazakhstan), 🇵🇱 [olx.pl](https://www.olx.pl) (Poland), 🇺🇦 [olx.ua](https://www.olx.ua) (Ukraine), 🇷🇴 [olx.ro](https://www.olx.ro) (Romania), 🇵🇹 [olx.pt](https://www.olx.pt) (Portugal), 🇧🇬 [olx.bg](https://www.olx.bg) (Bulgaria) and 🇺🇿 [olx.uz](https://www.olx.uz) (Uzbekistan).

These examples run the hosted [OLX Scraper](https://apify.com/realrakhat/olx-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~olx-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls": [{"url": "https://www.olx.kz/elektronika/telefony-i-aksesuary/alma-ata/q-iphone/"}], "searchQueries": ["toyota camry"], "country": "kz", "maxItemsPerSearch": 200, "onlyNewListings": false}'
```

## Input

```json
{
  "startUrls": [
    {
      "url": "https://www.olx.kz/elektronika/telefony-i-aksesuary/alma-ata/q-iphone/"
    }
  ],
  "searchQueries": [
    "toyota camry"
  ],
  "country": "kz",
  "maxItemsPerSearch": 200,
  "onlyNewListings": false
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/olx-scraper).

## What data you get

Paste any OLX search URL or type keywords, and get clean, structured data for every listing: **title, price, currency, previous price, all attributes (brand, model, condition, rooms, area, mileage…), category, city, district, seller type, photos and dates**. Download it as JSON, CSV, Excel or HTML, or call it via API.

- 🔗 **Any OLX search URL** with the filters you set on the website, or just keywords.
- 🔔 **Monitoring mode**: only **new listings and price changes** since the previous run.
- 📚 **Deep search**: goes beyond OLX's 1,000-results limit.
- ⚡ **Fast and cheap**: no browser, no login, no proxy. Thousands of listings per minute.
- 💰 **$1.50 per 1,000 listings**, platform usage included.

## Output example

```json
{
  "id": 403312308,
  "url": "https://www.olx.kz/d/obyavlenie/iphone-11-128gb-80-IDrifXe.html",
  "title": "iphone 11 128gb 80%",
  "country": "kz",
  "price": 15000,
  "currency": "KZT",
  "priceLabel": "15 000 тг.",
  "negotiable": true,
  "previousPrice": null,
  "attributes": {
    "mobile_phone_manufacturer": "Apple",
    "capacity": "128 Гб",
    "operating_system": "iOS",
    "state": "Б/у"
  },
  "categoryId": 85,
  "categoryType": "electronics",
  "region": "Алматинская область",
  "city": "Алматы",
  "district": "Бостандыкский район",
  "sellerType": "private",
  "companyName": null,
  "isPromoted": false,
  "createdAt": "2026-11-23T16:55:55+05:00",
  "refreshedAt": "2026-11-23T16:58:58+05:00",
  "photoCount": 1,
  "thumbnail": "https://frankfurt.apollo.olxcdn.com:443/v1/files/9wuvyesvacfk2-KZ/image;s=400x400",
  "description": "Продам Айфон 11 в отличном состоянии…",
  "source": "https://www.olx.kz/elektronika/telefony-i-aksesuary/alma-ata/q-iphone/",
  "scrapedAt": "2026-11-23T19:40:00.000Z"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/olx-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/olx-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
