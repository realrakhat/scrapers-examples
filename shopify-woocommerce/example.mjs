// Shopify & WooCommerce stores API example in Node.js: Shopify & WooCommerce Products Scraper.
// Runs the hosted actor https://apify.com/realrakhat/shop-products-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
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
};

const run = await client.actor('realrakhat/shop-products-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('shopify-woocommerce.json', JSON.stringify(items, null, 2));
