# SAM.gov (US federal contracts) API: Python and JavaScript examples

SAM.gov Scraper collects US federal contract opportunities and contract awards from SAM.gov (formerly FedBizOpps / beta.SAM.gov), the official system where every US federal agency posts its solicitations. It returns clean, flat data: title, agency, solicitation number, notice type, NAICS code, PSC code, set-aside, response deadline, place of performance, description, attachment links, and for awards the winning company, UEI, contract number and award amount.

These examples run the hosted [SAM.gov Scraper](https://apify.com/realrakhat/sam-gov-scraper) on Apify and return clean JSON. No browser, no proxy setup, no HTML parsing on your side. The free Apify plan ($5 monthly credit) is enough to try it.

## Quick start

```bash
export APIFY_TOKEN=your_token   # Apify Console -> Settings -> API & Integrations
pip install apify-client && python example.py
# or
npm install apify-client && node example.mjs
```

Or with plain cURL (one call: starts the run, waits, returns the items):

```bash
curl -X POST "https://api.apify.com/v2/acts/realrakhat~sam-gov-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"noticeTypes": ["o", "k", "r"], "naicsCodes": ["541512", "541519"], "setAsides": ["SBA"], "postedWithinDays": 14, "onlyOpen": true, "includeDetails": true, "maxItems": 100}'
```

## Input

```json
{
  "noticeTypes": [
    "o",
    "k",
    "r"
  ],
  "naicsCodes": [
    "541512",
    "541519"
  ],
  "setAsides": [
    "SBA"
  ],
  "postedWithinDays": 14,
  "onlyOpen": true,
  "includeDetails": true,
  "maxItems": 100
}
```

All input options are described on the [actor page](https://apify.com/realrakhat/sam-gov-scraper).

## What data you get

- 🏛️ **All federal agencies**: DoD, Army, Navy, Air Force, DLA, VA, GSA, HHS, DHS, NASA and every other department that posts on SAM.gov.
- 🎯 **Filters that capture teams use**: keywords, notice types (solicitation, combined synopsis, sources sought, presolicitation, award), NAICS codes, set-asides (small business, 8(a), HUBZone, SDVOSB, WOSB), place of performance state, agency, only open for bids.
- 📎 **Full notice details**: full description text and direct download links to all attachments (RFQ, SOW, PWS, Q&A).
- 🏆 **Awards and competitors**: switch to *Award notices* to see who won, for how much, and under which contract number.
- 🔔 **Bid alerts**: schedule it daily and get **only new or updated notices**.
- ⚡ **Fast and reliable**: public SAM.gov endpoints, no browser, no login, no SAM.gov API key, no proxy.
- 💰 **$2 per 1,000 notices**, platform usage included. The free $5 Apify credit covers about 2,500 notices a month.

## Output example

```json
{
  "noticeId": "6e55f739c72346a4866e0191d8ae5217",
  "title": "CAPSCREWS",
  "solicitationNumber": "SPMY327Q2010",
  "noticeType": "Combined Synopsis/Solicitation",
  "noticeTypeCode": "k",
  "active": true,
  "department": "DEPT OF DEFENSE",
  "agency": "DEFENSE LOGISTICS AGENCY",
  "subTier": "DLA MARITIME",
  "office": "DLA MARITIME - PORTSMOUTH",
  "officeState": "NH",
  "publishedDate": "2026-11-25T20:24:40+00:00",
  "responseDeadline": "2026-12-08T08:00:00-05:00",
  "daysUntilDeadline": 9,
  "naicsCode": "332722",
  "pscCode": "5305",
  "setAside": "Total Small Business",
  "setAsideCode": "SBA",
  "placeOfPerformanceCity": "Kittery",
  "placeOfPerformanceState": "ME",
  "placeOfPerformanceCountry": "USA",
  "awardee": null,
  "awardAmount": null,
  "description": "This is a COMBINED SYNOPSIS/SOLICITATION for commercial items prepared in accordance with FAR part 12...",
  "attachments": [
    {
      "name": "SPMYM327Q2010 RFQ.docx",
      "type": ".docx",
      "url": "https://sam.gov/api/prod/opps/v3/opportunities/resources/files/7f456d8713f644eb9fb053fbca8ea228/download"
    }
  ],
  "parentNoticeId": "84791c4d993843e193683810b3ea8a94",
  "url": "https://sam.gov/opp/6e55f739c72346a4866e0191d8ae5217/view"
}
```

## Use it from AI agents and no-code tools

- **MCP** (Claude, Cursor, ChatGPT): `https://mcp.apify.com/?actors=realrakhat/sam-gov-scraper`
- **n8n, Make, Zapier**: use the Apify integration and pick `realrakhat/sam-gov-scraper`.
- **Schedules and alerts**: create a task on the actor page and schedule it daily.

## Files

- [`example.py`](example.py): Python
- [`example.mjs`](example.mjs): Node.js
