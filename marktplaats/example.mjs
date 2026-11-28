// Marktplaats & 2dehands API example in Node.js: Marktplaats & 2dehands Scraper.
// Runs the hosted actor https://apify.com/realrakhat/marktplaats-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "startUrls": [
        {
            "url": "https://www.marktplaats.nl/l/auto-s/volkswagen/"
        },
        {
            "url": "https://www.2dehands.be/q/fiets/"
        }
    ],
    "searchQueries": [
        "iphone 13"
    ],
    "site": "marktplaats",
    "minPrice": 100,
    "maxPrice": 25000,
    "maxItems": 500
};

const run = await client.actor('realrakhat/marktplaats-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('marktplaats.json', JSON.stringify(items, null, 2));
