// Himalayas, We Work Remotely, Jobicy & Working Nomads API example in Node.js: Remote Jobs Scraper.
// Runs the hosted actor https://apify.com/realrakhat/remote-jobs-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "keywords": [
        "python",
        "data engineer"
    ],
    "sources": [
        "himalayas",
        "weworkremotely",
        "jobicy",
        "workingnomads"
    ],
    "postedWithinDays": 2,
    "location": "Germany",
    "minYearlySalary": 60000,
    "maxItems": 500
};

const run = await client.actor('realrakhat/remote-jobs-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('remote-jobs.json', JSON.stringify(items, null, 2));
