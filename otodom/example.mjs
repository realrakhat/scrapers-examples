// Otodom, Storia.ro & Imovirtual API example in Node.js: Otodom Scraper.
// Runs the hosted actor https://apify.com/realrakhat/otodom-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "startUrls": [
        {
            "url": "https://www.otodom.pl/pl/wyniki/sprzedaz/mieszkanie/mazowieckie/warszawa/warszawa/warszawa?by=LATEST&direction=DESC"
        },
        {
            "url": "https://www.storia.ro/ro/rezultate/vanzare/apartament/bucuresti"
        },
        {
            "url": "https://www.imovirtual.com/pt/resultados/comprar/apartamento/lisboa"
        }
    ],
    "maxItemsPerSearch": 200,
    "includeDetails": false
};

const run = await client.actor('realrakhat/otodom-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('otodom.json', JSON.stringify(items, null, 2));
