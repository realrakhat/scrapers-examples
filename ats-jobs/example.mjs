// Greenhouse, Lever, Ashby & 8 more ATS API example in Node.js: Greenhouse, Lever & Ashby Jobs Scraper.
// Runs the hosted actor https://apify.com/realrakhat/ats-jobs-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "companies": [
        "stripe",
        "https://jobs.lever.co/palantir",
        "https://jobs.ashbyhq.com/openai"
    ],
    "keywords": [
        "engineer",
        "data"
    ],
    "locations": [
        "remote",
        "london"
    ],
    "postedWithinDays": 30,
    "maxJobsPerCompany": 0
};

const run = await client.actor('realrakhat/ats-jobs-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('ats-jobs.json', JSON.stringify(items, null, 2));
