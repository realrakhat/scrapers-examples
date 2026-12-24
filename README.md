# scrapers-examples

Ready-to-run **Python and JavaScript examples** for public data APIs: **government tenders, job postings, real estate, classifieds, cars, e-commerce prices and app stores**. Each folder has a working script, the input, an output example and a cURL one-liner.

Every example calls a hosted scraper on [Apify](https://apify.com/realrakhat), so you get clean JSON without running browsers, proxies or parsers yourself. Pay per result, and the free plan is enough to try.

| Category | Data source | Example | Hosted actor |
|---|---|---|---|
| Tenders | Find a Tender & Contracts Finder (UK tenders) | [`uk-tenders/`](uk-tenders/) | [Actor](https://apify.com/realrakhat/uk-tenders-scraper) |
| Tenders | TED (EU tenders) | [`ted-tenders/`](ted-tenders/) | [Actor](https://apify.com/realrakhat/ted-tenders-scraper) |
| Tenders | Prozorro (Ukraine tenders) | [`prozorro/`](prozorro/) | [Actor](https://apify.com/realrakhat/prozorro-scraper) |
| Tenders | SAM.gov (US federal contracts) | [`sam-gov/`](sam-gov/) | [Actor](https://apify.com/realrakhat/sam-gov-scraper) |
| Jobs | MyCareersFuture (Singapore jobs) | [`mycareersfuture/`](mycareersfuture/) | [Actor](https://apify.com/realrakhat/mycareersfuture-scraper) |
| Jobs | Greenhouse, Lever, Ashby & 8 more ATS | [`ats-jobs/`](ats-jobs/) | [Actor](https://apify.com/realrakhat/ats-jobs-scraper) |
| Jobs | Greenhouse, Lever, Ashby jobs by title and city | [n8n workflow](ats-jobs/README.md#new-jobs-in-an-n8n-data-table-every-morning) | [Actor](https://apify.com/realrakhat/ats-jobs-scraper) |
| Jobs | jobs.ch, jobup.ch & JobScout24 (Swiss jobs) | [`swiss-jobs/`](swiss-jobs/) | [Actor](https://apify.com/realrakhat/swiss-jobs-scraper) |
| Jobs | Himalayas, We Work Remotely, Jobicy & Working Nomads | [`remote-jobs/`](remote-jobs/) | [Actor](https://apify.com/realrakhat/remote-jobs-scraper) |
| Jobs | Job Bank Canada (jobbank.gc.ca) | [`jobbank-canada/`](jobbank-canada/) | [Actor](https://apify.com/realrakhat/jobbank-scraper) |
| Real estate | Bien'ici (France real estate) | [`bienici/`](bienici/) | [Actor](https://apify.com/realrakhat/bienici-scraper) |
| Real estate | pisos.com (Spain real estate) | [`pisos/`](pisos/) | [Actor](https://apify.com/realrakhat/pisos-scraper) |
| Real estate | Otodom, Storia.ro & Imovirtual | [`otodom/`](otodom/) | [Actor](https://apify.com/realrakhat/otodom-scraper) |
| Classifieds | Blocket, FINN, Tori & DBA | [`nordic-marketplaces/`](nordic-marketplaces/) | [Actor](https://apify.com/realrakhat/nordic-marketplaces-scraper) |
| Classifieds | Yahoo Auctions Japan (ヤフオク) | [`yahoo-auctions/`](yahoo-auctions/) | [Actor](https://apify.com/realrakhat/yahoo-auctions-scraper) |
| Classifieds | OLX (Kazakhstan, Poland, Ukraine, Romania) | [`olx/`](olx/) | [Actor](https://apify.com/realrakhat/olx-scraper) |
| Classifieds | Marktplaats & 2dehands | [`marktplaats/`](marktplaats/) | [Actor](https://apify.com/realrakhat/marktplaats-scraper) |
| Cars | Otomoto, Autovit & Standvirtual | [`otomoto/`](otomoto/) | [Actor](https://apify.com/realrakhat/otomoto-scraper) |
| E-commerce | Shopify & WooCommerce stores | [`shopify-woocommerce/`](shopify-woocommerce/) | [Actor](https://apify.com/realrakhat/shop-products-scraper) |
| Apps | Google Play | [`google-play/`](google-play/) | [Actor](https://apify.com/realrakhat/google-play-scraper) |
| Apps | Apple App Store | [`app-store/`](app-store/) | [Actor](https://apify.com/realrakhat/app-store-scraper) |

## Free datasets

No code needed: download a ready CSV of open public tenders.

- [EU public tenders (TED)](datasets/eu-tenders-ted/): 26,486 open calls for tender from 40+ countries, snapshot 7 Dec 2026.
- [UK public tenders](datasets/uk-tenders/): 1,372 open contract opportunities from Find a Tender and Contracts Finder, snapshot 7 Dec 2026.

## How to run any example

```bash
export APIFY_TOKEN=your_token      # free: Apify Console -> Settings -> API & Integrations
cd uk-tenders
pip install apify-client && python example.py
```

## Principles

- Only public data. Phone numbers and e-mails in descriptions are removed.
- robots.txt is respected, official APIs are preferred.
- Monitoring mode on most actors: daily runs return only new or changed items.

## Guides

- [UK public tenders as JSON with Python](https://dev.to/realrakhat/uk-public-tenders-as-json-with-python-find-a-tender-and-contracts-finder-api-guide-9bf)
- [Every open job from Greenhouse, Lever and Ashby with Python](https://dev.to/realrakhat/how-to-get-every-open-job-from-greenhouse-lever-and-ashby-with-python-no-login-no-scraping-of-48m0)
- [Track competitor prices on any Shopify store](https://dev.to/realrakhat/track-competitor-prices-on-any-shopify-store-with-python-and-get-alerts-only-when-something-4g0k)
- [Track App Store and Google Play top charts every day](https://dev.to/realrakhat/track-app-store-and-google-play-top-charts-every-day-with-python-and-spot-rising-apps-early-5dgc)

Questions or a site you need? Open an issue.

License: MIT for the code. The data in [`datasets/`](datasets/) keeps the licence of its source (see each folder).
