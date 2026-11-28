# MyCareersFuture (Singapore jobs) API: Python and JavaScript examples

MyCareersFuture Scraper extracts Singapore job listings from MyCareersFuture.gov.sg, the official job portal of Workforce Singapore, where employers must post jobs under the Fair Consideration Framework. You get clean data for every job: title, company, UEN, salary range, employment type, position level, category, skills, district, number of applications, office location and posting date, optionally with job details: full description, years of experience, vacancies, expiry date and views.

These examples run the hosted [MyCareersFuture Scraper](https://apify.com/realrakhat/mycareersfuture-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~mycareersfuture-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchQueries": ["data analyst", "software engineer"], "categories": ["Information Technology"], "employmentTypes": ["Full Time"], "minSalary": 6000, "postedWithinDays": 7, "includeDescription": false, "maxItems": 100}'
```

## Input

```json
{
  "searchQueries": [
    "data analyst",
    "software engineer"
  ],
  "categories": [
    "Information Technology"
  ],
  "employmentTypes": [
    "Full Time"
  ],
  "minSalary": 6000,
  "postedWithinDays": 7,
  "includeDescription": false,
  "maxItems": 100
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/mycareersfuture-scraper).

## What data you get

- 💵 **Salary on almost every job**: MyCareersFuture shows salary ranges far more often than other job boards, which makes it the best public source of Singapore salary data.
- 🏢 **Company UEN**: the official business registration number of every employer, ready to match with ACRA or your CRM.
- 🎯 **Filters**: keywords, job categories, employment types, minimum salary, posted in the last N days.
- 🔔 **Monitoring**: schedule it daily and get **only new jobs** since the last run.
- ⚡ **Fast and reliable**: reads the portal's public search API, no browser, no login, no proxy. About 150 jobs in 10 seconds in our tests.
- 💰 **$1.50 per 1,000 jobs**, platform usage included. The free $5 Apify credit covers about 3,300 jobs.

## Output example

```json
{
  "jobId": "59b3c4181b9b9aca639a8884390ac378",
  "title": "Data Analyst",
  "company": "CONSTRUCTOR TECHNOLOGY PTE. LTD.",
  "companyUen": "202009595W",
  "salaryMin": 5000,
  "salaryMax": 8000,
  "salaryPeriod": "Monthly",
  "currency": "SGD",
  "employmentType": "Permanent, Full Time",
  "positionLevel": "Professional",
  "category": "Information Technology",
  "skills": ["Data Analysis", "Dashboards", "BigQuery", "R Programming"],
  "location": "D01 Marina, Raffles Place, People's Park, Cecil",
  "region": "Central",
  "applications": 0,
  "responsiveEmployer": true,
  "postalCode": "038988",
  "latitude": 1.29512778965533,
  "longitude": 103.859545797162,
  "postedDate": "2026-11-27",
  "minimumYearsExperience": 3,
  "numberOfVacancies": 2,
  "expiryDate": "2026-12-27",
  "originalPostingDate": "2026-06-30",
  "views": 1227,
  "ssocCode": "21222",
  "companyIndustry": "DEVELOPMENT OF SOFTWARE AND APPLICATIONS (EXCEPT GAMES AND CYBERSECURITY)",
  "status": "Re-open",
  "url": "https://www.mycareersfuture.gov.sg/job/information-technology/data-analyst-constructor-technology-59b3c4181b9b9aca639a8884390ac378"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/mycareersfuture-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/mycareersfuture-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
