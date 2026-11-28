// Google Play API example in Node.js: Google Play Scraper.
// Runs the hosted actor https://apify.com/realrakhat/google-play-scraper
// Install: npm install apify-client   Run: APIFY_TOKEN=... node example.mjs
import { ApifyClient } from 'apify-client';
import { writeFileSync } from 'node:fs';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "apps": [
        "com.spotify.music",
        "https://play.google.com/store/apps/developer?id=Spotify+AB",
        "https://play.google.com/store/apps/category/FINANCE"
    ],
    "country": "us",
    "language": "en",
    "includeRelatedApps": false
};

const run = await client.actor('realrakhat/google-play-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`Got ${items.length} items`);
console.log(items.slice(0, 5));
writeFileSync('google-play.json', JSON.stringify(items, null, 2));
