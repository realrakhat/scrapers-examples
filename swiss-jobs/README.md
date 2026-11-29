# jobs.ch, jobup.ch & JobScout24 (Swiss jobs) API: Python and JavaScript examples

Jobs.ch, Jobup.ch & JobScout24 Scraper is an unofficial jobs.ch API, jobup.ch API and JobScout24 API in one Actor. jobs.ch (German-speaking Switzerland), jobup.ch (French-speaking Switzerland) and JobScout24.ch are the biggest Swiss job boards. Type keywords or paste a search URL and get every job as clean data: title, company, workload % (Pensum), city, canton, coordinates, publication dates, and with details on, salary range in CHF, full description, employment type, number of openings and start date.

These examples run the hosted [Jobs.ch, Jobup.ch & JobScout24 Scraper](https://apify.com/realrakhat/swiss-jobs-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~swiss-jobs-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchQueries": ["data engineer", "software engineer"], "location": "Zürich", "sites": ["jobs.ch", "jobup.ch", "jobscout24.ch"], "postedWithinDays": 7, "includeDetails": true, "maxItems": 500}'
```

## Input

```json
{
  "searchQueries": [
    "data engineer",
    "software engineer"
  ],
  "location": "Zürich",
  "sites": [
    "jobs.ch",
    "jobup.ch",
    "jobscout24.ch"
  ],
  "postedWithinDays": 7,
  "includeDetails": true,
  "maxItems": 500
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/swiss-jobs-scraper).

## What data you get

- 🔎 **Keywords or search URLs**: `data engineer`, `Pflegefachfrau`, `comptable`, plus an optional location. All three sites in one run.
- 🧠 **Structured requirements from JobScout24**: short summary, responsibilities, hard and soft skills, languages, education and experience for every job, in English. Ready for matching and AI.
- 💶 **Salary range**: CHF minimum and maximum per year for most jobs (about 3 of 4 in our tests) when **job details** are on.
- 🔔 **Monitoring**: schedule it daily and get only **new jobs** since the last run.
- ⚡ **Fast and light**: no browser, no login, no proxy. About 1,000 jobs per minute without details.
- 💰 **$1.50 per 1,000 jobs**, platform usage included. The free $5 Apify credit covers about 3,300 jobs.
- 🤖 **Ready for AI agents**: works as an MCP tool and via API, returns flat JSON.

## Output example

```json
{
  "site": "jobs.ch",
  "jobId": "7a107624-df13-480b-a08a-022785fee387",
  "title": "Senior System Engineer (80–100%)",
  "company": "SVA Aargau",
  "workloadMin": 80,
  "workloadMax": 100,
  "city": "Aarau",
  "isPremium": true,
  "headhunterApplicationAllowed": false,
  "publishedAt": "2026-11-06T04:02:21+01:00",
  "url": "https://www.jobs.ch/en/vacancies/detail/7a107624-df13-480b-a08a-022785fee387/",
  "industry": "ICT System Engineer",
  "employmentType": "Permanent position",
  "salaryMin": 69067,
  "salaryMax": 109067,
  "salaryUnit": "YEAR",
  "salaryCurrency": "CHF",
  "openings": 4,
  "companyWebsite": "https://www.sva-ag.ch"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/swiss-jobs-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/swiss-jobs-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
