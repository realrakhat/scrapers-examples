# Greenhouse, Lever, Ashby & 8 more ATS API: Python and JavaScript examples

ATS Jobs Scraper is an unofficial Greenhouse, Lever and Ashby jobs API. Enter company names or career page URLs and get every open job of those companies as clean, structured data, straight from the job board system (ATS) the company uses:

These examples run the hosted [Greenhouse, Lever & Ashby Jobs Scraper](https://apify.com/realrakhat/ats-jobs-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~ats-jobs-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies": ["stripe", "https://jobs.lever.co/palantir", "https://jobs.ashbyhq.com/openai"], "keywords": ["engineer", "data"], "locations": ["remote", "london"], "postedWithinDays": 30, "maxJobsPerCompany": 0}'
```

## Input

```json
{
  "companies": [
    "stripe",
    "https://jobs.lever.co/palantir",
    "https://jobs.ashbyhq.com/openai"
  ],
  "keywords": [
    "engineer",
    "data"
  ],
  "locations": [
    "remote",
    "london"
  ],
  "postedWithinDays": 30,
  "maxJobsPerCompany": 0
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/ats-jobs-scraper).

## What data you get

- 🌱 **Greenhouse** (boards.greenhouse.io, job-boards.greenhouse.io)
- 🎚️ **Lever** (jobs.lever.co, also the EU instance)
- 🟣 **Ashby** (jobs.ashbyhq.com)
- 🧩 **Workable** (apply.workable.com)
- 🇳🇱 **Recruitee** (company.recruitee.com)
- 🇩🇪 **Personio** (company.jobs.personio.de / .com)
- 🌬️ **Breezy HR** (company.breezy.hr)
- 🇸🇪 **Teamtailor** (company.teamtailor.com)
- 🧾 **Rippling** (ats.rippling.com)
- 💎 **Gem** (jobs.gem.com)
- 🎷 **JazzHR** (company.applytojob.com)

For every job you get the **title, department, team, location, remote / hybrid / onsite, employment type, salary range, posted date, job URL, apply URL and the full description**.

- 🔎 **Just type the company name**: `stripe`, `notion`, `figma`. The Actor finds the right job board for you.
- 🔗 **Or paste a URL**: a job board URL or the company's own careers page (the board embedded in it is detected).
- 💵 **Salary ranges**: from the ATS when the company publishes them, otherwise detected in the description (pay transparency ranges like `$140,000–$200,000`).
- 🔔 **Monitoring mode**: only **new jobs** since the previous run. Schedule it daily for a hiring feed.
- ⚡ **Fast and cheap**: official public job board endpoints, no browser, no login, no proxy. Most runs finish in seconds.
- 💰 **$2 per 1,000 jobs**, platform usage included, with discounts on paid Apify plans.

## Output example

```json
{
  "company": "Palantir",
  "companySlug": "palantir",
  "ats": "lever",
  "jobId": "4a9e0649-a925-4b25-914d-1eea058a3e01",
  "title": "Site Reliability Operations Analyst - Legal",
  "department": null,
  "team": "Legal",
  "location": "Washington, D.C.",
  "locations": ["Washington, D.C."],
  "country": "US",
  "isRemote": false,
  "workplaceType": "hybrid",
  "employmentType": "Full-time",
  "salaryMin": 93000,
  "salaryMax": 160000,
  "salaryCurrency": "USD",
  "salaryPeriod": "year",
  "salaryText": "$93,000 - $160,000",
  "postedAt": "2026-11-19T14:23:21.864Z",
  "url": "https://jobs.lever.co/palantir/4a9e0649-a925-4b25-914d-1eea058a3e01",
  "applyUrl": "https://jobs.lever.co/palantir/4a9e0649-a925-4b25-914d-1eea058a3e01/apply",
  "description": "A World-Changing Company. Palantir builds the world's leading software for data-driven decisions…"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/ats-jobs-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/ats-jobs-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
