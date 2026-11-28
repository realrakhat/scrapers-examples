// Otomoto, Autovit & Standvirtual API example in Node.js: Otomoto Scraper.
// Runs the hosted actor https://apify.com/realrakhat/otomoto-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "startUrls": [
        {
            "url": "https://www.otomoto.pl/osobowe/toyota/corolla?search%5Border%5D=created_at_first%3Adesc"
        },
        {
            "url": "https://www.autovit.ro/autoturisme/dacia"
        },
        {
            "url": "https://www.standvirtual.com/carros/bmw"
        }
    ],
    "maxItemsPerSearch": 200,
    "includeDetails": false
};

const run = await client.actor('realrakhat/otomoto-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('otomoto.json', JSON.stringify(items, null, 2));
