#!/usr/bin/env python3
"""Build the Translation Tenders Weekly landing page in six languages.

Inputs:
  the week's full data  every open tender, the removed notices, the run totals. Subscribers pay
                        for this list, so the file is kept outside this public repository.
  tenders.json          what the page shows: the featured tenders and the week's numbers.
                        Written by this script from the full data; do not edit it by hand.
  i18n.json             page copy per language, with {placeholders} for the numbers
  page.html             the layout
  page-next.html        a redesign waiting for approval: only --preview builds it; the live
                        page keeps page.html. Going live = move it over page.html.

Every number on the page is computed here from the full data, so the headline, the tiles,
the cards and the six language versions cannot disagree. The build stops if the data does
not add up (closed tender, missing featured id, counts that do not match the run).

  python3 build.py --data FILE  -> new week: check FILE, rewrite tenders.json, build the live page
  python3 build.py              -> rebuild the live page from tenders.json (copy or layout changes)
  python3 build.py --preview    -> docs/translation-tenders/preview/ (not indexed, for review)
"""
import html
import json
import pathlib
import re
import sys
from datetime import date

HERE = pathlib.Path(__file__).resolve().parent
DOCS = HERE.parent.parent / "docs"
SITE = "https://realrakhat.github.io/scrapers-examples/"
LIVE = SITE + "translation-tenders/"
BRAND = "Translation Tenders Weekly"
PRICE, PRICE_SHORT = "29.00", "29"
YEAR_PRICE = "$" + str(int(PRICE_SHORT) * 12)   # a year of the list
# page-next.html shows the "n_faq_fit" question first, then these (by position in the i18n "faq"
# list: sources, services, when charged, how to stop); the rest sit under "More questions".
FAQ_MAIN = (3, 6, 7, 8)
UMAMI_ID = ""   # website id from cloud.umami.is; empty = no counter on the page
OG_LOCALES = {"en": "en_US", "fr": "fr_FR", "es": "es_ES", "ru": "ru_RU", "zh": "zh_CN", "ar": "ar_AR"}
SOON_DAYS = 10
EN_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
    "ru": ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"],
    "ar": ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"],
}
# code: (html lang, text direction, folder, name in the switcher)
LANGS = {
    "en": ("en", "ltr", "", "English"),
    "fr": ("fr", "ltr", "fr/", "Français"),
    "es": ("es", "ltr", "es/", "Español"),
    "ru": ("ru", "ltr", "ru/", "Русский"),
    "zh": ("zh-Hans", "ltr", "zh/", "中文"),
    "ar": ("ar", "rtl", "ar/", "العربية"),
}


def e(s):
    return html.escape(str(s), quote=True)


def d(iso):
    return date.fromisoformat(iso)


def loc_date(lang, iso, year=True):
    x = d(iso)
    if lang == "zh":
        return (f"{x.year}年" if year else "") + f"{x.month}月{x.day}日"
    m = MONTHS[lang][x.month - 1]
    day = "1er" if lang == "fr" and x.day == 1 else x.day
    core = f"{day} de {m}" if lang == "es" else f"{day} {m}"
    if not year:
        return core
    return f"{core} de {x.year}" if lang == "es" else f"{core} {x.year}"


def loc_total(lang, millions):
    zh = f"{millions / 100:g}亿欧元" if millions >= 100 else f"{millions * 100}万欧元"
    ar = f"{millions} {'ملايين' if 3 <= millions % 100 <= 10 else 'مليون'} يورو"
    return {
        "en": f"EUR {millions}M", "fr": f"{millions} M€", "es": f"{millions} M€",
        "ru": f"{millions} млн евро", "zh": zh, "ar": ar,
    }[lang]


def ru_from(iso):
    """'с 4 ноября', but 'со 2 ноября'"""
    return ("со " if d(iso).day == 2 else "с ") + loc_date("ru", iso, year=False)


def ru_plural(n, one, few, many):
    n10, n100 = n % 10, n % 100
    if n10 == 1 and n100 != 11:
        return one
    if 2 <= n10 <= 4 and not 12 <= n100 <= 14:
        return few
    return many


def ar_counted(n, plural_3_10, singular_11_up):
    """Arabic: 3 to 10 take the plural, 11 and above the singular."""
    return f"{n} {plural_3_10 if 3 <= n % 100 <= 10 else singular_11_up}"


def en_short(iso, year=True):
    x = d(iso)
    return f"{x.day} {EN_MONTHS[x.month - 1]}" + (f" {x.year}" if year else "")


def compact(n):
    """1450000 -> 1.45M, 574789 -> 575K, 4000000 -> 4M"""
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f}".rstrip("0").rstrip(".") + "M"
    if n >= 1_000:
        return f"{round(n / 1_000)}K"
    return str(round(n))


def value_text(t):
    if "value" in t:
        return "Value", f"{t['currency']} {compact(t['value'])}"
    if "volume" in t:
        return "Volume", t["volume"]
    return "Value", t.get("value_note", "not stated")


def url(t):
    return t.get("url") or f"https://ted.europa.eu/en/notice/-/detail/{t['id']}"


def french_spaces(s):
    """No-break spaces before : ; ? ! and typographic apostrophes, outside HTML tags."""
    parts = re.split(r"(<[^>]+>)", s)
    for i in range(0, len(parts), 2):
        t = parts[i].replace("'", "\u2019")
        for mark in (":", ";", "?", "!"):
            t = t.replace(f" {mark}", f"\u00a0{mark}")
        parts[i] = t.replace("29 $", "29\u00a0$").replace(" M€", "\u00a0M€")
    return "".join(parts)


def plain(s):
    """Copy as plain text for structured data: no tags, no entities."""
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def summarise(data):
    """Check the week's full data and reduce it to what the page shows."""
    checked = data["checked"]
    tenders = sorted(data["tenders"], key=lambda t: (t["deadline"], t["id"]))
    by_id = {t["id"]: t for t in tenders}
    fx = data["fx"]["per_eur"]
    n = len(tenders)
    noise, dupes = len(data["noise"]), len(data["duplicates"])
    uk_noise = len(data.get("uk_noise", []))
    raw = data["source_run"]["notices"]
    from_ted = sum(1 for t in tenders if "source" not in t)
    from_uk = n - from_ted

    problems = []
    if len(by_id) != n:
        problems.append("duplicate tender ids")
    problems += [f"{t['id']} closed on {t['deadline']}, before the check date" for t in tenders if t["deadline"] < checked]
    problems += [f"featured id {i} is not in tenders" for i in data["featured"] if i not in by_id]
    problems += [f"{t['id']}: no exchange rate for {t['currency']}" for t in tenders
                 if "value" in t and t["currency"] != "EUR" and t["currency"] not in fx]
    if raw != from_ted + noise + dupes:
        problems.append(f"TED run had {raw} notices, but tenders ({from_ted}) + noise ({noise}) + duplicates ({dupes}) = {from_ted + noise + dupes}")
    if data["uk_run"]["notices"] != from_uk + uk_noise:
        problems.append(f"UK run had {data['uk_run']['notices']} notices, but UK tenders ({from_uk}) + uk_noise ({uk_noise}) do not add up")
    if not 3 <= len(data["featured"]) <= 5:
        problems.append("featured must list 3 to 5 tenders")
    if problems:
        sys.exit("needs fixing:\n- " + "\n- ".join(problems))

    valued = [t for t in tenders if "value" in t]
    total_eur = sum(t["value"] / (1 if t["currency"] == "EUR" else fx[t["currency"]]) for t in valued)
    new = [t for t in tenders if data["week"]["from"] <= t["published"] <= data["week"]["to"] and not t.get("republished")]
    return {
        "_readme": "Written by build.py --data from the week's full data, which is kept outside this repository. "
                   "Holds only what the landing page shows. Do not edit by hand and do not add the full list here.",
        "checked": checked, "week": data["week"], "since": data["since"], "since_uk": data["since_uk"],
        "fx_date": data["fx"]["date"], "us_notices": data["us_notices"], "about": data["about"],
        "numbers": {
            "n": n, "from_ted": from_ted, "from_uk": from_uk, "valued": len(valued), "total_eur": round(total_eur),
            "millions": int(total_eur // 1_000_000),
            "new": len(new), "noise": noise, "uk_noise": uk_noise, "dupes": dupes, "raw": raw,
            "countries": len({t["country"] for t in tenders if t["country"] != "EU body"}),
            "eu_bodies": sum(1 for t in tenders if t["country"] == "EU body"),
        },
        "featured": [dict(by_id[i], **({"new_this_week": True} if by_id[i] in new else {})) for i in data["featured"]],
        # optional: the featured tender set next to the yearly price (page-next.html)
        **({"example_id": data["example_id"]} if data.get("example_id") else {}),
    }


def json_ld(lang, url, text, faq, checked, about):
    """schema.org graph: the page, the service and its price, the person who makes it, and the FAQ."""
    person = {"@type": "Person", "@id": LIVE + "#person", "name": "Rakhat Bugubayev", "jobTitle": "Independent developer",
              "url": "https://www.linkedin.com/in/realrakhat",
              "sameAs": ["https://www.linkedin.com/in/realrakhat", "https://apify.com/realrakhat", "https://github.com/realrakhat"]}
    if about.get("photo"):
        person["image"] = LIVE + about["photo"]
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": LIVE + "#website", "url": LIVE, "name": BRAND,
         "inLanguage": [hl for hl, _, _, _ in LANGS.values()], "publisher": {"@id": LIVE + "#person"}},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": plain(text["meta_title"]),
         "description": plain(text["meta_desc"]), "inLanguage": lang, "isPartOf": {"@id": LIVE + "#website"},
         "about": {"@id": LIVE + "#product"}, "dateModified": checked,
         "primaryImageOfPage": {"@type": "ImageObject", "url": LIVE + "og.png", "width": 1200, "height": 630}},
        person,
        {"@type": "Product", "@id": LIVE + "#product", "name": BRAND, "description": plain(text["og_desc"]),
         "category": "Weekly list of public tenders for translation and interpreting agencies", "image": LIVE + "og.png",
         "brand": {"@type": "Brand", "name": BRAND},
         "offers": {"@type": "Offer", "url": url + "#subscribe", "price": PRICE, "priceCurrency": "USD",
                    "availability": "https://schema.org/InStock", "description": plain(text["trial"]),
                    "seller": {"@id": LIVE + "#person"},
                    "priceSpecification": {"@type": "UnitPriceSpecification", "price": PRICE, "priceCurrency": "USD",
                                           "billingIncrement": 1, "unitCode": "MON"}}},
        {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": lang, "isPartOf": {"@id": url + "#webpage"}, "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]},
    ]}


def site_files(data, text, ctx):
    """sitemap.xml, robots.txt and llms.txt for the live site (docs/ is the site root)."""
    checked = data["checked"]
    urls = {hl: LIVE + f for hl, _, f, _ in LANGS.values()}
    alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{hl}" href="{u}"/>' for hl, u in urls.items())
    alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{LIVE}"/>'
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
               + "".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{checked}</lastmod>{alts}\n  </url>\n" for u in urls.values())
               + "</urlset>\n")
    (DOCS / "sitemap.xml").write_text(sitemap, encoding="utf-8")

    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
            "PerplexityBot", "Perplexity-User", "Google-Extended"]
    robots = ("# Every crawler may read this site, AI search crawlers included.\n"
              "User-agent: *\nAllow: /\n\n"
              + "".join(f"User-agent: {b}\n" for b in bots) + "Allow: /\n\n"
              + f"Sitemap: {SITE}sitemap.xml\n")
    (DOCS / "robots.txt").write_text(robots, encoding="utf-8")

    c = ctx
    llms = f"""# {BRAND}

> A paid weekly email for translation and interpreting agencies. It lists open public tenders from the EU, the UK and the US, each summarised in plain English with the buyer, the deadline and the value when the notice states one. ${PRICE_SHORT} a month, first 7 days free, no minimum term.

Facts as checked on {c["checked"]}:

- {c["n"]} translation and interpreting tenders were open: {c["from_ted"]} from TED and {c["from_uk"]} from UK Find a Tender, in {c["countries"]} countries and {c["eu_bodies"]} EU bodies.
- SAM.gov had {c["us"]} open US notices, which are not counted in the {c["n"]}.
- The {c["valued"]} tenders that state a clear value add up to {c["total"]}.
- {c["removed"]} notices filed under the same procurement codes (CPV 79530000 translation services and 79540000 interpretation services) were left out: they buy something else or are older copies of a tender.
- Sources: TED (EU and EEA, contracts above the EU thresholds), UK Find a Tender, Contracts Finder and SAM.gov. National portals below the EU thresholds are not covered.
- The email is in English and goes out every Monday.
- Price: ${PRICE_SHORT} a month. The first 7 days are free. Subscribers cancel in their PayPal or Gumroad account.
- Made by Rakhat Bugubayev, an independent developer who maintains {c["actors"]} public-data scrapers on Apify.

## Pages

""" + "".join(f"- [{name}]({LIVE}{f}): landing page with sample tenders, price and FAQ ({hl})\n" for hl, _, f, name in LANGS.values()) + f"""
## Contact

- [Rakhat Bugubayev on LinkedIn](https://www.linkedin.com/in/realrakhat)
- [Scrapers on Apify Store](https://apify.com/realrakhat)
"""
    (DOCS / "llms.txt").write_text(llms, encoding="utf-8")


def main():
    args, preview, source = sys.argv[1:], False, None
    while args:
        a = args.pop(0)
        if a == "--preview":
            preview = True
        elif a == "--data" and args:
            source = args.pop(0)
        elif a.startswith("--data=") and len(a) > 7:
            source = a[7:]
        else:
            sys.exit(f"build stopped: cannot read the argument {a!r}. Use --data FILE and/or --preview.")
    public = HERE / "tenders.json"
    if source:
        full = pathlib.Path(source).resolve()
        if DOCS.parent in full.parents:
            sys.exit(f"build stopped: {full} is inside the public repository. Keep the full list outside it.")
        data = summarise(json.loads(full.read_text(encoding="utf-8")))
        public.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    data = json.loads(public.read_text(encoding="utf-8"))
    if "tenders" in data:
        sys.exit("build stopped: tenders.json holds the full list, and this repository is public. "
                 "Move the file out of the repository and run: python3 build.py --data <file>")
    i18n = json.loads((HERE / "i18n.json").read_text(encoding="utf-8"))
    # A redesign waits in page-next.html: only --preview builds it, the live page keeps page.html
    # until the new look is approved. Going live = move page-next.html over page.html.
    nxt = preview and (HERE / "page-next.html").is_file()
    tpl = (HERE / ("page-next.html" if nxt else "page.html")).read_text(encoding="utf-8")
    checked = data["checked"]
    featured = data["featured"]
    num = data["numbers"]
    n, from_ted, from_uk = num["n"], num["from_ted"], num["from_uk"]
    noise, dupes, uk_noise, raw = num["noise"], num["dupes"], num["uk_noise"], num["raw"]
    removed = noise + dupes + uk_noise

    problems = [f"{t['id']} closed on {t['deadline']}, before the check date" for t in featured if t["deadline"] < checked]
    if not 3 <= len(featured) <= 5:
        problems.append("featured must list 3 to 5 tenders")
    keys = set(i18n["en"])
    problems += [f"i18n.json: {lang} differs from en in keys {sorted(keys ^ set(i18n[lang]))}" for lang in LANGS if set(i18n[lang]) != keys]
    if problems:
        sys.exit("needs fixing:\n- " + "\n- ".join(problems))

    millions = num["millions"]
    about = data["about"]

    # the sample of the email: always in English
    def chips(t):
        place = t["country"] + (f", {t['place']}" if t.get("place") else "")
        out = [f'<span class="chip">{e(place)}</span>']
        if (d(t["deadline"]) - d(checked)).days <= SOON_DAYS:
            out.append(f'<span class="chip soon">Closes {en_short(t["deadline"], year=False)}</span>')
        if t.get("new_this_week"):
            out.append('<span class="chip new">New this week</span>')
        elif t.get("republished"):
            out.append(f'<span class="chip">Republished {en_short(t["published"], year=False)}</span>')
        if t.get("tag"):
            out.append(f'<span class="chip">{e(t["tag"])}</span>')
        return "".join(out)

    cards, items, mail = [], [], []
    for t in featured:
        k, v = value_text(t)
        cards.append(
            f'      <article class="card" data-deadline="{t["deadline"]}">\n'
            f'        <div class="chips">{chips(t)}</div>\n'
            f'        <h3>{e(t["title"])}</h3>\n'
            f'        <div class="orig">{e(t["original"])}</div>\n'
            f'        <p>{e(t["summary"])}</p>\n'
            f'        <div class="facts"><span><span class="k">{k}</span><b>{e(v)}</b></span>'
            f'<span><span class="k">Deadline</span><b>{en_short(t["deadline"])}</b></span>'
            f'<a href="{e(url(t))}" rel="nofollow noopener">Official notice {e(t["id"])}</a></div>\n'
            f'      </article>')
        items.append(
            f'      <article class="item" data-deadline="{t["deadline"]}">\n'
            f'        <div>\n'
            f'          <div class="chips">{chips(t)}</div>\n'
            f'          <h3>{e(t["title"])}</h3>\n'
            f'          <div class="orig">{e(t["original"])}</div>\n'
            f'          <p>{e(t["summary"])}</p>\n'
            f'        </div>\n'
            f'        <div class="facts"><span class="f"><span class="k">{k}</span>'
            f'<b class="v{" long" if len(v) > 12 else ""}">{e(v)}</b></span>'
            f'<span class="f"><span class="k">Deadline</span><b class="v">{en_short(t["deadline"])}</b></span>'
            f'<a href="{e(url(t))}" rel="nofollow noopener">Official notice {e(t["id"])}</a></div>\n'
            f'      </article>')
    for t in featured[:3]:
        _, v = value_text(t)
        mail.append(f'            <div class="mail-item"><b>{e(t["title"])}</b>'
                    f'<span>{e(v)} · deadline {en_short(t["deadline"])}</span></div>')


    # page-next.html: the hero shows two tenders as rows of an email, the sample shows three in full,
    # and one tender with a stated value stands next to the yearly price.
    sample = items[:3]
    hero_src = featured[3:5] if len(featured) >= 5 else featured[-2:]
    hero = []
    for t in hero_src:
        _, v = value_text(t)
        hero.append(f'          <div class="hrow" data-deadline="{t["deadline"]}"><div class="chips">{chips(t)}</div>'
                    f'<b>{e(t["title"])}</b><span><strong>{e(v)}</strong> · deadline {en_short(t["deadline"])}</span></div>')
    valued = [t for t in featured if "value" in t]
    example = next((t for t in valued if t["id"] == data.get("example_id")), None)
    if example is None and len(featured) > 1 and "value" in featured[1]:
        example = featured[1]
    if example is None and valued:
        example = valued[0]
    roi = {}
    if example:
        roi = {"ROI_TITLE": e(example["title"]), "ROI_VALUE": e(value_text(example)[1]), 
               "ROI_DEADLINE": en_short(example["deadline"]), "ROI_URL": e(url(example)), "ROI_ID": e(example["id"]),
               "ROI_ISO": example["deadline"]}
    base = "translation-tenders/" + ("preview/" if preview else "")
    out_root = DOCS / base
    if about.get("photo") and not (DOCS / "translation-tenders" / about["photo"]).is_file():
        sys.exit(f"build stopped: photo {about['photo']} is not in docs/translation-tenders/")
    face = ('<img class="face" src="{src}" alt="Rakhat Bugubayev" width="96" height="96" loading="lazy" decoding="async">' if about.get("photo")
            else '<div class="face" aria-hidden="true">RB</div>')

    # Visit counter (Umami Cloud: no cookies, shows referrers and clicks on the payment buttons).
    # It stays off until UMAMI_ID holds the website id from the Umami account.
    analytics = (f'<script defer src="https://cloud.umami.is/script.js" data-website-id="{UMAMI_ID}"></script>\n'
                 if UMAMI_ID else "")

    for lang, (html_lang, direction, folder, _) in LANGS.items():
        s = i18n[lang]
        ctx = {
            "n": n, "total": loc_total(lang, millions), "checked": loc_date(lang, checked),
            "checked_short": loc_date(lang, checked, year=False), "valued": num["valued"], "removed": removed,
            "noise": noise, "noise_all": noise + uk_noise, "dupes": dupes, "raw": raw, "new": num["new"], "countries": num["countries"],
            "eu_bodies": num["eu_bodies"], "from_ted": from_ted, "from_uk": from_uk, "us": data["us_notices"],
            "fx_date": loc_date(lang, data["fx_date"]), "since": loc_date(lang, data["since"], year=False),
            "since_uk": loc_date(lang, data["since_uk"], year=False),
            "since_from": ru_from(data["since"]), "since_uk_from": ru_from(data["since_uk"]),
            "actors": about["actors"], "featured_n": len(featured),
            "open_tenders": ru_plural(n, "открытый тендер", "открытых тендера", "открытых тендеров"),
            "tenders_word": ru_plural(n, "тендер", "тендера", "тендеров"),
            "sample_n": len(sample), "waste": noise + dupes,
            "actors_word": ru_plural(about["actors"], "парсер", "парсера", "парсеров"),
            "n_tenders": ar_counted(n, "مناقصات", "مناقصة"),
            "actors_tools": ar_counted(about["actors"], "أدوات", "أداة"),
        }
        text = {k: v.format(**ctx) for k, v in s.items() if isinstance(v, str)}
        faq = [(q.format(**ctx), a.format(**ctx)) for q, a in s["faq"]]
        if lang == "fr":
            text = {k: french_spaces(v) for k, v in text.items()}
            faq = [(french_spaces(q), french_spaces(a)) for q, a in faq]
        # the new look adds one question about the full list and the list filtered for the agency
        fit = [tuple(french_spaces(x) if lang == "fr" else x for x in s["n_faq_fit"])] if nxt else []

        up = "../" if folder else ""
        switcher = "\n".join(
            f'        <a href="{up}{f or "./"}" hreflang="{hl}" lang="{hl}"' + (' aria-current="page"' if code == lang else "") + f'>{name}</a>'
            for code, (hl, _, f, name) in LANGS.items())
        hreflangs = "\n".join(f'<link rel="alternate" hreflang="{hl}" href="{SITE}{base}{f}">' for hl, _, f, _ in LANGS.values())
        hreflangs += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{base}">'
        structural = {
            "LANG": html_lang, "DIR": direction, "CANONICAL": SITE + base + folder, "HREFLANGS": hreflangs,
            "ROBOTS": ('<meta name="robots" content="noindex">\n' if preview else
                       '<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">\n'),
            "OG_LOCALE": OG_LOCALES[lang],
            "OG_LOCALE_ALT": "\n".join(f'<meta property="og:locale:alternate" content="{v}">'
                                       for k, v in OG_LOCALES.items() if k != lang),
            "OG_IMAGE": LIVE + "og.png",
            "SWITCHER": switcher, "N": n, "TOTAL": french_spaces(loc_total(lang, millions)),
            "TOTAL_EN": loc_total("en", millions), "REMOVED": removed, "MAIL_REST": n - len(mail),
            "MAIL_ITEMS": "\n".join(mail), "CARDS": "\n".join(sample if nxt else cards), "MORE": n - len(sample),
            "HERO_ITEMS": "\n".join(hero), "HERO_MORE": n - len(hero), "MAIL_DAY": en_short(checked, year=False),
            "RAW": raw, "FROM_TED": from_ted, "NOISE": noise, "DUPES": dupes, "YEAR_PRICE": YEAR_PRICE, **roi,
            "FAQ_MAIN": "\n".join(f"    <details><summary>{q}</summary><p>{a}</p></details>"
                                  for q, a in fit + [qa for i, qa in enumerate(faq) if i in FAQ_MAIN]),
            "US_BLOCK": (f' Plus {data["us_notices"]} open US federal notice{"" if data["us_notices"] == 1 else "s"} '
                         'from SAM.gov, in a separate block at the end.' if data["us_notices"] else ""),
            "FAQ_MORE": "\n".join(f"      <details><summary>{q}</summary><p>{a}</p></details>"
                                  for i, (q, a) in enumerate(faq) if i not in FAQ_MAIN),
            "ANALYTICS": analytics,
            "MAIL_CAPTION": f'        <p class="mail-caption">{text["mail_caption"]}</p>' if text["mail_caption"] else "",
            # the new look shows initials until a brighter photo arrives
            "FACE": ('<div class="face" aria-hidden="true">RB</div>' if nxt else
                     face.format(src=e(up + ("../" if preview else "") + about["photo"])) if about.get("photo") else face),
            "FIRST_JOINED": loc_date(lang, about["first_joined"], year=False), "AGENCIES": about["agencies"],
            "FAQ_HTML": "\n".join(f"    <details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq),
            "JSONLD": json.dumps(json_ld(html_lang, SITE + base + folder, text, fit + faq, checked, about),
                                 ensure_ascii=False, indent=1).replace("</", "<\\/"),
            "JS_STRINGS": json.dumps({k: text[k] for k in ("thanks_1", "thanks_2", "thanks_btn")}, ensure_ascii=False),
        }
        legend = [("noise", noise, text["n_pain_noise"]), ("dupes", dupes, text["n_pain_dupes"]),
                  ("real", from_ted, text["n_pain_real"] + (("。" if lang == "zh" else ". ") + text["n_pain_plus"] if from_uk else ""))]
        structural["SPLIT"] = "".join(f'<span class="{c}" style="flex:{v}"></span>' for c, v, _ in legend if v)
        structural["LEGEND"] = "\n".join(f'      <div class="{c}"><b>{v}</b><span>{label}</span></div>' for c, v, label in legend if v)
        page = tpl
        if not roi:   # no featured tender states a value this week: the comparison block is left out
            page = re.sub(r"<!--roi-->.*?<!--/roi-->\n?", "", page, flags=re.S)
        for key, val in structural.items():
            page = page.replace("{{" + key + "}}", str(val))
        for key, val in text.items():
            # meta tags sit inside double-quoted attributes
            page = page.replace('"{{' + key + '}}"', '"' + val.replace('"', "&quot;") + '"').replace("{{" + key + "}}", val)
        if "{{" in page:
            sys.exit(f"{lang}: unfilled token " + page[page.index("{{"):][:40])
        out = out_root / folder / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        if lang == "en" and not preview:
            site_files(data, text, ctx)

    print(f"{out_root.relative_to(DOCS.parent)}: {len(LANGS)} languages, {n} open tenders ({from_ted} TED, {from_uk} UK), "
          f"EUR {millions}M ({num['valued']} with a value, EUR {num['total_eur']:,.0f}), {num['new']} new this week, "
          f"{removed} removed ({noise} noise, {dupes} copies) of {raw}, {num['countries']} countries, {num['eu_bodies']} EU bodies, "
          f"{len(featured)} shown on the page, checked {checked}")


if __name__ == "__main__":
    main()
