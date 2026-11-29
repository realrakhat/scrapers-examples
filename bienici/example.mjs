// Bien'ici (France real estate) API example in Node.js: Bien'ici Scraper.
// Runs the hosted actor https://apify.com/realrakhat/bienici-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "locations": [
        "Lyon",
        "75011"
    ],
    "transaction": "buy",
    "propertyTypes": [
        "flat",
        "house"
    ],
    "maxPrice": 400000,
    "minArea": 40,
    "maxItems": 1000
};

const run = await client.actor('realrakhat/bienici-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('bienici.json', JSON.stringify(items, null, 2));
