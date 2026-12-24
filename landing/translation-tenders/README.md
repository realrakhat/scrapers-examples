# Translation Tenders Weekly: landing page

The page at https://byrakhat.com/translation-tenders/ is built from the files in this folder. The page shows three to five tenders; the full list goes only to subscribers, so the week's full data is kept outside this public repository. Do not edit `site/translation-tenders/**/index.html` by hand: the next build overwrites it.

| File | What it holds |
|---|---|
| `tenders.json` | What the page shows: the featured tenders and the week's numbers. Written by `build.py --data`; do not edit by hand and never put the full list here |
| `i18n.json` | Page copy in six languages (en, fr, es, ru, zh, ar) with `{placeholders}` for numbers |
| `page.html` | Layout and styles, shared by all languages |

```
python3 build.py --data FILE  # new week: check the full data in FILE, rewrite tenders.json, build the live page
python3 build.py              # rebuild from tenders.json after a copy or layout change
python3 build.py --preview    # review copy: site/translation-tenders/preview/ (noindex)
```

`FILE` is the week's full data: every open tender, the removed notices and the run totals. It lives in the project's shared files as `tenders/landing-tenders-full.json` and must stay outside the repository; the build stops if it is inside, or if `tenders.json` contains a `tenders` list.

## Weekly update (Monday)

1. Run `realrakhat/ted-tenders-scraper` with `{"cpvCodes":["7953","7954"],"daysBack":45,"onlyOpen":true,"stage":"tender","language":"eng"}` and `realrakhat/uk-tenders-scraper` with the same codes, `daysBack` 35, `onlyOpen` true. The UK run takes about 15 minutes, so start it without waiting for the result.
2. In the full data file (not in this repository) update:
   - `checked` (run date), `week` (Monday to Friday just ended), `since`, `since_uk`
   - `source_run.notices` and `uk_run.notices`: how many notices each run returned
   - `tenders`: every notice an agency can bid on. Take `deadline`, `published`, `value` and `currency` from the run. Leave `value` out when the notice gives none or the currency is unclear; use `volume` for word or hour counts. Add `"source"` and `"url"` for UK notices. Mark a republished notice with `"republished": true` and move its older copy to `duplicates`.
   - `noise`: TED notices under the codes that buy something else. `uk_noise`: the same for the UK run.
   - `featured`: 3 to 5 ids for the cards. The first three also appear in the email preview.
   - `us_notices`: open SAM.gov notices for translation and interpreting.
   - `fx`: ECB reference rates for every non-EUR currency in the list.
3. Run `python3 build.py --data FILE`. It stops with a message if a tender is closed, a featured id is missing, or the counts do not add up to the run totals. Commit `tenders.json` and the rebuilt pages under `site/` (not `site/translation-tenders/preview/`); the full data file stays where it is.
4. Check that the examples in `why_a2` of `i18n.json` (trade missions, study trips, a museum audio guide) still describe this week's noise. If not, change them in all six languages.

Tender cards and the email preview stay in English in every language version, because the email itself is in English.

## Facts that live in the copy

`i18n.json` states where the two test agencies are (Finland and Ireland) and the price ($29 a month, 7 days free). `about` in the full data file holds the number of scrapers, the number of agencies, the date the first one joined and an optional `photo` path relative to `docs/translation-tenders/`.

## Search and AI-search files

The live build (`python3 build.py`, not `--preview`) also writes three files to `site/`, the root of byrakhat.com:

| File | What it is |
|---|---|
| `site/sitemap.xml` | The six language URLs with hreflang alternates; `lastmod` is the check date. Entries for pages this build does not make (the home page, `tender-bid/`) are kept as they are |
| `site/robots.txt` | Allows every crawler, AI search crawlers included, and points to the sitemap |
| `site/llms.txt` | A short plain-text description of the service with this week's numbers. Lines under "Pages" for the home page and `tender-bid/` are kept as they are |

Each page carries one schema.org JSON-LD graph (WebSite, WebPage, Person, Product with the $29 monthly Offer, FAQPage), built in `json_ld()` from the same copy and data as the visible page. There are no ratings or reviews in it, because there are none yet.

The site is served by Cloudflare from `site/` (see `wrangler.jsonc` in the repository root), so `robots.txt`, `sitemap.xml` and `llms.txt` sit at the host root, where crawlers look for them. The home page, `tender-bid/` and `404.html` in `site/` are not made by this build; it leaves them alone.

`site/translation-tenders/og.png` is the link preview image (1200x630). Its source is `og.html`; it has no weekly numbers, so it only needs a new render when the brand line or the price changes.

`docs/` is the old site on github.io. `docs/google18e9d1e7a3d2b907.html` proves ownership of that old site in Google Search Console (property `https://realrakhat.github.io/scrapers-examples/`). Do not delete it: the verification lapses without it.

## Visit counter

The page counts visits with Umami Cloud: no cookies, and it shows referrers and clicks. The hero, sample, bottom and sticky buttons and both payment buttons carry `data-umami-event` names (`cta-top`, `cta-sample`, `cta-bottom`, `cta-sticky`, `pay-card`, `pay-paypal`). A finished PayPal subscription sends `paid-paypal`. The build adds the script tag to every language from `UMAMI_ID` in `build.py`. Empty the id to switch the counter off.

## How the page uses the week's data

The look went live on 22 December 2026. Its copy sits in `i18n.json` under keys that start with `n_`, next to shared keys such as the price and the questions. Keys of the earlier look that the page no longer reads are still in the file.

- Hero email: the fourth and fifth featured tenders as two rows. Sample: the first three featured tenders in full.
- "TED lists N open notices": `raw`, `noise`, `dupes`, `from_ted` and `from_uk` from the run. A tile with a zero count is left out.
- One tender next to the yearly price: the featured tender named in `example_id` of the week's data. Without that key it is the second featured tender if it states a value, otherwise the first one that does. With no valued featured tender the block is left out.
- Questions: `n_faq_fit` shows first. `FAQ_MAIN` in `build.py` lists which of the `faq` entries show after it, by position. The rest sit under "More questions". Keep the order of `faq` or update `FAQ_MAIN`.
- What a subscriber gets: the first email is the week's full list. After a reply with countries and language pairs, the Monday email holds only the tenders that fit. The headline, the first gain, `n_plan_1`, `n_plan_2` and `n_faq_fit` say this. Do not promise a number of fitting tenders.
- US notices: `us_notices` is not part of the count. The sample email names them as a separate block at the end, and the line is left out when the number is 0.

