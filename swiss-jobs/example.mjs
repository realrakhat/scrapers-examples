// jobs.ch, jobup.ch & JobScout24 (Swiss jobs) API example in Node.js: Jobs.ch, Jobup.ch & JobScout24 Scraper.
// Runs the hosted actor https://apify.com/realrakhat/swiss-jobs-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "searchQueries": [
        "data engineer",
        "software engineer"
    ],
    "location": "Zürich",
    "sites": [
        "jobs.ch",
        "jobup.ch",
        "jobscout24.ch"
    ],
    "postedWithinDays": 7,
    "includeDetails": true,
    "maxItems": 500
};

const run = await client.actor('realrakhat/swiss-jobs-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('swiss-jobs.json', JSON.stringify(items, null, 2));
