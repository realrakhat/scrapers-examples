// TED (EU tenders) API example in Node.js: TED Tenders Scraper.
// Runs the hosted actor https://apify.com/realrakhat/ted-tenders-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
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
};

const run = await client.actor('realrakhat/ted-tenders-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('ted-tenders.json', JSON.stringify(items, null, 2));
