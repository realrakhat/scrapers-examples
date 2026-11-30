// pisos.com (Spain real estate) API example in Node.js: Pisos.com Scraper.
// Runs the hosted actor https://apify.com/realrakhat/pisos-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "locations": [
        "Madrid Capital",
        "Valencia"
    ],
    "transaction": "buy",
    "propertyType": "pisos",
    "maxPrice": 350000,
    "includeDetails": true,
    "maxItems": 500
};

const run = await client.actor('realrakhat/pisos-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('pisos.json', JSON.stringify(items, null, 2));
