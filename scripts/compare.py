#!/usr/bin/env python3
"""Compare two audits of the same site: what is fixed, what remains, what appeared.

Usage: python compare.py audit-september audit-december [--out audit-december/comparison.md]
Reads findings.json in both folders and, if present: rankings.json, ai.json, speed.json, access.json.
"""
import argparse, json, os, sys

C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "checks.json"), encoding="utf-8"))
C = C.get("checks", C)
ORDER = {"Blocking": 0, "Important": 1, "Useful": 2}


def read(d, f):
    p = os.path.join(d, f)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("before"); ap.add_argument("after"); ap.add_argument("--out")
    a = ap.parse_args()
    A, B = read(a.before, "findings.json"), read(a.after, "findings.json")
    if not A or not B:
        sys.exit("findings.json is missing in one of the two folders.")
    if A.get("site") != B.get("site"):
        sys.exit(f"Two different sites: {A.get('site')} and {B.get('site')}.")
    if A.get("date", "") > B.get("date", ""):
        sys.exit("The first folder is the more recent one: swap the order.")
    x, y = ({c["code"]: c for c in D["checks"] if c["code"] in C} for D in (A, B))
    status = lambda d, k: d[k].get("status", "") if k in d else None
    severity = lambda k: (y.get(k) or x[k]).get("severity") or C[k]["severity"]
    ranked = lambda L: sorted(L, key=lambda k: (ORDER.get(severity(k), 3), k))
    text = lambda d, k: d[k].get("finding") or C[k]["title"]
    every = set(x) | set(y)
    fixed = ranked(k for k in every if status(x, k) == "fix" and status(y, k) in ("pass", "not_applicable"))
    left = ranked(k for k in every if status(x, k) == status(y, k) == "fix")
    broken = ranked(k for k in every if status(y, k) == "fix" and status(x, k) == "pass")
    first_seen = ranked(k for k in every if status(y, k) == "fix" and status(x, k) not in ("pass", "fix"))
    not_rechecked = ranked(k for k in every if status(x, k) == "fix" and status(y, k) not in ("pass", "not_applicable", "fix"))
    o = [f"# Follow-up of {B.get('site')}\n\nFrom {A.get('date')} to {B.get('date')}. How to read: fixed means we looked again and it is corrected; not rechecked means we cannot tell.\n"]
    o.append("| Fixed | Still to fix | Broken since | Seen for the first time | Not rechecked |\n|---|---|---|---|---|\n" + "| " + " | ".join(str(len(L)) for L in (fixed, left, broken, first_seen, not_rechecked)) + " |")
    if A.get("scope") != B.get("scope") or A.get("access") != B.get("access"):
        o.append(f"\n**The two audits do not have the same scope** ({A.get('scope')}, access {A.get('access')}; then {B.get('scope')}, access {B.get('access')}): \"seen for the first time\" does not mean \"new problem\".")
    for t, L, d in (("Fixed", fixed, x), ("Still to fix", left, y), ("Broken since the first audit", broken, y), ("Seen for the first time", first_seen, y), ("Reported the first time, not rechecked", not_rechecked, x)):
        if L:
            o.append(f"\n## {t}\n")
            o += [f"- {severity(k)} · {text(d, k)}" + (f" Rechecked: {y[k].get('evidence') or y[k].get('reason')}" if t == "Fixed" else "") + f" ({k})" for k in L]

    P, Q = read(a.before, "rankings.json"), read(a.after, "rankings.json")
    if P and Q:
        old = {(r["engine"], r["query"]): r for r in P if r["status"] == "read"}
        L = [(r, old[(r["engine"], r["query"])]) for r in Q if r["status"] == "read" and (r["engine"], r["query"]) in old]
        if L:
            place = lambda r: r["rank"] or "absent"
            o.append("\n## Rankings in search engines (a snapshot each time: a gap of two or three places means nothing)\n\n| Search | Engine | Before | After |\n|---|---|---|---|")
            o += [f"| {r['query']} | {r['engine']} | {place(v)} | {place(r)} |" for r, v in L]
    P, Q = read(a.before, "ai.json"), read(a.after, "ai.json")
    if P and Q:
        o.append("\n## Name cited by AI assistants, questions without the name, common to both audits\n\n| AI | Before | After |\n|---|---|---|")
        common = {r["question"] for r in P} & {r["question"] for r in Q}
        for i in sorted({r["ai"] for r in P} & {r["ai"] for r in Q}):
            f = lambda R: [r for r in R if r["ai"] == i and r["question"] in common and r["family"] not in ("identity", "brand")]
            n = lambda L: f"{sum(r['name_cited'] for r in L)} of {len(L)}" if L else "–"
            o.append(f"| {i} | {n(f(P))} | {n(f(Q))} |")
        o.append("\nFewer than 100 answers per AI: a gap of a few answers can be chance.")
    P, Q = read(a.before, "speed.json"), read(a.after, "speed.json")
    if P and Q:
        old = {r["url"]: r.get("real", {}) for r in P}
        L = [f"- {r['url']}: loading (LCP) {old[r['url']]['lcp']:,} → {r['real']['lcp']:,} ms" for r in Q if r["url"] in old and old[r["url"]].get("lcp") and r.get("real", {}).get("lcp")]
        if L:
            o += ["\n## Speed for real visitors\n", *L]
    P, Q = read(a.before, "access.json"), read(a.after, "access.json")
    if P and Q:
        p, q = P["periods"][0], Q["periods"][0]
        if p[0] == q[0]:
            o.append(f"\n## Clicks from Google\n\n- {p[1]['clicks']:,.0f} → {q[1]['clicks']:,.0f} ({p[0].split(',')[0]}). Take the season and Google updates into account: this does not prove that the fixes worked.")
    s = a.out or os.path.join(a.after, "comparison.md")
    open(s, "w", encoding="utf-8").write("\n".join(o) + "\n")
    print(f"{len(fixed)} fixed, {len(left)} still to fix, {len(broken)} broken, {len(first_seen)} seen for the first time, {len(not_rechecked)} not rechecked. Read: {s}")


if __name__ == "__main__":
    main()
