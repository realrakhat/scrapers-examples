# UK Public Tenders Dataset: 1,372 open contract opportunities, CSV

UK public sector tenders on **Find a Tender** and **Contracts Finder** that were **open for bids on 7 Dec 2026** (deadline not passed), almost all published or updated between 7 Nov and 7 Dec 2026. Central government, councils, NHS, universities and other public bodies. One row per procurement (latest notice), 24 columns. Free to reuse with attribution (see [Source and licence](#source-and-licence)).

| File | Rows | Size |
|---|---|---|
| [`uk-open-tenders-sample.csv`](uk-open-tenders-sample.csv): newest 500 procurements, opens as a table in the browser | 500 | 231 KB |
| [`uk-open-tenders.csv.gz`](uk-open-tenders.csv.gz): all procurements | 1,372 | 141 KB |

This is a snapshot of 7 Dec 2026, and deadlines pass every day. **For today's open UK tenders, [run the UK Tenders Scraper on Apify](https://apify.com/realrakhat/uk-tenders-scraper?utm_source=github&utm_medium=dataset&utm_campaign=uk-tenders)**: filter by keyword, CPV code, value, region and buyer, get full descriptions, and receive only new notices on each run. Pay per result; the free Apify plan is enough to try it.

## Load it in one line

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/realrakhat/scrapers-examples/main/datasets/uk-tenders/uk-open-tenders.csv.gz", dtype={"mainCpv": str}, parse_dates=["publishedAt", "deadline"])
df[df.cpvDivision.str.startswith("72")].sort_values("deadline").head(20)  # IT services, closest deadline first
```

## What is inside

| CPV division | Open tenders |
|---|---|
| 45 Construction work | 243 |
| 85 Health and social work services | 137 |
| 79 Business services (legal, marketing, consulting) | 121 |
| 90 Sewage, refuse, cleaning, environment | 76 |
| 50 Repair and maintenance | 73 |
| 71 Architecture, engineering, inspection | 61 |
| 80 Education and training | 52 |
| 73 Research and development | 47 |

- Source: 1,310 from Find a Tender, 62 from Contracts Finder.
- Category: 899 services, 258 works, 215 goods.
- 1,074 procurements state a value. Median for the 1,071 in GBP: £500,000.
- 664 tenders close by 21 Dec 2026.

## Columns

| Column | Example | Meaning |
|---|---|---|
| `ocid` | `ocds-h6vhtk-07c869` | Open Contracting ID of the procurement, unique key |
| `noticeId` | `115371-2026` | ID of the latest notice on the source site |
| `source` | `Find a Tender` | Find a Tender or Contracts Finder |
| `publishedAt` | `2026-12-07T03:47:55Z` | When the latest notice was published, UTC |
| `deadline` | `2026-12-24T17:00:00Z` | Tender submission deadline, UTC. A few notices give only a date, stored as 00:00 UTC |
| `title` | `Survey and Coding Certification…` | Tender title |
| `buyerName` | `Home Office` | Contracting authority |
| `valueAmount` | `72000` | Estimated value. Empty when not given |
| `currency` | `GBP` | Currency. Empty when there is no value |
| `mainCpv` | `34511100` | Main CPV code. Read it as text to keep leading zeros |
| `cpvDivision` | `34 Transport equipment…` | First two CPV digits with the official label |
| `allCpvCodes` | `34511100; 50241100` | All CPV codes |
| `category` | `services` | `services`, `works` or `goods` |
| `procurementMethod` | `Open procedure` | Procedure, including the Procurement Act 2023 names |
| `contractStart`, `contractEnd` | `2027-01-04T00:00:00Z` | Planned contract period, UTC |
| `lotsCount` | `1` | Number of lots |
| `deliveryRegions` | `UK` | Delivery regions or postcodes |
| `buyerTown`, `buyerPostcode`, `buyerRegion` | `London`, `SW1P 4DF`, `UKI32` | Buyer's office address and ITL region |
| `buyerWebsite` | | Buyer's website |
| `noticeType` | `tender` | `tender`, `tenderUpdate` or `tenderAmendment` |
| `noticeUrl` | | Notice page with the full description and documents |

All list columns use `; ` as the separator.

## FAQ

**How is "open" defined?** The submission deadline is on or after 7 Dec 2026, the snapshot date.

**Why one row per procurement?** A buyer that changes a tender publishes an update notice. We keep only the latest notice for each `ocid`, so 1,517 notices became 1,372 rows.

**Why so few Contracts Finder notices?** Since the Procurement Act 2023 took effect in February 2025, most new UK tenders are published on Find a Tender.

**Where are the descriptions?** Free-text descriptions often name contact persons, so they are left out of this public file. They are on each notice page (`noticeUrl`) and in the scraper output.

**Can I get awarded contracts and suppliers?** Yes, with the scraper: set `stage` to `award`.

**Is there personal data?** No. There are no free-text descriptions, e-mails, phone numbers or names of contact persons. The buyer address is the office of a public body.

## Source and licence

Source: [Find a Tender](https://www.find-tender.service.gov.uk) and [Contracts Finder](https://www.contractsfinder.service.gov.uk). Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes made: fields selected and flattened from OCDS, one row per procurement, dates converted to UTC, zero values left empty, CPV division labels added, descriptions left out. This is not an official UK government product.

The code in this repository is MIT-licensed; this data is not.

Collected with the [UK Tenders Scraper](https://apify.com/realrakhat/uk-tenders-scraper?utm_source=github&utm_medium=dataset&utm_campaign=uk-tenders), which reads the official OCDS APIs of both services.
