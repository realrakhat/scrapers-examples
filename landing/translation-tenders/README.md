# Translation Tenders Weekly: landing page

The page at https://realrakhat.github.io/scrapers-examples/translation-tenders/ is built from three files in this folder. Do not edit `docs/translation-tenders/**/index.html` by hand: the next build overwrites it.

| File | What it holds |
|---|---|
| `tenders.json` | The week's data: tenders, check date, removed notices, facts about the author |
| `i18n.json` | Page copy in six languages (en, fr, es, ru, zh, ar) with `{placeholders}` for numbers |
| `page.html` | Layout and styles, shared by all languages |

```
python3 build.py             # live page: docs/translation-tenders/ and fr/ es/ ru/ zh/ ar/
python3 build.py --preview   # review copy: docs/translation-tenders/preview/ (noindex)
```

## Weekly update (Monday)

1. Run `realrakhat/ted-tenders-scraper` with `{"cpvCodes":["7953","7954"],"daysBack":45,"onlyOpen":true,"stage":"tender","language":"eng"}` and `realrakhat/uk-tenders-scraper` with the same codes, `daysBack` 35, `onlyOpen` true. The UK run takes about 15 minutes, so start it without waiting for the result.
2. In `tenders.json` update:
   - `checked` (run date), `week` (Monday to Friday just ended), `since`, `since_uk`
   - `source_run.notices` and `uk_run.notices`: how many notices each run returned
   - `tenders`: every notice an agency can bid on. Take `deadline`, `published`, `value` and `currency` from the run. Leave `value` out when the notice gives none or the currency is unclear; use `volume` for word or hour counts. Add `"source"` and `"url"` for UK notices. Mark a republished notice with `"republished": true` and move its older copy to `duplicates`.
   - `noise`: TED notices under the codes that buy something else. `uk_noise`: the same for the UK run.
   - `featured`: 3 to 5 ids for the cards. The first three also appear in the email preview.
   - `us_notices`: open SAM.gov notices for translation and interpreting.
   - `fx`: ECB reference rates for every non-EUR currency in the list.
3. Run `python3 build.py`. It stops with a message if a tender is closed, a featured id is missing, or the counts do not add up to the run totals.
4. Check that the examples in `why_a2` of `i18n.json` (trade missions, study trips, a museum audio guide) still describe this week's noise. If not, change them in all six languages.

Tender cards, the email preview and the full list stay in English in every language version, because the email itself is in English.

## Facts that live in the copy

`i18n.json` states where the two test agencies are (Finland and Ireland) and the price ($29 a month, 7 days free). `about` in `tenders.json` holds the number of scrapers, the number of agencies, the date the first one joined and an optional `photo` path relative to `docs/translation-tenders/`.

## Search and AI-search files

The live build (`python3 build.py`, not `--preview`) also writes three files to `docs/`, the site root:

| File | What it is |
|---|---|
| `docs/sitemap.xml` | The six language URLs with hreflang alternates; `lastmod` is the check date |
| `docs/robots.txt` | Allows every crawler, AI search crawlers included, and points to the sitemap |
| `docs/llms.txt` | A short plain-text description of the service with this week's numbers |

Each page carries one schema.org JSON-LD graph (WebSite, WebPage, Person, Product with the $29 monthly Offer, FAQPage), built in `json_ld()` from the same copy and data as the visible page. There are no ratings or reviews in it, because there are none yet.

On github.io this is a project site, so crawlers do not read `robots.txt` and `llms.txt` at `/scrapers-examples/`; they only look at the host root. With no root `robots.txt` nothing is blocked. Both files start to work as soon as the site gets its own domain.

`docs/translation-tenders/og.png` is the link preview image (1200x630). Its source is `og.html`; it has no weekly numbers, so it only needs a new render when the brand line or the price changes.

`docs/google18e9d1e7a3d2b907.html` proves ownership of the site in Google Search Console (property `https://realrakhat.github.io/scrapers-examples/`). Do not delete it: the verification lapses without it.
