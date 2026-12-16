#!/usr/bin/env python3
"""Read a Google Tag Manager container: it is public, every browser loads it. Says which tags fire on every page.

Usage: python gtm.py GTM-XXXXXXX
Mostly used to spot a Google Ads conversion counted on every visit: bidding then follows a false signal.
"""
import collections, json, re, sys, urllib.request as ur

NAMES = {"__awct": "Google Ads conversion", "__gaawe": "Google Analytics event", "__gaawc": "Google Analytics", "__googtag": "Google tag", "__sp": "Google Ads remarketing",
         "__html": "custom HTML", "__img": "tracking image", "__flc": "Floodlight", "__fls": "Floodlight", "__baut": "Microsoft Ads", "__gclidw": "Google conversion linker", "__ua": "old Google Analytics (shut down)"}
PAGE_OPEN = {"gtm.js", "gtm.init", "gtm.init_consent", "gtm.dom", "gtm.load"}  # events sent each time a page opens


def read_container(container_id, code=None):
    """Summary of the container, or {"error": ...}. "code" is for tests."""
    try:
        code = code or ur.urlopen(ur.Request(f"https://www.googletagmanager.com/gtm.js?id={container_id}", headers={"User-Agent": "Mozilla/5.0 (compatible; audit-seo-geo/1.0; read-only crawl)"}), timeout=20).read().decode("utf-8", "replace")
        d = json.JSONDecoder().raw_decode(code, re.search(r'"resource"\s*:\s*', code).end())[0]
    except Exception as e:
        return {"id": container_id, "error": f"{type(e).__name__}"}
    macros, tags, preds = d.get("macros", []), d.get("tags", []), d.get("predicates", [])

    def on_page_open(i):
        p = preds[i]
        a0 = p.get("arg0")
        return isinstance(a0, list) and a0[0] == "macro" and macros[a0[1]].get("function") == "__e" and p.get("function") in ("_eq", "_sw") and p.get("arg1") in PAGE_OPEN

    everywhere = set()
    for r in d.get("rules", []):
        conditions, exceptions, added = [], [], []
        for x in r:
            (conditions if x[0] == "if" else exceptions if x[0] == "unless" else added if x[0] == "add" else []).extend(x[1:])
        if conditions and not exceptions and all(on_page_open(i) for i in conditions):
            everywhere.update(added)

    def describe(t):
        f = t.get("function", "")
        s = lambda k: t[k] if isinstance(t.get(k), str) else ""
        html = t.get("vtp_html")
        html = html if isinstance(html, str) else json.dumps(html) if html else ""
        vendor = next((n for m, n in ((r"fbq\(|connect\.facebook", "Meta"), (r"hotjar", "Hotjar"), (r"clarity", "Clarity"), (r"licdn|_linkedin", "LinkedIn"), (r"ttq\.|tiktok", "TikTok"), (r"event.{1,6}conversion", "Google Ads conversion")) if re.search(m, html)), "")
        return " ".join(x for x in (NAMES.get(f, "gallery template" if f.startswith("__cvt") else f.strip("_")), vendor, s("vtp_tagId") or s("vtp_measurementId") or s("vtp_conversionId"), s("vtp_conversionLabel"), s("vtp_eventName")) if x)
    all_tags = [(i, describe(t), t.get("function", "")) for i, t in enumerate(tags) if t.get("function") not in ("__cl", "__lcl", "__fsl", "__sdl", "__evl", "__tl", "__hl", "__ytl", "__jel", "__paused")]
    return {"id": container_id, "version": d.get("version"), "tags": collections.Counter(n for _, n, _ in all_tags).most_common(30), "everywhere": sorted({n for i, n, _ in all_tags if i in everywhere}),
            "conversions_everywhere": sorted({n for i, n, f in all_tags if i in everywhere and (f == "__awct" or "Google Ads conversion" in n or re.search(r"\b(?:purchase|generate_lead|lead|achat|contact|form)", n, re.I) and f == "__gaawe")}),
            "custom_html": sum(f == "__html" for _, _, f in all_tags)}


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:2] in (["-h"], ["--help"]):
        print(__doc__)
        sys.exit()
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    print(json.dumps(read_container(sys.argv[1]), ensure_ascii=False, indent=1))
