#!/usr/bin/env python3
"""Who ranks in Google, Bing and Brave? No key, no account, no robot: a person copies the page, the script counts.

1) Prepare the links and the file to fill in:
   python rankings.py --queries queries.txt --brand "Name" --site example.com --out folder
   Writes searches.md (links to open) and results.txt (where to paste).
2) Open each link in a private window, select all (Ctrl+A), copy, paste under the right heading of results.txt.
3) Count:
   python rankings.py --results folder/results.txt --brand "Name" --site example.com --out folder
   Writes rankings.md (to read) and rankings.json.

queries.txt: one search per line. Ten are enough: the brand, the trade + the city, the offers, a customer question.
"""
import argparse, collections, json, os, re, sys, unicodedata
import urllib.parse as up
from datetime import date

ENGINES = {"Google": "https://www.google.com/search?q={q}&gl={p}&hl={l}&pws=0", "Bing": "https://www.bing.com/search?q={q}&cc={p}&setlang={l}", "Brave": "https://search.brave.com/search?q={q}&country={p}"}
ADDRESS = re.compile(r"^\s*(?:https?://)?((?:[\w-]+\.)+[a-z]{2,})(/[^\s›]*)?\s*(›.*)?$", re.I)
AD = re.compile(r"^(?:r[ée]sultats? sponsoris[ée]s?|sponsoris[ée]e?|sponsored(?: results?)?|annonces?|ads?)$", re.I)
AD_END = re.compile(r"^(?:masquer les r[ée]sultats sponsoris[ée]s|hide sponsored results?|r[ée]sultats web|web results?(?: with site ?links)?)$", re.I)
AI = re.compile(r"^(?:aper[çc]u ia|ai overviews?|r[ée]ponse (?:de l.)?ia|answer with ai)$", re.I)
AI_END = re.compile(r"^(?:r[ée]sultats web|web results?(?: with site ?links)?|autres questions|people also ask)$", re.I)
END = re.compile(r"^(?:recherches associ[ée]es|related searches|navigation par pages|page navigation)$", re.I)
BLOCKED = re.compile(r"trafic (?:inhabituel|exceptionnel)|unusual traffic|captcha|not a robot|pas un robot", re.I)
PLACE = re.compile(r"^(.{3,80}?) ?- D.apr[èe]s (?:votre adresse IP|vos)|^(.{3,80}?) ?- (?:From your|Based on)|^Affichage des r[ée]sultats pour (.{2,60})$|^Results for (.{2,60}?)(?: ?· ?(?:Choose|Change) area)?$", re.I | re.M)
MAP_BUTTONS = re.compile(r"plus de d[ée]tails|more details|(?:(?:site web|website|itin[ée]raire|directions|appeler|call)\W*)+$", re.I)


def plain(t):
    t = unicodedata.normalize("NFKD", str(t)).encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", t).split())


def host(u):
    return re.sub(r"^(?:www|m)\.", "", up.urlsplit(u if "//" in u else "//" + u).netloc.lower())


def read_page(t):
    """Sort each address shown: normal result, ad or map listing."""
    L = [l.strip() for l in t.splitlines()]
    normal, ads, listings, ai, in_ad, in_ai = [], [], [], [], False, False
    for i, l in enumerate(L):
        if END.match(l):
            break
        if AD.match(l):
            in_ad = True
        elif AD_END.match(l):
            in_ad = False
        if AI.match(l):
            in_ai = True
        elif AI_END.match(l):
            in_ai = False
        if in_ai:
            ai.append(l)
            continue
        m = ADDRESS.match(l)
        if not m:
            continue
        d = re.sub(r"^(?:www|m)\.", "", m.group(1).lower())
        following = next((x for x in L[i + 1:] if x), "")
        if MAP_BUTTONS.match(following):
            listings.append(d)
        elif not re.match(r"\s*https?://", l):
            continue  # site name without "https://": it is repeated just after with its address
        elif in_ad:
            ads.append(d)
        else:
            title = L[i + 1] if following and i + 1 < len(L) else ""
            normal.append({"key": d + " " + plain(title)[:60], "site": d, "path": (m.group(3) or m.group(2) or "").strip(" ›"), "following": title[:90]})
    return normal, ads, listings, "\n".join(ai)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--queries")
    ap.add_argument("--results")
    ap.add_argument("--brand", required=True)
    ap.add_argument("--alias", default="", help="other spellings of the name, separated by commas")
    ap.add_argument("--site", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--engines", default="Google,Bing,Brave")
    ap.add_argument("--country", default="us")
    ap.add_argument("--lang", default="en")
    a = ap.parse_args()
    if bool(a.queries) == bool(a.results):
        ap.error("give --queries (prepare) or --results (count)")
    os.makedirs(a.out, exist_ok=True)
    site, names = host(a.site), [plain(x) for x in [a.brand, *a.alias.split(",")] if plain(x)]
    if a.queries:
        Q = [l.strip() for l in open(a.queries, encoding="utf-8-sig") if l.strip() and not l.startswith("#")]
        M = [m.strip() for m in a.engines.split(",")]
        res = os.path.join(a.out, "results.txt")
        if os.path.exists(res) and re.search(r"(?m)^(?!###|\s*$).", open(res, encoding="utf-8").read()):
            sys.exit(f"{res} already contains pasted results. Move it before preparing a new one.")
        o = ["# Searches to open\n\nPrivate window, no account. For each link: Ctrl+A, Ctrl+C, then paste into results.txt under the same heading. One at a time; if a captcha appears, a person answers it or you stop.\n"]
        with open(res, "w", encoding="utf-8") as f:
            for q in Q:
                for m in M:
                    o.append(f"- [{m} · {q}]({ENGINES[m].format(q=up.quote_plus(q), p=a.country, l=a.lang)})")
                    f.write(f"### {m} | {q}\n\n\n")
        open(os.path.join(a.out, "searches.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
        print(f"{len(Q) * len(M)} searches ready: {os.path.join(a.out, 'searches.md')}. Paste into {res}.")
        return
    R = []
    for b in re.split(r"(?m)^###\s+", open(a.results, encoding="utf-8-sig").read())[1:]:
        head, _, t = b.partition("\n")
        m, _, q = (x.strip() for x in head.partition("|"))
        if len(t.split()) < 5:
            R.append({"engine": m, "query": q, "status": "not pasted"})
            continue
        if BLOCKED.search(t) and len(t.split()) < 250:
            R.append({"engine": m, "query": q, "status": "captcha"})
            continue
        N, P, C, ai = read_page(t)
        if not N:
            R.append({"engine": m, "query": q, "status": "no result recognized: copy the whole page again"})
            continue
        mine = lambda d: d == site or d.endswith("." + site)
        place = PLACE.search(t)
        R.append({"engine": m, "query": q, "status": "read", "rank": next((i for i, n in enumerate(N, 1) if mine(n["site"])), None), "page": next((n["path"] for n in N if mine(n["site"])), ""),
                  "results": [n["site"] for n in N], "keys": [n["key"] for n in N][:10], "titles": [n["following"] for n in N][:5], "ads": P, "map": C, "in_map": any(map(mine, C)), "my_ad": any(map(mine, P)),
                  "ai_overview": bool(ai), "cited_by_ai": bool(ai) and (site in ai.lower() or any(f" {x} " in f" {plain(ai)} " for x in names)), "place": next((x for x in place.groups() if x), "").strip() if place else ""})
    if not R:
        sys.exit("No \"### Engine | search\" heading in this file.")
    json.dump(R, open(os.path.join(a.out, "rankings.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    done = [r for r in R if r["status"] == "read"]
    o = [f"# Rankings in search engines: {a.brand}\n\n{date.today()} · {len(done)} pages read out of {len(R)}. First page only. A rank changes every day and from place to place: this is a snapshot, not an average. With Search Console, its figures come first."]
    places = sorted({r["place"] for r in done if r["place"]})
    if places:
        o.append(f"\nLocation used by the engines: {', '.join(places)}. **For a local business, a search made elsewhere does not count.** Do not copy this location into the report.")
    o.append("\n| Search | Engine | Rank | Page that ranks | Map | AI Overview | Ahead of it |\n|---|---|---|---|---|---|---|")
    for r in R:
        if r["status"] != "read":
            o.append(f"| {r['query']} | {r['engine']} | Not checked: {r['status']} | | | | |")
            continue
        ahead = list(dict.fromkeys(r["results"][: (r["rank"] or 9) - 1]))[:5]
        o.append(f"| {r['query']} | {r['engine']} | {r['rank'] or 'absent from page 1'} | {r['page'] or ('home page' if r['rank'] else '')} | {'yes' if r['in_map'] else 'no' if r['map'] else 'no map' if r['engine'] == 'Google' else 'look at it'} | "
                 f"{'cited' if r['cited_by_ai'] else 'not cited' if r['ai_overview'] else 'not shown'} | {', '.join(ahead)} |")
    c = collections.Counter(d for r in done for d in set(r["results"]) if not (d == site or d.endswith("." + site)))
    o.append("\n## Sites that come back most often (competitors, directories, media: C1, F6, F12)\n")
    o += [f"- {d}: {n} page(s) out of {len(done)}" for d, n in c.most_common(15)]
    same = []
    for m in dict.fromkeys(r["engine"] for r in done):
        L = [r for r in done if r["engine"] == m]
        for i, x in enumerate(L):
            for y in L[i + 1:]:
                n = len(set(x["keys"]) & set(y["keys"]))
                if n >= 3:
                    same.append((n, m, x["query"], y["query"]))
    if len({r["query"] for r in done}) > 1:
        o.append("\n## One page or two? (C1, C2, C12)\n\nTwo searches that show the same pages have the same need behind them. A rule of thumb from the trade, not a Google rule: 4 shared results or more out of 10, one page is enough; 3, look at them; fewer, two pages.\n")
        o += [f"- {m}: \"{x}\" and \"{y}\", {n} shared results: {'one page' if n >= 4 else 'look at them'}" for n, m, x, y in sorted(same, reverse=True)[:20]] or ["- No pair shares 3 results: each search needs its own page, if it matters to the business."]
    if done:
        o.append("\n## What the engine shows (C1)\n\nThe first titles tell which kind of page is expected: offer, guide, comparison, directory, map. A page of another kind has little chance.\n")
        o += [f"- {r['engine']}, \"{r['query']}\": " + " · ".join(x for x in r["titles"] if x) for r in done]
    ads = collections.Counter(d for r in done for d in set(r["ads"]))
    if ads:
        o.append("\nAds seen, not to be counted as rankings: " + ", ".join(f"{d} ({n})" for d, n in ads.most_common(10)))
    branded = [r for r in done if any(f" {x} " in f" {plain(r['query'])} " for x in names)]
    if any(r["rank"] != 1 for r in branded):
        o.append("\n**On its own name, the site is not always first** (D6, F5): " + "; ".join(f"{r['engine']}, \"{r['query']}\": {r['rank'] or 'absent'}" for r in branded if r["rank"] != 1))
    open(os.path.join(a.out, "rankings.md"), "w", encoding="utf-8").write("\n".join(o) + "\n")
    print(f"{len(done)} pages read out of {len(R)}. Read: {os.path.join(a.out, 'rankings.md')}")


if __name__ == "__main__":
    main()
