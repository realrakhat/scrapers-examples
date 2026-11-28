// Find a Tender & Contracts Finder (UK tenders) API example in Node.js: UK Tenders Scraper.
// Runs the hosted actor https://apify.com/realrakhat/uk-tenders-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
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
};

const run = await client.actor('realrakhat/uk-tenders-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('uk-tenders.json', JSON.stringify(items, null, 2));
