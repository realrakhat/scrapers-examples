// Blocket, FINN, Tori & DBA API example in Node.js: Blocket, FINN, Tori & DBA Scraper.
// Runs the hosted actor https://apify.com/realrakhat/nordic-marketplaces-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "startUrls": [
        {
            "url": "https://www.blocket.se/recommerce/forsale/search?q=cykel"
        },
        {
            "url": "https://www.finn.no/mobility/search/car?make=0.749"
        }
    ],
    "searchQueries": [
        "iphone 15"
    ],
    "sites": [
        "tori.fi",
        "dba.dk"
    ],
    "maxPrice": 10000,
    "maxItems": 1000
};

const run = await client.actor('realrakhat/nordic-marketplaces-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('nordic-marketplaces.json', JSON.stringify(items, null, 2));
