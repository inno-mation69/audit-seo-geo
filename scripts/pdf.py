#!/usr/bin/env python3
"""Turn report.md into a PDF to hand to the client, with nothing to install (needs Chrome, Edge or Chromium).

Usage: python pdf.py audit/report.md [--out report.pdf] [--author "Firm name"] [--logo logo.png] [--color "#1f4e5f"]
Also writes report.html, to proofread or touch up before sending.
"""
import argparse, base64, html, json, mimetypes, os, re, shutil, subprocess, sys, tempfile, time
import urllib.request as ur

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from screen import Wire, find_browser, port_of  # noqa: E402

CSS = """@page{size:A4;margin:20mm 18mm 20mm}
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font:10.4pt/1.55 "Segoe UI","Helvetica Neue",Arial,sans-serif;color:#23282b;margin:0}
header{display:flex;justify-content:space-between;align-items:flex-end;gap:10mm;border-bottom:1.2mm solid var(--c);padding-bottom:5mm;margin-bottom:7mm}
header img{max-height:16mm;max-width:45mm}h1{font:600 22pt/1.15 Georgia,"Times New Roman",serif;margin:0;color:var(--c);overflow-wrap:anywhere}
.subtitle{color:#5c666b;font-size:9.4pt;margin:2mm 0 0}h2{font:600 15pt/1.25 Georgia,"Times New Roman",serif;color:var(--c);margin:9mm 0 3mm;break-after:avoid}
h3{font-size:11.6pt;line-height:1.35;margin:6mm 0 2mm;padding-top:3mm;border-top:.2mm solid #d5dbdd;break-after:avoid}h2+h3{border:0;padding-top:0;margin-top:0}
p{margin:0 0 2.6mm;orphans:3;widows:3}.follow{break-after:avoid}ul,ol{margin:0 0 3mm;padding-left:5.5mm}li{margin:0 0 1.3mm;break-inside:avoid}
.conclusion{background:color-mix(in srgb,var(--c) 8%,white);padding:4mm 5mm;margin:0 0 5mm;font-size:11.4pt}.conclusion p{margin:0}
table{width:100%;border-collapse:collapse;margin:2mm 0 5mm;font-size:9.2pt}thead{display:table-header-group}tr{break-inside:avoid}
th{text-align:left;font-weight:600;color:var(--c);border-bottom:.5mm solid var(--c);padding:1.6mm 2mm;vertical-align:bottom}td{border-bottom:.2mm solid #d5dbdd;padding:1.8mm 2mm;vertical-align:top;overflow-wrap:anywhere}
.numbers th:not(:first-child),.numbers td:not(:first-child){text-align:center;font-variant-numeric:tabular-nums}.numbers td{font-size:11pt}.numbers tr.blocking td:nth-child(2){color:#a3261c;font-weight:700}
pre{background:#f3f5f5;padding:3mm 4mm;font:8.6pt/1.5 Consolas,"SF Mono",Menlo,monospace;white-space:pre-wrap;overflow-wrap:anywhere;margin:1.5mm 0 4mm;break-inside:avoid}
code{font:.9em Consolas,"SF Mono",Menlo,monospace;background:#f3f5f5;padding:0 1mm;overflow-wrap:anywhere}pre code{background:none;padding:0;font-size:1em}
blockquote{margin:0 0 3mm;padding-left:4mm;color:#48525a;border-left:.5mm solid #c3ccd0}a{color:var(--c);overflow-wrap:anywhere}hr{display:none}"""


def inline(t):
    """Bold, code, links. Everything else is text: nothing that comes from a site is executed."""
    codes = []
    t = re.sub(r"`([^`]+)`", lambda m: codes.append(m.group(1)) or f"\0{len(codes) - 1}\0", t)
    t = re.sub(r"« ", "«\u00a0", re.sub(r" ([»:;?!%€])", "\u00a0\\1", t))  # French text: no quote mark or colon alone at the start of a line
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", lambda m: f'<a href="{m.group(2).replace(chr(34), "%22")}">{m.group(1)}</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", t)
    return re.sub(r"\0(\d+)\0", lambda m: f"<code>{html.escape(codes[int(m.group(1))], quote=False)}</code>", t)


def to_html(md):
    L, o, i = md.replace("\r", "").split("\n"), [], 0
    stack = []  # open lists: (indent, tag)

    def close_lists(n=-1):
        while stack and stack[-1][0] > n:
            o.append(f"</li></{stack.pop()[1]}>")
    while i < len(L):
        l = L[i]
        s = l.strip()
        m = re.match(r"^(\s*)([-*]|\d+[.)])\s+(.*)$", l)
        if s.startswith("```"):
            indent, b = len(l) - len(l.lstrip()), []
            i += 1
            while i < len(L) and not L[i].strip().startswith("```"):
                b.append(L[i][indent:] if not L[i][:indent].strip() else L[i])
                i += 1
            if not indent:
                close_lists()
            o.append("<pre><code>" + html.escape("\n".join(b), quote=False) + "</code></pre>")
        elif s.startswith("|") and i + 1 < len(L) and re.match(r"^\s*\|[\s:|-]+\|\s*$", L[i + 1]):
            close_lists()
            c = lambda x: [y.strip().replace("\\|", "|") for y in re.split(r"(?<!\\)\|", re.sub(r"^\||(?<!\\)\|$", "", x.strip()))]
            t, rows = c(s), []
            i += 2
            while i < len(L) and L[i].strip().startswith("|"):
                rows.append(c(L[i]))
                i += 1
            numbers = len(t) > 2 and all(re.fullmatch(r"\**\d*\**", x) for r in rows for x in r[1:])
            # width of each column from its text, so a short word is never cut in two
            bare = lambda x: re.sub(r"\]\([^)]*\)|[*`\[]", "", x)
            widths = [max([3, *(min(60, len(bare(r[k])) ** 0.75) for r in [t, *rows] if k < len(r)), *(min(16, len(m)) * 1.0 for r in [t, *rows] if k < len(r) for m in bare(r[k]).split())]) for k in range(len(t))]
            cols = "" if numbers else "<colgroup>" + "".join(f'<col style="width:{100 * x / sum(widths):.1f}%">' for x in widths) + "</colgroup>"
            o.append(f"<table{' class=numbers' if numbers else ''}>{cols}<thead><tr>" + "".join(f"<th>{inline(x)}</th>" for x in t) + "</tr></thead><tbody>"
                     + "".join(f"<tr{' class=blocking' if r and r[0].lower().strip('*') == 'blocking' else ''}>" + "".join(f"<td>{inline(x)}</td>" for x in r) + "</tr>" for r in rows) + "</tbody></table>")
            continue
        elif m:
            n, b = len(m.group(1)), "ul" if m.group(2) in "-*" else "ol"
            close_lists(n)
            if stack and stack[-1][0] == n:
                o.append("</li>")
            else:
                start = "" if b == "ul" or m.group(2)[:-1] == "1" else f" start={m.group(2)[:-1]}"
                o.append(f"<{b}{start}>")
                stack.append((n, b))
            o.append("<li>" + (f'<div class=follow>{inline(m.group(3))}</div>' if m.group(3).rstrip("* ").endswith(":") else inline(m.group(3))))
        elif re.match(r"^#{1,4}\s", s):
            close_lists()
            n = len(s.split()[0])
            o.append(f"<h{n}>{inline(s[n:].strip())}</h{n}>")
        elif not s:
            if not (i + 1 < len(L) and re.match(r"^\s+\S", L[i + 1])) and not (i + 1 < len(L) and re.match(r"^\s*([-*]|\d+[.)])\s", L[i + 1])):
                close_lists()
        elif re.fullmatch(r"-{3,}", s):
            close_lists()
        elif s.startswith("<!--"):
            pass
        elif stack and l.startswith(" "):
            o.append(f'<div class=follow>{inline(s)}</div>' if s.rstrip("* ").endswith(":") else "<br>" + inline(s))
        else:
            close_lists()
            q = s.startswith(">")
            b = [s.lstrip("> ") if q else s]
            while i + 1 < len(L) and L[i + 1].strip() and not re.match(r"^\s*([-*]\s|\d+[.)]\s|#|\||```|-{3,}$)", L[i + 1]) and L[i + 1].strip().startswith(">") == q:
                i += 1
                b.append(L[i].strip().lstrip("> ") if q else L[i].strip())
            j = " ".join(b)
            follow = " class=follow" if j.rstrip("* ").endswith(":") or re.fullmatch(r"\*\*[^*]+\*\*", j) else ""
            t = f"<p{follow}>{inline(j)}</p>"
            o.append(f"<blockquote>{t}</blockquote>" if q else t)
        i += 1
    close_lists()
    return "\n".join(o)


def page(md, a):
    c = to_html(md)
    m = re.search(r"<h1>(.*?)</h1>", c)
    title = m.group(1) if m else "Visibility audit"
    if m:
        c = c.replace(m.group(0), "", 1)
    subtitle = re.match(r"\s*<p>(?!<strong>)(.*?)</p>", c, re.S)
    if subtitle:
        c = c[subtitle.end():]
    # the conclusion, first all-bold paragraph of part 1, is highlighted
    c = re.sub(r"(<h2>1\..*?</h2>\s*)<p>(<strong>.*?</strong>)</p>", r'\1<div class="conclusion"><p>\2</p></div>', c, count=1, flags=re.S)
    logo = ""
    if a.logo:
        logo = f'<img alt="" src="data:{mimetypes.guess_type(a.logo)[0] or "image/png"};base64,{base64.b64encode(open(a.logo, "rb").read()).decode()}">'
    return (f'<!doctype html><html lang="{html.escape(a.lang)}"><head><meta charset="utf-8"><title>{re.sub("<[^>]+>", "", title)}</title><style>:root{{--c:{a.color}}}{CSS}</style></head><body>'
            f'<header><div><h1>{title}</h1>{f"<p class=subtitle>{subtitle.group(1)}</p>" if subtitle else ""}{f"<p class=subtitle>{html.escape(a.author)}</p>" if a.author else ""}</div>{logo}</header>{c}</body></html>')


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("report")
    ap.add_argument("--out")
    ap.add_argument("--author", default="")
    ap.add_argument("--logo")
    ap.add_argument("--color", default="#1f4e5f")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--chrome")
    a = ap.parse_args()
    if not re.fullmatch(r"#[0-9a-fA-F]{3,8}", a.color):
        ap.error("--color is written like #1f4e5f")
    md = open(a.report, encoding="utf-8-sig").read()
    left = sorted(set(re.findall(r"\[[^\]\n]{2,80}\](?!\()", re.sub(r"(?s)```.*?```|`[^`]*`", "", md))))
    if left:
        print(f"PROOFREAD  {len(left)} passage(s) still in square brackets: " + " · ".join(left[:5]))
    h = page(md, a)
    out = os.path.abspath(a.out or os.path.splitext(a.report)[0] + ".pdf")
    fh = os.path.splitext(out)[0] + ".html"
    open(fh, "w", encoding="utf-8").write(h)
    browser = find_browser(a.chrome)
    if not browser:
        sys.exit(f"No browser found. Open {fh} and print it to PDF.")
    profile = tempfile.mkdtemp(prefix="audit-pdf-")
    proc = subprocess.Popen([browser, "--headless=new", "--remote-debugging-port=0", f"--user-data-dir={profile}", "--no-first-run", "--disable-gpu", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        port = port_of(profile)
        if not port:
            sys.exit(f"The browser does not start. Open {fh} and print it to PDF.")
        o = json.load(ur.urlopen(ur.Request(f"http://127.0.0.1:{port}/json/new?about:blank", method="PUT"), timeout=20))
        f = Wire(o["webSocketDebuggerUrl"])
        f.ask("Page.enable")
        frame = f.ask("Page.getFrameTree")["frameTree"]["frame"]["id"]
        f.ask("Page.setDocumentContent", frameId=frame, html=h)
        f.listen(1)
        footer = '<div style="font:7.5pt Arial;color:#7b858a;width:100%;padding:0 18mm;display:flex;justify-content:space-between"><span class="title"></span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
        d = f.ask("Page.printToPDF", printBackground=True, preferCSSPageSize=True, displayHeaderFooter=True, headerTemplate="<span></span>", footerTemplate=footer)["data"]
        open(out, "wb").write(base64.b64decode(d))
        f.s.close()
    finally:
        proc.terminate()
        try:
            proc.wait(10)
        except subprocess.TimeoutExpired:
            proc.kill()
        for _ in range(10):
            shutil.rmtree(profile, ignore_errors=True)
            if not os.path.exists(profile):
                break
            time.sleep(0.5)
    print(f"PDF: {out} ({os.path.getsize(out) // 1000} KB). Proofread it before sending.")


if __name__ == "__main__":
    main()
