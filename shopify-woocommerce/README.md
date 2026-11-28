# Shopify & WooCommerce stores API: Python and JavaScript examples

Shopify & WooCommerce Products Scraper is an unofficial Shopify products API and WooCommerce products API in one Actor. Paste the URL of any online store built on Shopify or WooCommerce and get every product with its price, sale price, currency, stock status, variants, SKU, brand, type, tags and images.

These examples run the hosted [Shopify & WooCommerce Products Scraper](https://apify.com/realrakhat/shop-products-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~shop-products-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls": [{"url": "https://www.allbirds.com"}, {"url": "https://porterandyork.com"}], "maxProductsPerStore": 0, "includeDescription": false}'
```

## Input

```json
{
  "startUrls": [
    {
      "url": "https://www.allbirds.com"
    },
    {
      "url": "https://porterandyork.com"
    }
  ],
  "maxProductsPerStore": 0,
  "includeDescription": false
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/shop-products-scraper).

## Output example

```json
{
  "platform": "shopify",
  "store": "www.allbirds.com",
  "productId": "7215632482384",
  "title": "Men's Wool Runner NZ Waterproof - Natural Black (Natural Black Sole)",
  "url": "https://www.allbirds.com/products/mens-wool-runner-nz-waterproof-natural-black",
  "brand": "Allbirds",
  "productType": "Shoes",
  "price": 105,
  "priceMax": 105,
  "compareAtPrice": 150,
  "currency": "USD",
  "onSale": true,
  "available": true,
  "sku": "A12019M080",
  "variantsCount": 13,
  "variants": [
    { "id": "41315598073936", "title": "8", "sku": "A12019M080", "price": 105, "compareAtPrice": 150, "available": false, "options": ["8"] }
  ],
  "image": "https://cdn.shopify.com/s/files/1/1104/4168/files/A12019_25Q3_Wool-Runner-NZ-Waterproof-Natural-Black-Natural-Black-Sole_PDP_LEFT.png?v=1757523355",
  "updatedAt": "2026-11-24T06:43:25.000Z"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/shop-products-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/shop-products-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
