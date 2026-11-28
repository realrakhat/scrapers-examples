// MyCareersFuture (Singapore jobs) API example in Node.js: MyCareersFuture Scraper.
// Runs the hosted actor https://apify.com/realrakhat/mycareersfuture-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "searchQueries": [
        "data analyst",
        "software engineer"
    ],
    "categories": [
        "Information Technology"
    ],
    "employmentTypes": [
        "Full Time"
    ],
    "minSalary": 6000,
    "postedWithinDays": 7,
    "includeDescription": false,
    "maxItems": 100
};

const run = await client.actor('realrakhat/mycareersfuture-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('mycareersfuture.json', JSON.stringify(items, null, 2));
