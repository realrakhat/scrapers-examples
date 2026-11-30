# Job Bank Canada (jobbank.gc.ca) API: Python and JavaScript examples

Job Bank Canada Scraper is an unofficial Job Bank API for jobbank.gc.ca, the Government of Canada's national job board with jobs from employers and partner sites. Type keywords and provinces, or paste any Job Bank search URL with your filters, and get every job as clean data: title, employer, city, province, salary with a yearly equivalent, on site or hybrid, source, posting date, and with details on, NOC 2021 code, vacancies, hours per week, terms of employment, education, experience, languages, tasks, skills, benefits and who can apply.

These examples run the hosted [Job Bank Canada Scraper](https://apify.com/realrakhat/jobbank-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~jobbank-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchQueries": ["software developer", "data analyst"], "provinces": ["ON", "BC"], "postedWithinDays": 7, "includeDetails": true, "maxItems": 500}'
```

## Input

```json
{
  "searchQueries": [
    "software developer",
    "data analyst"
  ],
  "provinces": [
    "ON",
    "BC"
  ],
  "postedWithinDays": 7,
  "includeDetails": true,
  "maxItems": 500
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/jobbank-scraper).

## What data you get

- 🔎 **Keywords, provinces or search URLs**: `software developer`, `truck driver`, `cook`, or a NOC code like `21232`. Any filter from the site works through the URL (LMIA, salary, work setting, job source).
- 💵 **Salary normalized**: hourly, weekly, monthly or yearly pay converted to a yearly amount in CAD.
- 🧾 **Official job data**: NOC code, vacancies, hours, education and experience requirements from the Government of Canada job posting.
- 🔔 **Monitoring**: schedule it daily and get only **new jobs** since the last run.
- ⚡ **Fast and light**: no browser, no login, no proxy. About 1,500 jobs per minute without details.
- 💰 **$0.80 per 1,000 jobs**, platform usage included. The free $5 Apify credit covers about 6,000 jobs.
- 🤖 **Ready for AI agents**: works as an MCP tool and via API, returns flat JSON.

## Output example

```json
{
  "jobId": "50813655",
  "title": "software developer",
  "company": "E6 ASSET MANAGEMENT CORP.",
  "city": "Moncton",
  "provinceCode": "NB",
  "workplace": "On site",
  "salaryText": "$92,976.00 annually",
  "salaryYearlyMin": 92976,
  "salaryCurrency": "CAD",
  "postedAt": "2026-11-27",
  "source": "Job Bank",
  "nocCode": "21232",
  "vacancies": 1,
  "workHours": "40 hours per week",
  "employmentTerms": "Permanent employment, Full time",
  "languages": "English",
  "education": "Bachelor's degree, or equivalent experience, Computer science",
  "experience": "3 years to less than 5 years",
  "benefits": ["Dental plan", "Health care plan", "Bonus", "RRSP"],
  "whoCanApply": ["a Canadian citizen", "a permanent resident of Canada", "a temporary resident of Canada with a valid work permit"],
  "validThrough": "2026-12-18",
  "url": "https://www.jobbank.gc.ca/jobsearch/jobposting/50813655"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/jobbank-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/jobbank-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
