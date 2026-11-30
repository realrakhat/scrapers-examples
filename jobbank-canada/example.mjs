// Job Bank Canada (jobbank.gc.ca) API example in Node.js: Job Bank Canada Scraper.
// Runs the hosted actor https://apify.com/realrakhat/jobbank-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "searchQueries": [
        "software developer",
        "data analyst"
    ],
    "provinces": [
        "ON",
        "BC"
    ],
    "postedWithinDays": 7,
    "includeDetails": true,
    "maxItems": 500
};

const run = await client.actor('realrakhat/jobbank-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('jobbank-canada.json', JSON.stringify(items, null, 2));
