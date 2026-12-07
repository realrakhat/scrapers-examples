# EU Public Tenders Dataset (TED): 26,486 open calls for tender, CSV

Open-procedure calls for tender published on **TED (Tenders Electronic Daily)**, the EU's official public procurement journal, from **9 Nov to 7 Dec 2026** whose tender deadline had **not passed on 7 Dec 2026**. Buyers from 40+ countries, one row per notice, 17 columns. Free to reuse with attribution (see [Source and licence](#source-and-licence)).

| File | Rows | Size |
|---|---|---|
| [`eu-open-tenders-sample.csv`](eu-open-tenders-sample.csv): newest 500 notices, opens as a table in the browser | 500 | 209 KB |
| [`eu-open-tenders.csv.gz`](eu-open-tenders.csv.gz): all notices | 26,486 | 3.1 MB |

This is a snapshot of 7 Dec 2026, and deadlines pass every day. **For today's open tenders, [run the TED Tenders Scraper on Apify](https://apify.com/realrakhat/ted-tenders-scraper?utm_source=github&utm_medium=dataset&utm_campaign=eu-tenders)**: filter by country, CPV code, keyword, value and deadline, get full descriptions, and receive only new notices on each run. Pay per result; the free Apify plan is enough to try it.

## Load it in one line

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/realrakhat/scrapers-examples/main/datasets/eu-tenders-ted/eu-open-tenders.csv.gz", dtype={"mainCpv": str})
df[df.cpvDivision.str.startswith("72")].sort_values("deadline").head(20)  # IT services, closest deadline first
```

## What is inside

| Buyer country | Open calls |
|---|---|
| Germany (DEU) | 4,904 |
| Poland (POL) | 3,463 |
| France (FRA) | 3,208 |
| Spain (ESP) | 2,083 |
| Italy (ITA) | 1,237 |
| Czechia (CZE) | 1,236 |
| Sweden (SWE) | 999 |
| Romania (ROU) | 958 |

| CPV division | Open calls |
|---|---|
| 45 Construction work | 4,894 |
| 33 Medical equipment, pharmaceuticals, personal care | 2,744 |
| 71 Architecture, engineering, inspection | 2,178 |
| 90 Sewage, refuse, cleaning, environment | 2,132 |
| 79 Business services (legal, marketing, consulting) | 1,394 |
| 34 Transport equipment | 1,323 |
| 50 Repair and maintenance | 1,258 |
| 72 IT services and software development | 1,142 |

- Contract type: 11,581 services, 9,357 supplies, 4,702 works, 846 mixed (for example `supplies; services`).
- 12,957 notices state an estimated value. Median for the 9,823 notices in EUR: €791,000.
- 13,073 calls close by 21 Dec 2026.

## Columns

| Column | Example | Meaning |
|---|---|---|
| `publicationNumber` | `850549-2026` | TED notice number, unique key |
| `publicationDate` | `2026-12-07` | Date published on TED |
| `deadline` | `2027-01-04` | Earliest tender deadline across lots. `2099-12-31` (15 notices) means no fixed deadline |
| `title` | `Tallinna kesklinna puude…` | Procedure title, in English when TED has it, otherwise in the buyer's language |
| `buyerName` | `Tallinna Kesklinna Valitsus` | Contracting authority. Joint procurements list several buyers |
| `buyerCountry` | `EST` | ISO 3166-1 alpha-3 code of the buyer's country, several for joint procurements |
| `estimatedValue` | `500000` | Estimated value, or the sum of lot values. Empty when not given |
| `currency` | `EUR` | Currency of the value. Empty when there is no value |
| `mainCpv` | `77340000` | Main CPV code. Read it as text to keep leading zeros |
| `cpvDivision` | `77 Agricultural, forestry, horticultural…` | First two CPV digits with the official label |
| `cpvCodes` | `77340000; 77211500` | All CPV codes |
| `contractNature` | `services` | `services`, `supplies`, `works` or a combination |
| `procedureType` | `open` | Procurement procedure |
| `placeOfPerformance` | `EE001` | NUTS region codes. `anyw` means anywhere, `anyw-eea` anywhere in the EEA |
| `noticeType` | `cn-standard` | eForms notice subtype (cn = contract notice) |
| `url` | | Notice page on TED, with the full description and documents |
| `pdfUrl` | | Official PDF of the notice |

All list columns use `; ` as the separator.

## FAQ

**How is "open" defined?** The tender deadline is on or after 7 Dec 2026, the snapshot date. Notices published before 9 Nov 2026 are not included.

**Why only open procedures?** Restricted, negotiated and competitive-dialogue notices give a deadline for requests to participate, not for tenders, so they don't pass the "deadline not passed" filter. The scraper returns them when `onlyOpen` is switched off.

**Can the same procedure appear twice?** Yes. There is one row per notice, and a buyer that corrects a call publishes a new notice. About 1,170 title, buyer and deadline combinations appear more than once.

**Why are many titles not in English?** TED publishes each notice in the buyer's language and adds an English title only for some of them.

**Where are the descriptions?** Free-text descriptions often name contact persons, so they are left out of this public file. They are on each notice page (`url`) and in the scraper output.

**Can I get award notices and winners?** Yes, with the scraper: set `stage` to `award`.

**Is there personal data?** No. E-mails, phone numbers and names of contact persons are removed from buyer names, and free-text descriptions are not included.

## Source and licence

Source: [TED](https://ted.europa.eu), © European Union. TED procurement notices may be reused for commercial and non-commercial purposes under the [Commission's reuse policy](https://ted.europa.eu/en/legal-notice) (Decision 2011/833/EU), provided the source is acknowledged. The Commission is not liable for any consequence of this reuse. Changes made: fields selected and flattened, lot values summed when no total is given, zero values left empty, CPV division labels added, contact details removed from buyer names, descriptions left out. This is not an official EU product.

The code in this repository is MIT-licensed; this data is not.

Collected with the [TED Tenders Scraper](https://apify.com/realrakhat/ted-tenders-scraper?utm_source=github&utm_medium=dataset&utm_campaign=eu-tenders), which reads the official TED Search API.
