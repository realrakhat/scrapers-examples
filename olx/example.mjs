// OLX (Kazakhstan, Poland, Ukraine, Romania) API example in Node.js: OLX Scraper.
// Runs the hosted actor https://apify.com/realrakhat/olx-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "startUrls": [
        {
            "url": "https://www.olx.kz/elektronika/telefony-i-aksesuary/alma-ata/q-iphone/"
        }
    ],
    "searchQueries": [
        "toyota camry"
    ],
    "country": "kz",
    "maxItemsPerSearch": 200,
    "onlyNewListings": false
};

const run = await client.actor('realrakhat/olx-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('olx.json', JSON.stringify(items, null, 2));
