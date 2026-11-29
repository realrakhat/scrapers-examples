# Himalayas, We Work Remotely, Jobicy & Working Nomads API: Python and JavaScript examples

Remote Jobs Scraper collects remote jobs from four boards with open feeds in one run: Himalayas, We Work Remotely, Jobicy and Working Nomads. It works as one remote jobs API: the same clean fields for every board, duplicates removed, and filters that matter for remote work: worldwide or country-restricted, allowed timezones, seniority, salary normalized to a yearly amount, tags and publication date.

These examples run the hosted [Remote Jobs Scraper](https://apify.com/realrakhat/remote-jobs-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~remote-jobs-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["python", "data engineer"], "sources": ["himalayas", "weworkremotely", "jobicy", "workingnomads"], "postedWithinDays": 2, "location": "Germany", "minYearlySalary": 60000, "maxItems": 500}'
```

## Input

```json
{
  "keywords": [
    "python",
    "data engineer"
  ],
  "sources": [
    "himalayas",
    "weworkremotely",
    "jobicy",
    "workingnomads"
  ],
  "postedWithinDays": 2,
  "location": "Germany",
  "minYearlySalary": 60000,
  "maxItems": 500
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/remote-jobs-scraper).

## What data you get

- **Recruiters and HR analysts**: which companies hire remotely, for which roles, at what salary.
- **Developers and AI apps**: structured remote jobs for agents, RAG pipelines and job-matching apps.

## Output example

```json
{
  "source": "Himalayas",
  "title": "Data Engineer – Databricks / Python / AWS",
  "company": "TECDATA ENGINEERING",
  "employmentType": "Full Time",
  "seniority": "Mid-level",
  "category": "Data Science",
  "worldwide": false,
  "locations": ["Spain"],
  "timezones": ["UTC+0", "UTC+1"],
  "salaryMin": 39000,
  "salaryMax": 39000,
  "salaryCurrency": "EUR",
  "salaryPeriod": "annual",
  "salaryYearlyMin": 39000,
  "salaryYearlyMax": 39000,
  "publishedAt": "2026-11-28T13:16:56.000Z",
  "url": "https://himalayas.app/companies/tecdata-engineering/jobs/data-engineer-databricks-python-aws"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/remote-jobs-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/remote-jobs-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
