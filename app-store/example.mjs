// Apple App Store API example in Node.js: App Store Scraper.
// Runs the hosted actor https://apify.com/realrakhat/app-store-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "apps": [
        "324684580",
        "https://apps.apple.com/us/developer/spotify/id324684583"
    ],
    "topCharts": [
        "top-paid"
    ],
    "country": "us"
};

const run = await client.actor('realrakhat/app-store-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('app-store.json', JSON.stringify(items, null, 2));
