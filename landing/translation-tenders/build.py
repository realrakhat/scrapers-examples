#!/usr/bin/env python3
"""Build docs/translation-tenders/index.html from tenders.json and template.html.

Every number on the page (open tenders, total value, new this week, removed notices) is
computed here from tenders.json, so the headline and the cards cannot disagree.

Weekly update: replace "checked", "week", "tenders", "duplicates" and "noise" in tenders.json
with the fresh run, then run:  python3 build.py
The build stops if a tender in the file is already closed or a featured id is missing.
"""
import html
import json
import pathlib
import sys
from datetime import date

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent.parent / "docs" / "translation-tenders" / "index.html"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTHS_LONG = ["January", "February", "March", "April", "May", "June", "July", "August",
               "September", "October", "November", "December"]
WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
SOON_DAYS = 10

FAQ = [
    ("Where do the tenders come from?",
     "From official procurement portals: TED (all EU and EEA countries, contracts above the EU thresholds), "
     "UK Find a Tender and Contracts Finder, and SAM.gov in the United States."),
    ("Do you cover national portals?",
     "Not yet. Smaller contracts that a buyer publishes only on a national portal, below the EU thresholds, "
     "are not in the list."),
    ("How is this different from free TED alerts?",
     "A TED alert sends every notice filed under a code, in the buyer's language. This week that was {raw} notices, "
     "and {removed} of them were {noise_examples} or older copies. I remove those and write up the rest "
     "in English with value, deadline and lots."),
    ("Which services are covered?",
     "Written translation and interpreting, including telephone, video and sign language interpreting. "
     "Subtitling, transcription and proofreading are included when the buyer files them under the same codes."),
    ("When am I charged?",
     "You enter payment details when you subscribe. The first $29 is charged after the 7 free days, then once a month."),
    ("How do I stop?",
     "Cancel in your PayPal or Gumroad account. There is no minimum term. I use your email only to send the list."),
]


def e(s):
    return html.escape(str(s), quote=True)


def d(iso):
    return date.fromisoformat(iso)


def short(iso, year=True):
    x = d(iso)
    return f"{x.day} {MONTHS[x.month - 1]}" + (f" {x.year}" if year else "")


def long(iso):
    x = d(iso)
    return f"{x.day} {MONTHS_LONG[x.month - 1]} {x.year}"


def compact(n):
    """1450000 -> 1.45M, 574789 -> 575K, 4000000 -> 4M"""
    if n >= 1_000_000:
        s = f"{n / 1_000_000:.2f}".rstrip("0").rstrip(".")
        return s + "M"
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


def main():
    data = json.loads((HERE / "tenders.json").read_text(encoding="utf-8"))
    tpl = (HERE / "template.html").read_text(encoding="utf-8")
    checked = data["checked"]
    tenders = sorted(data["tenders"], key=lambda t: (t["deadline"], t["id"]))
    by_id = {t["id"]: t for t in tenders}

    problems = []
    if len(by_id) != len(tenders):
        problems.append("duplicate tender ids")
    problems += [f"{t['id']} closed on {t['deadline']}, before the check date" for t in tenders if t["deadline"] < checked]
    problems += [f"featured id {i} is not in tenders" for i in data["featured"] if i not in by_id]
    fx = data["fx"]["per_eur"]
    problems += [f"{t['id']}: no exchange rate for {t['currency']}" for t in tenders
                 if "value" in t and t["currency"] != "EUR" and t["currency"] not in fx]
    if problems:
        sys.exit("tenders.json needs fixing:\n- " + "\n- ".join(problems))

    n = len(tenders)
    valued = [t for t in tenders if "value" in t]
    total_eur = sum(t["value"] / (1 if t["currency"] == "EUR" else fx[t["currency"]]) for t in valued)
    total = f"EUR {int(total_eur // 1_000_000)}M"
    new = [t for t in tenders if data["week"]["from"] <= t["published"] <= data["week"]["to"]]
    countries = sorted({t["country"] for t in tenders if t["country"] != "EU body"})
    eu_bodies = sum(1 for t in tenders if t["country"] == "EU body")
    removed = len(data["noise"]) + len(data["duplicates"])
    raw = data["source_run"]["notices"]
    from_ted = sum(1 for t in tenders if "source" not in t)
    if raw != from_ted + removed:
        sys.exit(f"TED run had {raw} notices, but tenders ({from_ted}) + noise + duplicates ({removed}) = {from_ted + removed}")

    def chips(t):
        place = t["country"] + (f", {t['place']}" if t.get("place") else "")
        out = [f'<span class="chip">{e(place)}</span>']
        left = (d(t["deadline"]) - d(checked)).days
        if left <= SOON_DAYS:
            out.append(f'<span class="chip soon">Closes {short(t["deadline"], year=False)}</span>')
        if t in new:
            out.append('<span class="chip new">New this week</span>')
        if t.get("tag"):
            out.append(f'<span class="chip">{e(t["tag"])}</span>')
        return "".join(out)

    cards = []
    for i in data["featured"]:
        t = by_id[i]
        k, v = value_text(t)
        cards.append(
            f'      <article class="card" data-deadline="{t["deadline"]}">\n'
            f'        <div class="chips">{chips(t)}</div>\n'
            f'        <h3>{e(t["title"])}</h3>\n'
            f'        <div class="orig">{e(t["original"])}</div>\n'
            f'        <p>{e(t["summary"])}</p>\n'
            f'        <div class="facts"><span><span class="k">{k}</span><b>{e(v)}</b></span>'
            f'<span><span class="k">Deadline</span><b>{short(t["deadline"])}</b></span>'
            f'<a href="{e(url(t))}" rel="nofollow noopener">Official notice {e(t["id"])}</a></div>\n'
            f'      </article>')

    rows = []
    for t in tenders:
        k, v = value_text(t)
        v = v if k == "Value" else v.replace("about ", "")
        rows.append(
            f'        <li data-deadline="{t["deadline"]}"><span class="t"><a href="{e(url(t))}" rel="nofollow noopener">{e(t["title"])}</a></span>'
            f'<span class="v">{e(v)}</span><span class="d">{short(t["deadline"])}</span></li>')

    mail = []
    for i in data["featured"][:3]:
        t = by_id[i]
        k, v = value_text(t)
        mail.append(f'          <div class="mail-item"><b>{e(t["title"])}</b>'
                    f'<span>{e(v)} · deadline {short(t["deadline"])}</span></div>')

    stated = (f"The total counts the {len(valued)} notices that state a value"
              + ("" if all(t["currency"] == "EUR" for t in valued)
                 else f"; other currencies are converted at the {data['fx']['source']} of {short(data['fx']['date'])}")
              + ".")
    filter_note = (f"Removed this week: {len(data['noise'])} notices filed under a translation code that buy something else, "
                   f"such as {data['noise_examples']}, and {len(data['duplicates'])} older copies of republished notices. "
                   + stated)
    others = {}
    for t in tenders:
        if "source" in t:
            others[t["source"]] = others.get(t["source"], 0) + 1
    sources_note = (f"{from_ted} of the {n} tenders are from TED"
                    + "".join(f", {c} from {s_}" for s_, c in sorted(others.items())) + "."
                    + (" " + data["other_sources_note"] if data.get("other_sources_note") else ""))

    faq = [(q, a.format(raw=raw, removed=removed, noise_examples=data["noise_examples"])) for q, a in FAQ]
    faq_html = "\n".join(f"    <details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        ensure_ascii=False, indent=1)

    about = data["about"]
    face = (f'<img class="face" src="{e(about["photo"])}" alt="Rakhat Bugubayev" width="96" height="96">'
            if about.get("photo") else '<div class="face" aria-hidden="true">RB</div>')
    w0, w1 = d(data["week"]["from"]), d(data["week"]["to"])
    week = (f"{w0.day} to {w1.day} {MONTHS_LONG[w1.month - 1]}" if w0.month == w1.month
            else f"{short(data['week']['from'], False)} to {short(data['week']['to'], False)}")
    fn = len(data["featured"])
    where = f"{len(countries)}" + (f" countries and {eu_bodies} EU bodies" if eu_bodies else " countries")

    page = tpl
    for key, val in {
        "N": n, "TOTAL": total, "CHECKED_LONG": long(checked), "CHECKED_SHORT": short(checked, year=False),
        "WHERE": where,
        "NEW": len(new), "WEEK": week, "REMOVED": removed,
        "FEATURED_N_WORD": WORDS[fn].capitalize() if fn < len(WORDS) else fn,
        "CARDS": "\n".join(cards), "ROWS": "\n".join(rows), "MAIL_ITEMS": "\n".join(mail), "MAIL_REST": n - len(mail),
        "FILTER_NOTE": e(filter_note), "SOURCES_NOTE": e(sources_note), "FAQ_HTML": faq_html, "FAQ_JSONLD": faq_ld, "FACE": face,
        "ACTORS": about["actors"], "AGENCIES": about["agencies"], "AGENCY_COUNTRIES": e(about["agency_countries"]),
        "FIRST_JOINED": short(about["first_joined"], year=False), "ISSUES_SOURCES": 4, "CONTACT": about["contact_html"],
    }.items():
        page = page.replace("{{" + key + "}}", str(val))
    if "{{" in page:
        sys.exit("unfilled token in template: " + page[page.index("{{"):][:40])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"{OUT.relative_to(HERE.parent.parent)}: {n} open tenders, {total} ({len(valued)} with a value, "
          f"EUR {total_eur:,.0f}), {len(new)} new this week, {removed} removed, {len(countries)} countries, "
          f"{eu_bodies} EU bodies, checked {checked}")


if __name__ == "__main__":
    main()
