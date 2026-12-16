#!/usr/bin/env python3
"""Prepares the list of checks, then counts the results and always concludes the same way.

1) python conclude.py --list --scope quick|public|full --type shop,local,... --access no|yes --out findings.json [--small]
2) fill in findings.json
3) python conclude.py findings.json --out summary.md      (exit code 1 as long as an error remains)
4) add --report report.md: also proofreads the report, and lists its figures missing from the crawl and the findings

Types: shop local media software directory migration multilingual
       health hotel restaurant training real-estate jobs events (own rules, sheet H11); subscription (paid online service); nonprofit
       drop (reported traffic loss); regulated-trade (any other trade with its own rules: see H11)
       distant-market app-or-marketplace; nothing for a service company that does not receive the public
--small: site with fewer than 20 pages, removes the points that only concern large sites
Any code from checks.json can be added to findings.json by hand, even outside the list.
"""
import argparse, glob, json, os, re, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
LAW = re.compile(r"I\d+")  # legal points: not the same risk as a loss of visibility
C = json.load(open(os.path.join(HERE, "..", "references", "checks.json"), encoding="utf-8"))
STATUSES = {"pass": "Pass", "fix": "To fix", "not_applicable": "Not applicable", "not_checked": "Not checked", "": "Not done"}
ALIAS = {**{k: ["regulated-trade"] for k in ("health", "training", "real-estate", "jobs", "events")}, "hotel": ["regulated-trade", "local"], "restaurant": ["regulated-trade", "local"], "subscription": [], "nonprofit": []}
MUST_TELL = {"A5", "A8", "E5", "H1", "I5", "I7", "I13", "J2", "J5", "K4", "K5"}  # invisible from outside, but the owner must know they were not seen
SEVERITIES = ["Blocking", "Important", "Useful", "Minor"]
AVOID = [  # the report may be written in English or in French
    (r"\b\d{1,3}\s?/\s?100\b", "no score out of 100: it hides the blocking points"),
    (r"(?:site|page|you are|business|company)\b[^.]{0,40}\b(?:illegal|unlawful|breaking the law|in violation)\b", "an audit reports a gap, only a lawyer says \"illegal\""),
    (r"(?:site|page|vous [êe]tes|entreprise)\b[^.]{0,40}\b(?:ill[ée]gale?s?\b|hors la loi|en infraction)", "an audit reports a gap, only a lawyer says \"illegal\""),
    (r"\bguarantee(?:d|s)?\b[^.]{0,40}(?:rank|position|place|citation)", "no result can be promised"),
    (r"(?:garanti[ers]*|assur[ée]r?)\b[^.]{0,40}(?:place|position|classement|citation)", "no result can be promised"),
    (r"\b(?:technical base|site|technically)\b[^.]{0,25}\b(?:is|are) (?:healthy|perfect|sound|flawless)", "\"healthy\" promises too much: say what was checked and works"),
    (r"\b(?:base technique|site|technique)\b[^.]{0,25}\b(?:est|sont) (?:saine?s?|parfaite?s?|en bonne sant[ée])", "\"healthy\" promises too much: say what was checked and works"),
    (r"\bpenali[sz]ed by google|\bgoogle penalt(?:y|ies)\b|\bp[ée]nalis[ée]e?s? par google|\bp[ée]nalit[ée]s?\b(?! de retard| l[ée]gales?| contractuelles?| pr[ée]vues?)", "\"penalty\" requires proof of a manual action in Search Console")]


MARKER = "<!-- Write below this line: conclude.py keeps what follows and rebuilds what comes before. -->"


def make_list(a):
    if os.path.exists(a.out) and any(x.get("evidence") for x in json.load(open(a.out, encoding="utf-8")).get("checks", [])) and not a.overwrite:
        sys.exit(f"{a.out} already contains evidence. Add --overwrite to start from scratch.")
    asked = {t.strip() for t in (a.type or "").split(",") if t.strip()}
    types = {x for t in asked for x in ALIAS.get(t, [t])} | {"all"}
    known = {v["if"] for v in C.values()}
    if types - known:
        sys.exit(f"Unknown type: {', '.join(types - known)}. Choose from: {', '.join(sorted(known - {'all'} | set(ALIAS)))}")
    rows, crawl = [], os.path.join(os.path.dirname(os.path.abspath(a.out)), "crawl.json")
    seen = json.load(open(crawl, encoding="utf-8")) if os.path.exists(crawl) else {}
    for code, v in C.items():
        if v["level"] == "method" or v["if"] not in types and not (code == "I6" and asked & {"subscription", "software", "training"}):  # a subscription or a course is also sold online
            continue
        own_type = v["if"] != "all" and v["level"] == "public" and v["severity"] != "Useful"  # a quick look keeps the essentials of the type asked for
        if a.scope == "quick" and not (v["quick"] or own_type) or a.small and v.get("site_dependent"):
            continue
        if a.scope == "public" and v["level"] != "public" and v["severity"] != "Blocking" and code not in MUST_TELL and not v["quick"]:
            continue  # the most serious points out of scope stay in the list: the reader must know they were not seen
        closed = a.access == "no" and v["level"] != "public" and code != "I9"  # the rules for displaying reviews are read on the page
        rows.append({"code": code, "title": v["title"], "default_severity": v["severity"], "status": "not_checked" if closed else "", "finding": "", "evidence": "", "example": "",
                     "fix": "", "check_after": "", "reason": ("Needs an account or an answer from the owner." if closed else "")})
        if code == "A5" and seen.get("headers") is not None and not seen["headers"].get("cf-ray"):
            rows[-1].update(status="not_applicable", reason="No trace of Cloudflare in the site's headers.")
    d = {"site": a.site or "", "date": str(date.today()), "scope": a.scope, "access": a.access, "types": sorted(asked), "checks": rows, "actions": []}
    json.dump(d, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(rows)} checks in {a.out}, {sum(x['status'] == '' for x in rows)} of them to do.")


def crawls(findings):
    """The main crawl, then those in subfolders (pages added with --only)."""
    d = os.path.dirname(os.path.abspath(findings))
    return [f for f in dict.fromkeys([os.path.join(d, "crawl.json"), *sorted(glob.glob(os.path.join(glob.escape(d), "**", "crawl.json"), recursive=True))]) if os.path.exists(f)]


def conclude(a):
    d = json.load(open(a.findings, encoding="utf-8"))
    errors, notes, linked, n = [], [], [], {g: {e: [] for e in STATUSES} for g in SEVERITIES}
    for x in d["checks"]:
        c, e = x.get("code"), x.get("status", "")
        if c not in C:
            errors.append(f"{c}: unknown code"); continue
        if e not in STATUSES:
            errors.append(f"{c}: unknown status \"{e}\" ({', '.join(k for k in STATUSES if k)})"); continue
        v = C[c]
        g = x.get("severity") or v["severity"]
        if g not in SEVERITIES:
            errors.append(f"{c}: unknown severity \"{g}\""); g = v["severity"]
        if g != v["severity"] and not x.get("severity_reason"):
            errors.append(f"{c}: severity changed ({v['severity']} → {g}) without \"severity_reason\"")
        ev = str(x.get("evidence", "")).strip()
        if e in ("pass", "fix") and len(ev) >= 8 and (len(ev) < 30 and not re.search(r"\d|/|[\"“']|\w\.\w{2,4}\b", ev) or re.match(r"(?:(?:all|everything)(?: is|'s)? (?:good|fine|ok|well)|looks (?:good|fine)|no (?:problem|issue)s?\b|nothing to report)", ev, re.I)):
            errors.append(f"{c}: evidence too vague (\"{ev}\"). Give the page, the figure or the words seen")
        if e in ("pass", "fix") and len(ev) < 8:
            errors.append(f"{c}: \"{STATUSES[e]}\" without evidence. Say what was seen and where, otherwise \"not_checked\"")
        if e == "pass" and d.get("access") == "no" and v["level"] != "public" and not x.get("severity_reason") and not x.get("public_evidence"):
            errors.append(f"{c}: \"Pass\" without access, although this point needs an account or the owner. Use \"not_checked\", or \"public_evidence\": true if the public page is really enough")
        if e == "fix":
            for k in ("finding", "fix", "check_after"):
                if not str(x.get(k, "")).strip():
                    errors.append(f"{c}: \"To fix\" without \"{k}\"")
        if e in ("not_checked", "not_applicable") and not str(x.get("reason", "")).strip():
            errors.append(f"{c}: \"{STATUSES[e]}\" without a reason")
        m = x.get("same_cause")
        if m:
            if m not in {y.get("code") for y in d["checks"] if y.get("status") == "fix"} or m == c:
                errors.append(f"{c}: \"same_cause\" must give the code of another point to fix")
            elif e == "fix":
                linked.append(x); continue  # counted once, with its cause
        n[g][e].append(x)
    undone = [x["code"] for g in SEVERITIES for x in n[g][""]]
    if undone:
        errors.append(f"{len(undone)} check(s) \"Not done\": {', '.join(undone[:12])}{'…' if len(undone) > 12 else ''}. Do them, or set \"not_checked\" with the reason")
    for i, x in enumerate(d.get("actions", []), 1):
        for k in ("action", "codes", "owner", "when", "proof"):
            if not x.get(k):
                errors.append(f"Action {i}: \"{k}\" is missing")
        for c in x.get("codes", []):
            if c not in C:
                errors.append(f"Action {i}: unknown code {c}")
        if x.get("before") and not re.fullmatch(r"\d{4}-\d\d-\d\d", str(x["before"])):
            errors.append(f"Action {i}: \"before\" is written YYYY-MM-DD")
    blocking = {x["code"] for x in n["Blocking"]["fix"]}
    others = [x for x in d.get("actions", []) if not blocking & set(x.get("codes", []))]
    if len(others) > 10:
        errors.append(f"{len(others)} actions besides the blocking points: keep 10 at most")
    forgotten = blocking - {c for x in d.get("actions", []) for c in x.get("codes", [])}
    if forgotten:
        errors.append(f"Blocking points without an action: {', '.join(sorted(forgotten))}")
    texts = [(x.get("code", "action"), " ".join(str(x.get(k, "")) for k in ("finding", "fix", "action", "proof", "check_after"))) for x in d["checks"] + d.get("actions", [])]
    if a.report:
        report = open(a.report, encoding="utf-8").read()
        texts.append(("report", report))
        read = re.sub(r"(?s)```.*?```|<!--.*?-->|\]\([^)]*\)", " ", report)
        words = len(re.findall(r"[A-Za-zÀ-ÿ0-9€$£][\w’'.,-]*", read))
        print(f"Report: {words} words, not counting the code to copy.")
        if words > 2800:
            notes.append(f"report: {words} words, an owner reads no more than 2,500. Move the detail to paste-ready.md or the appendix")
        if not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(a.report)), "paste-ready.md")) and d.get("scope") != "quick":
            notes.append("paste-ready.md is missing: the webmaster expects titles, descriptions, redirects and structured data ready to paste (assets/paste-ready-template.md)")
        folder = os.path.dirname(os.path.abspath(a.findings))
        seen = " ".join(open(os.path.join(folder, f), encoding="utf-8").read() for f in ("crawl.json", "crawl.md", "screen.json", "screen.md", "competitors.json", "competitors.md", os.path.basename(a.findings)) if os.path.exists(os.path.join(folder, f))) + " ".join(open(f, encoding="utf-8").read() for f in crawls(a.findings))
        plain = lambda t: re.sub(r"(?<=\d)[\s.,  ](?=\d{3}\b)", "", t)  # 35,000 and 35 000 are the same number
        point = lambda z: z.replace(",", ".")
        known = {point(z) for z in re.findall(r"\d+(?:[.,]\d+)?", plain(seen))}
        raw = plain(re.sub(r"(?s)```.*?```|`[^`]*`", "", report))
        for z in re.finditer(r"(?<![\w/.\-])\d+(?:[.,]\d+)?(?=\s?(?:%|€|pages?\b|words\b|mots\b|reviews?\b|avis\b|cookies?\b|images?\b|addresses\b|adresses\b|links\b|liens\b))", raw):
            if point(z.group(0)) not in known and int(re.split("[.,]", z.group(0))[0]) > 4:
                notes.append(f"report: the figure \"{raw[z.start():z.end() + 12].strip()}\" is neither in the crawl nor in the findings. Count it, or say where it comes from")
    for c, t in texts:
        for m, why in AVOID:
            for z in re.finditer(m, t, re.I):
                notes.append(f"{c}: \"{' '.join(z.group(0).split())}\": {why}")

    B, I = n["Blocking"], n["Important"]
    waiting = len(B["not_checked"]) + len(B[""])
    on_your_side = sum(C[x["code"]]["level"] != "public" for x in B["not_checked"])
    legal = sum(bool(LAW.fullmatch(x["code"])) for x in B["fix"])
    other = len(B["fix"]) - legal
    if legal and other:
        text = f"{legal + other} blocking points to fix before anything else: {other} to be found or for the site to work, {legal} for the law."
    elif legal:
        text = (f"{legal} blocking points, all legal: they expose" if legal > 1 else "1 blocking point, a legal one: it exposes") + " you to a risk, without preventing you from being found."
    elif B["fix"]:
        text = "1 blocking point to fix before anything else." if len(B["fix"]) == 1 else f"{len(B['fix'])} blocking points to fix before anything else."
    if B["fix"]:
        if I["fix"]:
            text += f" Then {len(I['fix'])} important " + ("point." if len(I["fix"]) == 1 else "points.")
    elif waiting:
        text = "No blocking point found in what was checked." + (f" Important points to fix: {len(I['fix'])}." if I["fix"] else "")
    elif I["fix"]:
        text = f"No blocking point. Important points to fix: {len(I['fix'])}. Make a 90-day plan."
    else:
        text = "No blocking or important point to fix in what was checked."
    dates = sorted((x["before"], x.get("action", "")) for x in d.get("actions", []) if x.get("before"))
    if dates:
        deadline = "To do in time: " + "; ".join(f"{t.rstrip('.')} (before {j})" for j, t in dates) + "."
        text = text + " " + deadline if B["fix"] else deadline + " " + text
    if undone:
        text = f"INCOMPLETE AUDIT: {len(undone)} check(s) not done, no conclusion to hand over. Provisional: " + text
    if "A14" in blocking:
        text = "The site has probably been hacked: clean it first. " + text
    if waiting:
        text += " Some serious points cannot be seen from outside" + (", or need your accounts" if on_your_side else "") + ": part 6 lists them."
    o = [f"# Summary for {d.get('site')}", f"\n{d.get('date')} · scope: {d.get('scope')} · owner access: {d.get('access')}\n", f"**{text}**\n",
         "| Severity | To fix | Pass | Not checked | Not done | Not applicable |", "|---|---|---|---|---|---|"]
    for g in SEVERITIES:
        o.append(f"| {g} | " + " | ".join(str(len(n[g][e])) for e in ("fix", "pass", "not_checked", "", "not_applicable")) + " |")
    for g in SEVERITIES:
        if n[g]["fix"]:
            o.append(f"\n## To fix: {g.lower()}\n")
            o += [f"- {x['code']}. {x.get('finding')} Evidence: {x.get('evidence')} Fix: {x.get('fix')}" for x in n[g]["fix"]]
    if linked:
        o.append("\n## Same cause as another point, counted once\n")
        o += [f"- {x['code']} (with {x['same_cause']}). {x.get('finding')} Evidence: {x.get('evidence')}" for x in linked]
    o.append("\n## Not checked\n")
    reasons = {}
    for g in SEVERITIES:
        for x in n[g]["not_checked"] + n[g][""]:
            reasons.setdefault(x.get("reason") or "Not done.", []).append(x["code"])
    o += [f"- {r} ({', '.join(L)})" for r, L in reasons.items()] or ["- Nothing."]
    open(a.out, "w", encoding="utf-8").write("\n".join(o) + "\n")
    table = ["| Code | Check | Severity | Status | Evidence or reason |", "|---|---|---|---|---|"]
    for e in ("fix", "pass", "not_checked", "", "not_applicable"):
        for x in d["checks"]:
            if x.get("status", "") == e and x.get("code") in C:
                table.append(f"| {x['code']} | {C[x['code']]['title']} | {x.get('severity') or C[x['code']]['severity']} | {STATUSES[e]} | " + str(x.get("evidence") or x.get("reason") or "").replace("|", "/").replace("\n", " ") + " |")
    appendix = os.path.join(os.path.dirname(os.path.abspath(a.out)), "appendix.md")
    pages = list(dict.fromkeys(p["final_url"] for f in crawls(a.findings) for p in json.load(open(f, encoding="utf-8"))["pages"]))
    added = "\n\n## Tools used, with the date, and those that refused\n\n## Questions asked to AI assistants: date, model, answer\n"
    if os.path.exists(appendix) and MARKER in (old := open(appendix, encoding="utf-8").read()):
        added = old.split(MARKER, 1)[1]  # what the auditor wrote below the marker stays
    open(appendix, "w", encoding="utf-8").write("\n".join(table) + "\n\n## Pages read\n\n" + "\n".join(f"- {u}" for u in pages) + f"\n\n{MARKER}" + added)
    print(text)
    for x in errors: print("ERROR", x)
    for x in notes: print("REREAD", x)
    print(f"{len(errors)} error(s), {len(notes)} wording(s) to reread. Summary: {a.out} · table of checks to deliver separately: appendix.md")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("findings", nargs="?"); p.add_argument("--list", action="store_true"); p.add_argument("--site")
    p.add_argument("--scope", choices=["quick", "public", "full"], default="quick"); p.add_argument("--type", default="")
    p.add_argument("--access", choices=["no", "yes"], default="no"); p.add_argument("--report", help="written report to proofread too")
    p.add_argument("--small", action="store_true"); p.add_argument("--overwrite", action="store_true")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    make_list(a) if a.list else conclude(a) if a.findings else p.error("give findings.json, or --list")
