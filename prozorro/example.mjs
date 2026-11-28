// Prozorro (Ukraine tenders) API example in Node.js: Prozorro Scraper.
// Runs the hosted actor https://apify.com/realrakhat/prozorro-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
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
};

const run = await client.actor('realrakhat/prozorro-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('prozorro.json', JSON.stringify(items, null, 2));
