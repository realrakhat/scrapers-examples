// SAM.gov (US federal contracts) API example in Node.js: SAM.gov Scraper.
// Runs the hosted actor https://apify.com/realrakhat/sam-gov-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "noticeTypes": [
        "o",
        "k",
        "r"
    ],
    "naicsCodes": [
        "541512",
        "541519"
    ],
    "setAsides": [
        "SBA"
    ],
    "postedWithinDays": 14,
    "onlyOpen": true,
    "includeDetails": true,
    "maxItems": 100
};

const run = await client.actor('realrakhat/sam-gov-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('sam-gov.json', JSON.stringify(items, null, 2));
