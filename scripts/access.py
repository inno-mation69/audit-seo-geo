#!/usr/bin/env python3
"""Audit with access: reads Search Console (and GA4) in read-only mode, and sorts the facts by check.

Nothing to install, with the exported files (Search Console > Performance > Export > Download CSV):
   python access.py --export export.zip [--export-before old.zip] --site example.com --brand "Name" --out folder
   --export-before: same length, comparison period (preferably the year before).

With a Google service account that is allowed to READ (needs the Python packages google-auth and requests): everything is requested at once.
   python access.py --key key.json --property sc-domain:example.com --site example.com --brand "Name" --out folder [--ga4 123456789] [--key-pages url url ...]

Writes access.md (to read) and access.json. Changes nothing: the rights requested from Google are read-only.
"""
import argparse, collections, csv, io, json, os, re, sys, unicodedata, zipfile
import urllib.error, urllib.parse as up, urllib.request as ur
from datetime import date, timedelta

SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly", "https://www.googleapis.com/auth/analytics.readonly"]
AI = r"chatgpt|openai|perplexity|gemini|copilot|claude\.ai|mistral|deepseek|grok|meta\.ai"
HEADERS = {"query": r"requ[êe]tes|top queries|^quer(?:y|ies)$", "page": r"pages les plus|top pages|^pages?$", "date": r"^date$", "country": r"^pays$|^country$|^countries$", "device": r"^appareil$|^devices?$"}


def plain(t):
    t = unicodedata.normalize("NFKD", str(t)).encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(r"[^a-z0-9]+", " ", t).split())


def number(x, integer=False):
    x = re.sub(r"[\s\u00a0\u202f%]", "", str(x or ""))
    if integer and re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+", x):  # clicks and impressions: 35,000 is thirty-five thousand
        x = re.sub(r"[.,]", "", x)
    if "," in x and "." not in x:
        x = x.replace(",", ".")
    try:
        return float(x.replace(",", ""))
    except ValueError:
        return 0.0


# ---------- exported files ----------
def read_export(f):
    """Recognizes the tables by their header, not their name: the name changes with the language."""
    if os.path.isdir(f):
        T = [open(os.path.join(f, n), "rb").read() for n in os.listdir(f) if n.lower().endswith(".csv")]
    elif zipfile.is_zipfile(f):
        z = zipfile.ZipFile(f)
        T = [z.read(n) for n in z.namelist() if n.lower().endswith(".csv")]
    else:
        T = [open(f, "rb").read()]
    D = {}
    for b in T:
        L = list(csv.reader(io.StringIO(b.decode("utf-8-sig", "replace"))))
        if not L or len(L[0]) < 4:
            continue
        for k, m in HEADERS.items():
            if re.search(m, L[0][0].strip(), re.I):
                D[k] = [{"keys": [l[0]], "clicks": number(l[1], True), "impressions": number(l[2], True), "position": number(l[4]) if len(l) > 4 else 0} for l in L[1:] if len(l) > 3]
    if not D:
        sys.exit(f"{f}: no Performance table recognized. Export from Search Console > Performance > Search results, in CSV format.")
    return D


# ---------- direct access ----------
class Google:
    def __init__(self, key):
        try:
            from google.auth.transport.requests import Request
            from google.oauth2 import service_account
        except ImportError:
            sys.exit("The Python packages google-auth and requests are missing. Install them, or use --export.")
        c = service_account.Credentials.from_service_account_file(key, scopes=SCOPES)
        c.refresh(Request())
        self.token = c.token

    def call(self, url, body=None):
        r = ur.Request(url, json.dumps(body).encode() if body is not None else None, {"Authorization": "Bearer " + self.token, "Content-Type": "application/json"})
        try:
            return json.load(ur.urlopen(r, timeout=90))
        except urllib.error.HTTPError as e:
            m = e.read().decode("utf-8", "replace")
            return {"error": f"code {e.code}: " + (json.loads(m).get("error", {}).get("message", "")[:160] if m.startswith("{") else m[:100])}


def gsc(G, prop, start, end, dims, n=25000, ai=False):
    """ai: only Google's AI answers (AI Overviews, AI Mode). Google then refuses the breakdown by query and does not give the position."""
    L = []
    while len(L) < 200000:
        r = G.call(f"https://searchconsole.googleapis.com/webmasters/v3/sites/{up.quote(prop, safe='')}/searchAnalytics/query", {"startDate": str(start), "endDate": str(end), "dimensions": dims, "rowLimit": n, "startRow": len(L), **({"scope": "generativeAi"} if ai else {})})
        if "error" in r:
            break
        L += r.get("rows", [])
        if len(r.get("rows", [])) < n:
            break
    if "error" in r and ai:
        return {"error": r["error"]}
    if "error" in r:
        sys.exit(f"Search Console refuses: {r['error']}. Check that the account is a user of the property {prop}.")
    return [{"keys": x.get("keys", []), "clicks": x["clicks"], "impressions": x["impressions"], "position": x.get("position")} for x in L]


def google_updates():
    """Official dates of Google updates."""
    try:
        L = json.load(ur.urlopen(ur.Request("https://status.search.google.com/incidents.json", headers={"User-Agent": "audit-seo-geo"}), timeout=20))
        return [(x.get("external_desc", ""), x["begin"][:10], (x.get("end") or "")[:10]) for x in L if "update" in x.get("external_desc", "").lower()]
    except Exception:
        return []


# ---------- reading ----------
total = lambda L, k="clicks": sum(x[k] for x in L)
pct = lambda a, b: f"{(a - b) / b * 100:+.0f}%" if b else "new"
whole = lambda n: f"{n:,.0f}"


def summary(D, a, names):
    o = [f"# What the accounts say: {a.site}\n\n{date.today()} · read-only. Private figures: do not publish them."]
    w = o.append
    is_brand = lambda q: any(n in plain(q) or n.replace(" ", "") in plain(q).replace(" ", "") for n in names)
    Q, P = D.get("query", []), D.get("page", [])
    w("\n## Clicks from Google (J4)\n")
    for name, A, B in D["periods"]:
        w(f"- {name}: {whole(A['clicks'])} clicks, {whole(A['impressions'])} impressions" + (f"; before: {whole(B['clicks'])} clicks ({pct(A['clicks'], B['clicks'])}), {whole(B['impressions'])} impressions ({pct(A['impressions'], B['impressions'])})" if B else ""))
    if Q:
        m = [x for x in Q if is_brand(x["keys"][0])]
        tot = D["total"]["clicks"] if D.get("total") else total(P)
        w(f"- Known queries ({D.get('duration', 'exported period')}): {whole(total(m))} clicks with the brand name, {whole(total(Q) - total(m))} without. " + (f"Google hides the rest ({max(0, 100 - total(Q) / tot * 100):.0f}% of clicks): these shares only hold for the queries shown." if tot else ""))
        if D.get("query_before"):
            old = D["query_before"]
            nb = total([x for x in old if not is_brand(x["keys"][0])])
            w(f"- Non-brand ({D.get('duration', 'exported period')}), compared with the period before: {pct(total(Q) - total(m), nb)}, that is {whole(nb)} → {whole(total(Q) - total(m))} clicks among the queries shown. This is the figure that judges the SEO work, if it rests on enough clicks (about a hundred at least).")
    files = [x for x in P if re.search(r"\.(?:pdf|docx?|xlsx?)(?:$|\?)", x["keys"][0], re.I)]
    if files and total(P):
        w(f"- Careful: {whole(total(files))} clicks ({total(files) / total(P) * 100:.0f}%) go to files (PDF and others), not to pages.")

    if D.get("ai"):
        T, X = D["ai"]["total"], D["ai"]["page"]
        w("\n## Google AI answers (D5)\n")
        if isinstance(T, dict) or isinstance(X, dict):
            w(f"- Not checked: {(T if isinstance(T, dict) else X)['error']}. Read it in Search Console > Performance > Generative AI features.")
        elif not T or not T[0]["impressions"]:
            w("- No impression in AI Overviews or AI Mode over the period.")
        else:
            w(f"- {whole(T[0]['clicks'])} clicks and {whole(T[0]['impressions'])} impressions over 90 days (no data before 2026-05-18). **Already included in the total clicks from Google: do not add them up.** Google does not give the queries this way.")
            w("- Pages shown most: " + "; ".join(f"{x['keys'][0]} ({whole(x['impressions'])} impressions, {whole(x['clicks'])} clicks)" for x in sorted(X, key=lambda x: -x["impressions"])[:8]))

    J = sorted(D.get("date", []), key=lambda x: x["keys"][0])
    if len(J) >= 42:
        S = [J[i:i + 7] for i in range(len(J) % 7, len(J), 7)]
        s = [total(x) for x in S]
        w("\n## Weekly curve (J5)\n")
        w("- Clicks: " + " · ".join(f"{x[0]['keys'][0][5:]}: {whole(total(x))}" for x in S[-16:]))
        drops = []
        for i in range(3, len(s) - 1):
            before, after = sum(s[i - 3:i]) / 3, sum(s[i:i + 2]) / 2
            if before >= 20 and after < before * 0.7:
                drops.append((after / before, i, before, after))
        if drops:
            r, i, before, after = min(drops)
            d = S[i][0]["keys"][0]
            w(f"- **Largest drop: week of {d}**, from {whole(before)} to {whole(after)} clicks per week.")
            seen_before, seen_after = sum(total(x, "impressions") for x in S[i - 3:i]) / 3, sum(total(x, "impressions") for x in S[i:i + 2]) / 2
            w(f"  - Impressions: {pct(seen_after, seen_before)}. " + ("Impressions fall too: pages dropped from the index, lost rankings or lower demand." if seen_after < seen_before * 0.8 else "Impressions hold: the clicks are what is missing (slightly lower rank, AI Overview, title)."))
            near = [u for u in D.get("updates", []) if u[1] and abs((date.fromisoformat(d) - date.fromisoformat(u[1])).days) <= 21]
            w("  - Google updates around that date: " + (", ".join(f"{n} ({x} → {y or 'in progress'})" for n, x, y in near) or "none") + ". A close date is not proof: first rule out measurement, technical causes and season.")
        else:
            w("- No clear drop (30% or more, two weeks in a row) in this curve.")

    if D.get("page_before"):
        old = {x["keys"][0]: x["clicks"] for x in D["page_before"]}
        now = {x["keys"][0]: x["clicks"] for x in P}
        lost = sorted(((now.get(u, 0) - c, u, c) for u, c in old.items() if now.get(u, 0) < c), key=lambda z: z[0])[:10]
        w("\n## Pages that lost the most clicks (J5, C16)\n")
        o.extend([f"- {u}: {whole(c)} → {whole(now.get(u, 0))}" for d, u, c in lost if d <= -2] or ["- No notable loss."])

    if Q:
        almost = [x for x in Q if not is_brand(x["keys"][0]) and not re.match(r"[\d\s.,]{4,}", x["keys"][0]) and 3.5 <= x["position"] <= 20 and x["impressions"] >= max(20, 0.0005 * total(Q, "impressions"))]
        w("\n## Queries almost won, non-brand, positions 4 to 20 (C19)\n")
        o.extend([f"- \"{x['keys'][0]}\": position {x['position']:.1f}, {whole(x['impressions'])} impressions, {whole(x['clicks'])} clicks" for x in sorted(almost, key=lambda x: -x["impressions"] / max(x["position"], 4))[:20]] or ["- None with enough impressions."])
        silent = [x for x in Q if not is_brand(x["keys"][0]) and x["position"] <= 4 and x["impressions"] >= 100 and x["clicks"] / x["impressions"] < 0.02]
        w("\n## Well placed, almost never clicked (C5, C8: title, or answer already given by Google)\n")
        o.extend([f"- \"{x['keys'][0]}\": position {x['position']:.1f}, {whole(x['impressions'])} impressions, {whole(x['clicks'])} clicks" for x in sorted(silent, key=lambda x: -x["impressions"])[:10]] or ["- None."])
    if D.get("query_page"):
        R = collections.defaultdict(list)
        for x in D["query_page"]:
            R[x["keys"][0]].append(x)
        C = []
        for q, L in R.items():
            t = total(L, "impressions")
            strong = [x for x in L if x["impressions"] >= 0.25 * t and "#" not in x["keys"][1]]
            if t >= 100 and len(strong) > 1 and not is_brand(q):
                C.append((t, q, strong))
        w("\n## Several pages for the same query (C12: a problem only if the wrong page ranks, or if they alternate)\n")
        o.extend([f"- \"{q}\" ({whole(t)} impressions): " + "; ".join(f"{up.urlsplit(x['keys'][1]).path or '/'} (position {x['position']:.0f}, {whole(x['impressions'])} impr.)" for x in f) for t, q, f in sorted(C, key=lambda z: -z[0])[:8]] or ["- No clear case."])
    for k, t in (("device", "Devices"), ("country", "Countries (G4)")):
        if D.get(k):
            w(f"\n{t}: " + ", ".join(f"{x['keys'][0]} {whole(x['clicks'])}" for x in sorted(D[k], key=lambda x: -x["clicks"])[:5]) + " clicks.")

    if D.get("inspection"):
        w("\n## Important pages: are they in Google? (A1)\n")
        for x in D["inspection"]:
            if "error" in x:
                w(f"- {x['url']}: not checked ({x['error']})")
                continue
            alerts = []
            if x.get("google_canonical") and x["google_canonical"].rstrip("/") != x["url"].rstrip("/"):
                alerts.append(f"Google keeps another address: {x['google_canonical']} (B2)")
            if x.get("last_crawl") and (date.today() - date.fromisoformat(x["last_crawl"][:10])).days > 90:
                alerts.append("not crawled again for more than 90 days")
            w(f"- {'yes' if x['verdict'] == 'PASS' else '**NO**'} · {x['url']} · {x['status']} · last crawl {x.get('last_crawl', '')[:10] or 'never'}" + (" · **" + "; ".join(alerts) + "**" if alerts else ""))
    if "sitemaps" in D:
        w("\n## Sitemaps seen by Google (B6)\n")
        if "sitemaps_error" in D:
            w(f"- Not checked: {D['sitemaps_error']}")
        else:
            o.extend([f"- {x['path']}: {x.get('errors', 0)} error(s), {x.get('warnings', 0)} warning(s), read on {x.get('lastDownloaded', '')[:10] or 'never'}" for x in D["sitemaps"]] or ["- No sitemap submitted."])

    g = D.get("ga4")
    if g:
        w("\n## Site statistics, GA4, 28 days (J1, J2, J3, J7)\n")
        if "error" in g:
            w(f"- Not checked: {g['error']}")
        else:
            w("- Sessions by channel: " + ", ".join(f"{k} {whole(n)}" for k, n in g["channels"][:8]))
            ga, gs = next((n for k, n in g["channels"] if k == "Organic Search"), 0), g["google"]
            w(f"- Sessions from Google in GA4: {whole(gs)}; clicks in Search Console: {whole(D['periods'][0][1]['clicks'])}. A gap is normal (cookie consent, PDF, robots); it must stay stable (J3). Whole \"Organic Search\" channel: {whole(ga)}.")
            w("- Sessions coming from AI assistants (J7): " + (", ".join(f"{k} {whole(n)}" for k, n in g["ai"]) or "none seen. Some arrive without a source: this is a minimum") + ".")
            w("- Actions counted as key events (J1): " + (", ".join(f"{k} {whole(n)}" for k, n in g["events"]) or "**none: nobody knows whether the site brings in leads**") + ".")
            if len(g["hosts"]) > 1:
                w("- Domains counted together (J2: an unknown domain or a test site distorts everything): " + ", ".join(f"{k} {whole(n)}" for k, n in g["hosts"][:6]))
    w("\n## To read by hand in the interface (no program gives it)\n\n- Security issues and Manual actions (A13), **first**.\n- Settings > Search generative AI: included or not (A8). Performance > Generative AI features: the query groups (D5).\n- Indexing > Pages: the reasons for exclusion (A1). Links (F1). Crawl stats (B5)." + ("" if D.get("inspection") else "\n- URL Inspection on the 10 pages that matter (A1)."))
    return "\n".join(o) + "\n"


def from_ga4(G, pid, start, end):
    def report(dim, met, **more):
        r = G.call(f"https://analyticsdata.googleapis.com/v1beta/properties/{pid}:runReport", {"dateRanges": [{"startDate": str(start), "endDate": str(end)}], "dimensions": [{"name": dim}], "metrics": [{"name": met}], "limit": 250, **more})
        if "error" in r:
            raise RuntimeError(r["error"])
        return sorted(((x["dimensionValues"][0]["value"], float(x["metricValues"][0]["value"])) for x in r.get("rows", [])), key=lambda z: -z[1])
    try:
        s = report("sessionSource", "sessions")
        return {"channels": report("sessionDefaultChannelGroup", "sessions"), "google": sum(n for k, n in report("sessionSourceMedium", "sessions") if k == "google / organic"), "ai": [(k, n) for k, n in s if re.search(AI, k, re.I)],
                "events": [(k, n) for k, n in report("eventName", "keyEvents") if n], "hosts": report("hostName", "sessions")}
    except RuntimeError as e:
        return {"error": str(e)}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--export"); ap.add_argument("--export-before")
    ap.add_argument("--key", help="service account file: never display it or copy it"); ap.add_argument("--property"); ap.add_argument("--ga4")
    ap.add_argument("--key-pages", nargs="*", default=[])
    ap.add_argument("--site", required=True); ap.add_argument("--brand", required=True); ap.add_argument("--alias", default=""); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if bool(a.export) == bool(a.key) or a.key and not a.property:
        ap.error("give --export, or --key with --property")
    os.makedirs(a.out, exist_ok=True)
    names = [plain(x) for x in [a.brand, *a.alias.split(",")] if plain(x)]
    if a.export:
        D = read_export(a.export)
        t = lambda d: {k: total(d.get("date") or d.get("page") or d.get("query") or [], k) for k in ("clicks", "impressions")}
        A = read_export(a.export_before) if a.export_before else None
        D["total"] = t(D)
        D["periods"] = [("Exported period", t(D), t(A) if A else None)]
        if A:
            D["query_before"], D["page_before"] = A.get("query"), A.get("page")
        D["updates"] = google_updates()
    else:
        G, p = Google(a.key), a.property
        end = date.today() - timedelta(3)  # the last two or three days are incomplete
        j = lambda n: end - timedelta(n)
        tot = lambda d, f: (gsc(G, p, d, f, []) or [{"clicks": 0, "impressions": 0}])[0]
        r28, prev, year = tot(j(27), end), tot(j(55), j(28)), tot(j(27 + 364), j(364))
        D = {"periods": [("Last 28 days, compared with the 28 before", r28, prev), ("Last 28 days, compared with the year before", r28, year if year["clicks"] else None)],
             "query": gsc(G, p, j(89), end, ["query"]), "query_before": gsc(G, p, j(179), j(90), ["query"]), "page": gsc(G, p, j(89), end, ["page"]), "page_before": gsc(G, p, j(179), j(90), ["page"]),
             "query_page": gsc(G, p, j(89), end, ["query", "page"]), "date": gsc(G, p, j(180), end, ["date"]), "device": gsc(G, p, j(89), end, ["device"]), "country": gsc(G, p, j(89), end, ["country"]), "updates": google_updates()}
        D["duration"] = "90 days"
        D["ai"] = {k: gsc(G, p, max(j(89), date(2026, 5, 18)), end, d, ai=True) for k, d in (("total", []), ("page", ["page"]), ("country", ["country"]))}
        D["total"] = {k: total(D["date"][-90:], k) for k in ("clicks", "impressions")}
        r = G.call(f"https://searchconsole.googleapis.com/webmasters/v3/sites/{up.quote(p, safe='')}/sitemaps")
        D["sitemaps"] = r.get("sitemap", [])
        if "error" in r:
            D["sitemaps_error"] = r["error"]
        pages = a.key_pages
        if not pages:  # by default: the pages read by crawl.py, home page and offers first
            cr = os.path.join(a.out, "crawl.json")
            pages = [x["final_url"] for x in json.load(open(cr, encoding="utf-8"))["pages"] if x["code"] == 200] if os.path.exists(cr) else [x["keys"][0] for x in D["page"]]
        D["inspection"] = []
        for u in pages[:30]:
            r = G.call("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect", {"inspectionUrl": u, "siteUrl": p, "languageCode": "en-US"})
            x = r.get("inspectionResult", {}).get("indexStatusResult")
            D["inspection"].append({"url": u, "verdict": x.get("verdict"), "status": x.get("coverageState", ""), "google_canonical": x.get("googleCanonical"), "last_crawl": x.get("lastCrawlTime", "")} if x else {"url": u, "error": r.get("error", "no answer")})
        if a.ga4:
            D["ga4"] = from_ga4(G, a.ga4, j(27), end)
    json.dump(D, open(os.path.join(a.out, "access.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(a.out, "access.md"), "w", encoding="utf-8").write(summary(D, a, names))
    print(f"Read: {os.path.join(a.out, 'access.md')}")


if __name__ == "__main__":
    main()
