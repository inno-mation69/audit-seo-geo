#!/usr/bin/env python3
"""Speed of a page on an average phone, with no key and no quota, and what slows it down (B11, B13, G10).

Usage: python speed.py https://example.com/ https://example.com/page-that-sells --out folder [--runs 3]
Writes speed.md (to read) and speed.json. Needs Chrome, Edge or Chromium already installed.

This is a TEST on this computer, simulating a phone and a slow 4G connection. It finds the causes; it does not say what real visitors
experience. Their figures come from Google. The script asks PageSpeed Insights for them, which often refuses without a key (shared quota used up):
give --key-file with a text file that holds a free Google key, or --key with a service account (needs the Python packages google-auth and requests).
"""
import argparse, collections, json, os, re, shutil, statistics, subprocess, sys, tempfile, time
import urllib.error, urllib.parse as up, urllib.request as ur
from datetime import date

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from crawl import hacked_pages  # noqa: E402
from screen import Wire, find_browser, open_page, phone, port_of, site_is_french  # noqa: E402

# (good, poor): thresholds published by Google for real visitors
THRESHOLDS = {"lcp": (2500, 4000), "inp": (200, 500), "cls": (0.1, 0.25)}
WATCH = r"""window.__v={lcp:0,cls:0,element:'',shifted:[],long:0};
const label=e=>!e||!e.tagName?'':e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/)[0]:'');
new PerformanceObserver(l=>{for(const e of l.getEntries()){__v.lcp=e.startTime;__v.element=label(e.element);__v.address=e.url||'';__v.words=e.element?(e.element.innerText||'').slice(0,60):'';__v.lazy=!!(e.element&&e.element.loading==='lazy')}}).observe({type:'largest-contentful-paint',buffered:true});
let s=0,d=-9999,f=0;new PerformanceObserver(l=>{for(const e of l.getEntries()){if(e.hadRecentInput)continue;if(e.startTime-d<1000&&e.startTime-f<5000){s+=e.value}else{s=e.value;f=e.startTime}d=e.startTime;__v.cls=Math.max(__v.cls,s);for(const x of e.sources||[])if(x.node&&__v.shifted.length<6)__v.shifted.push(label(x.node.nodeType===1?x.node:x.node.parentElement))}}).observe({type:'layout-shift',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries())__v.long+=Math.max(0,e.duration-50)}).observe({type:'longtask',buffered:true});"""
REPORT = r"""(()=>{const n=performance.getEntriesByType('navigation')[0]||{},p=performance.getEntriesByName('first-contentful-paint')[0];
return {...__v,fcp:p?p.startTime:0,server:(n.responseStart||0)-(n.requestStart||0),blocking:performance.getEntriesByType('resource').filter(r=>r.renderBlockingStatus==='blocking').map(r=>r.name).slice(0,12),
images:[...document.images].filter(i=>i.naturalWidth&&i.clientWidth>1&&i.naturalWidth>i.clientWidth*devicePixelRatio*2&&i.naturalWidth>600&&!/\.svg(\?|$)/i.test(i.currentSrc)).map(i=>[i.currentSrc,i.naturalWidth,i.clientWidth]).slice(0,10),
no_size:[...document.images].filter(i=>i.clientHeight>40&&!i.getAttribute('height')&&getComputedStyle(i).aspectRatio==='auto').length}})()"""


def measure(port, url, accept):
    o = json.load(ur.urlopen(ur.Request(f"http://127.0.0.1:{port}/json/new?about:blank", method="PUT"), timeout=20))
    f = Wire(o["webSocketDebuggerUrl"])
    try:
        for d in ("Page", "Network", "Runtime"):
            f.ask(d + ".enable")
        f.ask("Network.clearBrowserCookies")
        f.ask("Network.clearBrowserCache")
        f.ask("Emulation.setDeviceMetricsOverride", width=412, height=823, deviceScaleFactor=1.75, mobile=True)
        phone(f, port, accept)
        f.ask("Emulation.setCPUThrottlingRate", rate=4)
        f.ask("Network.emulateNetworkConditions", offline=False, latency=150, downloadThroughput=1.6e6 / 8 * 0.9, uploadThroughput=750e3 / 8 * 0.9)
        f.ask("Page.addScriptToEvaluateOnNewDocument", source=WATCH)
        r = open_page(f, url, 4)
        if "error" in r:
            return r
        code = next((m["params"]["response"]["status"] for m in f.events if m.get("method") == "Network.responseReceived" and m["params"].get("type") == "Document"), None)
        x = f.js(REPORT)
        if code != 200 or not x:
            return {"error": f"code {code}"}
        types, addresses = {}, {}
        for m in f.events:
            if m.get("method") == "Network.responseReceived":
                types[m["params"]["requestId"]] = m["params"]["type"]
                addresses[m["params"]["requestId"]] = m["params"]["response"]["url"]
        weight, largest, third, home = collections.Counter(), [], collections.Counter(), re.sub(r"^www\.", "", up.urlsplit(url).netloc)
        for m in f.events:
            if m.get("method") == "Network.loadingFinished":
                i, n = m["params"]["requestId"], m["params"]["encodedDataLength"]
                weight[types.get(i, "Other")] += n
                largest.append((n, addresses.get(i, "")))
                h = up.urlsplit(addresses.get(i, "")).netloc
                if h and h != home and not h.endswith("." + home):
                    third[h] += n
        x.update(code=code, weight=dict(weight), total=sum(weight.values()), requests=len(types), largest=sorted(largest, reverse=True)[:6], third_parties=third.most_common(8))
        return x
    finally:
        f.s.close()


def real_visitors(url, key, token, screen="mobile"):
    """Figures of real visitors, over 28 days: the page, otherwise the whole site."""
    q = {"url": url, "strategy": screen, "category": "performance", **({"key": key} if key else {})}
    r = ur.Request("https://www.googleapis.com/pagespeedonline/v5/runPagespeed?" + up.urlencode(q), headers={"Authorization": "Bearer " + token} if token else {})
    try:
        try:
            j = json.load(ur.urlopen(r, timeout=150))
        except (TimeoutError, OSError) as e:
            if isinstance(e, urllib.error.HTTPError) and e.code < 500:
                raise
            j = json.load(ur.urlopen(r, timeout=150))  # a heavy page often exceeds the time limit on the first try
    except urllib.error.HTTPError as e:
        return {"error": "shared quota used up, free key needed" if e.code == 429 else f"PageSpeed Insights answers {e.code}"}
    except Exception as e:
        return {"error": f"PageSpeed Insights does not answer ({type(e).__name__})"}
    for k, name in (("loadingExperience", "this page"), ("originLoadingExperience", "the whole site")):
        e = j.get(k) or {}
        m = e.get("metrics") or {}
        if m and not (k == "loadingExperience" and e.get("origin_fallback")):
            p = lambda n: (m.get(n) or {}).get("percentile")
            c = p("CUMULATIVE_LAYOUT_SHIFT_SCORE")
            v = {"lcp": p("LARGEST_CONTENTFUL_PAINT_MS"), "inp": p("INTERACTION_TO_NEXT_PAINT"), "cls": c / 100 if c is not None else None}
            if any(n is not None for n in v.values()):
                return {"on": name, **v}
    return {"error": "Google publishes no figure, for lack of enough visits: this is not a problem"}


def rating(k, v):
    b, m = THRESHOLDS[k]
    return "good" if v <= b else "needs improvement" if v <= m else "poor"


def summary(R):
    s = lambda ms: f"{ms / 1000:.1f} s"
    size = lambda n: f"{n / 1e6:.1f} MB" if n > 1e6 else f"{n / 1000:.0f} KB"
    short = lambda u: (lambda p: p.netloc + (p.path if len(p.path) < 60 else "…" + p.path[-58:]))(up.urlsplit(u))
    o = [f"# Speed on a phone\n\n{date.today()} · simulated test: average phone, slow 4G, middle of several runs. **Present it as a test, never as the speed visitors get.** Google's thresholds apply to real visitors, not to this test: a slow test with satisfied real visitors is not a problem."]
    for x in R:
        o.append(f"\n## {x['url']}\n")
        v = x["real"]
        if "error" not in v:
            o.append(f"- **Real visitors, 28 days, {v['on']} (B11)**: " + " · ".join(f"{n} {t(float(v[k]))} ({rating(k, float(v[k]))})" for k, n, t in (("lcp", "loading (LCP)", s), ("inp", "response to a click (INP)", lambda m: f"{m:.0f} ms"), ("cls", "layout shift (CLS)", lambda c: f"{c:.2f}")) if v.get(k) is not None))
            good = all(rating(k, float(v[k])) == "good" for k in THRESHOLDS if v.get(k) is not None)
            o.append("  - **Real speed is good on phones, the screen Google looks at. The test below must not become a finding.**" if good else "  - A real figure exceeds the threshold: B11 to fix. The test below helps find the cause.")
        else:
            o.append("- Real visitors (B11): " + v["error"] + ". Open pagespeed.web.dev, or \"Not checked\".")
        d = x.get("desktop") or {"error": ""}
        if "error" not in d:
            bad = [f"{n} {v} (poor or needs improvement)" for k, n, v in (("lcp", "loading (LCP)", d["lcp"] and s(d["lcp"])), ("inp", "response to a click (INP)", f"{d['inp']} ms"), ("cls", "layout shift (CLS)", str(d["cls"]))) if d.get(k) is not None and rating(k, float(d[k])) != "good"]
            o.append(f"- Real visitors on desktop, {d['on']}: " + ("**" + " · ".join(bad) + "**: if the phone is good, B11 `fix` with severity `Useful`, with this figure." if bad else "good everywhere."))
        if "error" in x:
            o.append(f"- Test impossible: {x['error']}. \"Not checked\".")
            continue
        quoted = '"' + x.get("words", "") + '"'
        o.append(f"- Largest element displayed: **{s(x['lcp'])}** in this test, runs: {', '.join(s(z) for z in x['lcp_runs'])}. It is: {x['element'] or 'not found'} {short(x['address']) if x.get('address') else quoted}")
        if x.get("lazy"):
            o.append("  - **This image is lazy-loaded (loading=\"lazy\") although it is the first one seen: remove the attribute.**")
        o.append(f"- First text or image: {s(x['fcp'])} · server response: {s(x['server'])}" + (" ← slow" if x["server"] > 950 else ""))
        o.append(f"- Layout shift: {x['cls']:.2f} in this test" + (f", caused by: {', '.join(dict.fromkeys(x['shifted']))}" if x["cls"] > 0.1 and x["shifted"] else ""))
        o.append(f"- Phone kept busy by scripts for {s(x['long'])}" + (" ← risk of slow clicks, to confirm with real visitors" if x["long"] > 600 else ""))
        o.append(f"- Weight on opening, without scrolling down the page (B13: the full weight is in screen.md): {size(x['total'])} in {x['requests']} requests. " + " · ".join(f"{t} {size(n)}" for t, n in sorted(x["weight"].items(), key=lambda z: -z[1])[:5]))
        o.append("- Largest files: " + " · ".join(f"{short(u)} ({size(n)})" for n, u in x["largest"][:5]))
        if x["images"]:
            o.append("- Images much larger than their slot (B13, G10): " + " · ".join(f"{short(u)} ({n} px for {c} px)" for u, n, c in x["images"][:5]))
        if x["third_parties"]:
            o.append("- Loaded from other sites: " + " · ".join(f"{h} ({size(n)})" for h, n in x["third_parties"][:6]))
        if x["blocking"]:
            o.append(f"- Files that delay display: {len(x['blocking'])}, including {', '.join(short(u) for u in x['blocking'][:4])}")
    o.append("\nWithout figures from real visitors, B11 stays \"Not checked\"; weight (B13) can be judged here. Propose three fixes at most, starting with what delays the largest element. Speed separates pages that are close; it does not replace a good answer.")
    return "\n".join(o) + "\n"


def run_tests(a, browser, key, token):
    R = []
    cr = os.path.join(a.out, "crawl.json")
    french = os.path.exists(cr) and site_is_french(json.load(open(cr, encoding="utf-8"))["pages"])  # same language as screen.py
    accept = "fr-FR,fr;q=0.9" if french else "en-US,en;q=0.9"
    profile = tempfile.mkdtemp(prefix="audit-speed-")
    proc = subprocess.Popen([browser, "--headless=new", "--remote-debugging-port=0", f"--user-data-dir={profile}", "--no-first-run", "--no-default-browser-check", "--mute-audio", "--lang=" + accept[:5], "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        port = port_of(profile)
        if not port:
            sys.exit("The browser does not start. Write \"Not checked\".")
        for url in a.urls:
            E = []
            for _ in range(max(1, a.runs)):
                try:
                    E.append(measure(port, url, accept))
                except Exception as e:
                    E.append({"error": f"{type(e).__name__}: {e}"[:150]})
                if E[-1].get("error", "").startswith("code 4"):
                    break  # the site refuses: do not insist
                time.sleep(1)
            good = sorted((e for e in E if "error" not in e and e["lcp"]), key=lambda e: e["lcp"])
            x = dict(good[len(good) // 2], lcp_runs=[e["lcp"] for e in good], cls=statistics.median(e["cls"] for e in good)) if good else {"error": E[-1].get("error", "no display measured")}
            print(f"{len(R) + 1} of {len(a.urls)}: {url}", flush=True)
            R.append({"url": url, **x, "real": real_visitors(url, key, token), "desktop": real_visitors(url, key, token, "desktop")})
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
    return R


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--key", help="Google service account file: never display it")
    ap.add_argument("--key-file", help="text file that holds a free PageSpeed Insights key: never display it")
    ap.add_argument("--google-only", action="store_true", help="figures of real visitors, without opening the site: for when it refuses visits")
    ap.add_argument("--ignore-alert", action="store_true", help="open the site even though crawl.py saw a hacker script on it: only if the owner confirmed that this script is theirs")
    ap.add_argument("--chrome")
    a = ap.parse_args()
    if not a.ignore_alert and not a.google_only and (bad := hacked_pages(a.out)):
        sys.exit(f"STOP: hacker script very likely on {len(bad)} page(s) (see crawl.md). The site is not opened in the browser. Write \"Not checked\", reason: site probably hacked.")
    browser = find_browser(a.chrome)
    if not browser and not a.google_only:
        sys.exit("No browser found. Open pagespeed.web.dev by hand, or write \"Not checked\".")
    os.makedirs(a.out, exist_ok=True)
    R, token = [], None
    key = open(a.key_file, encoding="utf-8-sig").read().strip() if a.key_file else None
    if a.key:
        from google.auth.transport.requests import Request
        from google.oauth2 import service_account
        c = service_account.Credentials.from_service_account_file(a.key, scopes=["openid"])
        c.refresh(Request())
        token = c.token
    if a.google_only:
        R = [{"url": u, "error": "not run, on request", "real": real_visitors(u, key, token), "desktop": real_visitors(u, key, token, "desktop")} for u in a.urls]
    else:
        R = run_tests(a, browser, key, token)
    json.dump(R, open(os.path.join(a.out, "speed.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(a.out, "speed.md"), "w", encoding="utf-8").write(summary(R))
    print(f"{sum('error' not in x for x in R)} page(s) measured out of {len(R)}. Read: {os.path.join(a.out, 'speed.md')}")


if __name__ == "__main__":
    main()
