// Yahoo Auctions Japan (ヤフオク) API example in Node.js: Yahoo Auctions Japan Scraper.
// Runs the hosted actor https://apify.com/realrakhat/yahoo-auctions-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "searchQueries": [
        "seiko 5",
        "ポケモンカード"
    ],
    "minPrice": 3000,
    "maxPrice": 50000,
    "maxItems": 1000
};

const run = await client.actor('realrakhat/yahoo-auctions-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('yahoo-auctions.json', JSON.stringify(items, null, 2));
