# The tools: which one, when, how

The whole audit is done with free tools. A paid tool is used only if the person already has it. Never make anyone buy a tool to finish an audit.

Contents: [working order](#working-order) · [choose to check](#which-tool-for-which-question) · [choose to improve](#which-tool-for-which-improvement) · [without access](#without-access) · [with access](#with-the-owners-access) · [optional](#optional) · [when a tool refuses](#when-a-tool-refuses) · [reading traps](#reading-traps)

## Working order

1. **`crawl.py`**: the code, the settings, the dead pages. Always first, it tells you where to look.
2. **`screen.py`**: the home page, a page that sells, the contact page, and every page flagged in A10. Compares the screen with the code.
3. **The search engines**, with `rankings.py` and a person: does the site come up, and who comes up in its place?
4. **Speed (`speed.py`) and structured data**: one page per template, not all of them.
5. **The AI assistants**, with `ai.py` or by hand: the 4 questions about the business, then the customer questions.
6. **The owner's accounts**, if the owner opens them, with `access.py`: they replace assumptions with figures.
7. **An optional tool** only if a question is still unanswered.

Stop piling up tools when two sources say the same thing.

## Which tool for which question

| Question | Tool | Codes | Otherwise |
|---|---|---|---|
| Does Google have this page? | Search Console, URL Inspection | A1 | `site:address` in Google: gives an idea, does not prove absence |
| Do Bing and Brave have it? | Bing Webmaster Tools; `site:` in each search engine | A11, A12 | Not checked |
| What is blocking a robot? | `crawl.py`; Cloudflare or host dashboard | A2 to A6 | The firewall cannot be seen from outside: Not checked |
| Can AI assistants read the text? | `crawl.py` then `screen.py` | A10 | Page source (Ctrl+U), look for a sentence and a price |
| What fires before consent? | `screen.py --reject` | I2, I3 | Private window, F12 > Application > Cookies, before any click |
| Do all pages respond? | `crawl.py --codes 500` | B3, B4, B6 | Screaming Frog free version, up to 500 addresses |
| Is the site fast for real visitors? | `speed.py`, which queries PageSpeed Insights; CrUX Vis | B11 | Not checked. A lab score is no substitute |
| Is the code for my reviews, products, articles correct? | Rich Results Test; validator.schema.org | B15, E12, H6 | Read the JSON-LD in `pages/` |
| Who comes up in the search engines? | `rankings.py`, with a person who copies the pages | C1, D6, F6 | The agent's search tool: says who exists, not in which position |
| What are customers searching for? | Search Console; Google suggestions; Google Trends; Keyword Planner. Method: `M-keywords-competitors.md` | C1, C19 | Questions received by email and by phone |
| What do competitors do that this site does not? | `competitors.py`, then the pages on screen | C2, C19, F1, F6 | Open the menu and the sitemap of three competitors |
| What do the AI assistants say? | `ai.py`, through the API or with copied answers | D1 to D4, D6 | A free tester gives an idea, to be reported as such |
| Do AI assistants send me visitors? | Search Console, Bing Webmaster Tools, analytics | D5, J7 | Not checked |
| Who links to me? | Search Console > Links; Bing Webmaster Tools | F1, F4 | Ahrefs Backlink Checker: a preview |
| Do the business, its label or its diploma really exist? | France: business: annuaire-entreprises.data.gouv.fr. France: sale, closure, insolvency proceedings: bodacc.fr. France: RGE label (energy renovation): directory at france-renov.gouv.fr. France: health professional: annuaire.esante.gouv.fr. France: insurance and credit: orias.fr | C7, C13, I1, I11 | Not found does not mean false: ask for the certificate |
| Is the brand being copied? | `ai.md`, sites whose address contains the brand; a rare sentence from the site in quotation marks in a search engine | C11, K7 | Do not buy or fill in anything on the copy |
| Are my contact details the same everywhere? | Search for the phone number and the SIREN (French company number) in quotation marks; France: annuaire-entreprises.data.gouv.fr | E13, I1 | |
| Has the site been hacked? | `site:address casino`, `viagra`; Search Console > Security issues | A14, A13 | Sucuri SiteCheck: "nothing found" does not prove that the site is clean |
| What did the page say before? | web.archive.org | B3, C7, F8, J5 | |
| Can a person with a disability use it? | Keyboard only (Tab, Enter); WAVE | K3, D11 | |

## Which tool for which improvement

Each row goes from the problem to the proof: the tool that finds it, the place where you fix it, the tool that proves it is done. The time frames are guides, not promises.

| What you want to improve | Find the problem | Make the fix | Verify, and when | Codes |
|---|---|---|---|---|
| **Be present in Google** | Search Console: URL Inspection, then Indexing > Pages | Indexing setting of the site or its SEO plugin; robots.txt file | URL Inspection > Test live URL, right away; then request indexing | A1, A2, A3 |
| **Be present in Bing, Brave and Copilot** | Bing Webmaster Tools, URL Inspection; `site:` in Brave | Import the site from Search Console, submit the sitemap; IndexNow if the site allows it | Bing Webmaster Tools, after one to two weeks | A11, A12, B18 |
| **Let AI robots in** | `crawl.py` for robots.txt; Cloudflare or the host for the firewall | robots.txt; robot rules in Cloudflare | Server logs or Cloudflare dashboard: the robot receives a 200 code | A4 to A7 |
| **Make the text readable without JavaScript** | `crawl.py` then `screen.py`: compare the code and the screen | The developer: server-side rendering or static pages | Ctrl+U, look for the price and a sentence; Test live URL | A10, H13 |
| **Repair dead pages and redirects** | `crawl.py --codes 500`; Screaming Frog, free up to 500 addresses | The site's redirect plugin, or the host's file | Run the same tool again: a single step, destination page at 200 | B3, B4, F4 |
| **Clean up the sitemap and duplicate addresses** | `crawl.py`; Search Console > Sitemaps | The site's SEO plugin, or the setting of the tool that builds the sitemap | Search Console > Sitemaps, "Success"; then Indexing > Pages | B1, B2, B6 |
| **Link pages to each other better** | `crawl.py`, orphan pages; Screaming Frog, inlinks column | By hand, in the text of pages on related topics | Run the tool again: the page receives several links | B7, B8 |
| **Speed up the site** | `speed.py` or PageSpeed Insights: real visitors first, then the cause | Images: Squoosh, or an image plugin. The rest: host cache, scripts removed by the developer | PageSpeed Insights the same day for the lab test; real visitors after 28 days | B11, B13 |
| **Choose the right topics and the right words** | Search Console > Performance; Google suggestions; Google Trends; AlsoAsked; questions received by email | A simple table: one row per need, a single page opposite | `rankings.py` and `competitors.py` before, then two to three months after | C1, C2, C19 |
| **Rewrite titles and descriptions** | `crawl.py`: missing, duplicate, too long. Search Console: many impressions, few clicks | Title and description field of the site or its SEO plugin | Page code right away; clicks in Search Console after four weeks | C5, C6 |
| **Improve a text** | Open the first three Google results and read what more they say; `crawl.md` | By hand, with the company's facts, prices, photos and cases. An AI helps with formatting, not with making things up | Search Console, that page alone, one to three months after | C3, C4, C9, C18 |
| **Show prices, reviews, products in Google** | Rich Results Test | SEO plugin or shop platform; otherwise JSON-LD in the page template | Rich Results Test, then validator.schema.org; Search Console reports afterward | B15, B16, H6 |
| **Be found close to home** | Google Maps, like a customer; search for trade + city | Google Business Profile; then Bing Places and Apple Maps | Calls and directions in the profile, every month | E1 to E17 |
| **Get reviews** | Google Business Profile; the trade's review platform | Review link or QR code from the Google Business Profile, sent to all customers | Number, date and replies, every month | E9, E10, F16 |
| **Be cited by ChatGPT, Gemini, Claude, Perplexity** | `ai.py`, or by hand: same questions, several times, noting the sites cited | The site's text (C4, C7), then the sites that AI assistants cite: directories, comparison sites, press | The same questions one month later; analytics, visits from AI assistants | D1 to D6, J7 |
| **Receive links and mentions** | Search Console > Links; Bing Webmaster Tools; Ahrefs Backlink Checker for a competitor | By hand: partners, suppliers, local press, trade directories | Search Console > Links, after one to three months | F1, F5, F6 |
| **Be found through images and videos** | `crawl.py`, images without a description; Google Images | Alt text and file name in the site; YouTube channel | Search Console > Performance, search type Image or Video | C17, G9, G10, F10 |
| **Comply with cookie rules (France and EU)** | `screen.py --reject`; or F12 > Application > Cookies before any click | Cookie banner tool, set to block before consent | Run `screen.py --reject` again: nothing before consent, nothing after refusal | I2, I3 |
| **Make the site usable by everyone, AI agents included** | Keyboard only; WAVE | Page template, by the developer | WAVE, then repeat the keyboard walkthrough | K3, I8, D11 |
| **Get more inquiries from the same visits** | Site analytics; Microsoft Clarity, after visitor consent | Shorter form, visible phone number, clear offer at the top | Number of inquiries, same duration before and after | J1, K1, K2 |
| **Understand a drop** | `access.py`, or Search Console: date, pages, words affected; Google Search status | Depends on the cause found. Change nothing before you know it | Search Console, same period of the previous year | J4, J5, J6 |
| **Verify that you have not been hacked** | `crawl.py`; `site:example.com casino`; Search Console > Security issues | A professional: cleanup, passwords, updates | Search Console > Security issues, then request a review | A13, A14 |

### Where to make the fix, depending on the site's platform

Menus change: open the vendor's help before writing a path in the report.

| Site built with | Titles and descriptions | Redirects | Sitemap |
|---|---|---|---|
| WordPress | SEO plugin: Yoast, Rank Math or SEOPress. Only one at a time | Redirection plugin or Rank Math, free. With Yoast and SEOPress, redirects are in the paid version | Built by the SEO plugin |
| Shopify | Bottom of the product or page editor, "Search engine listing" | Content > Menus > URL redirects | Automatic, `/sitemap.xml` |
| PrestaShop | SEO tab of the product page; Traffic & SEO for static pages | SEO tab of the product page, "Redirection page"; a module for the rest | Through a module |
| Wix, Squarespace | SEO settings of each page | Wix: URL Redirect Manager. Squarespace: "URL mappings", in the developer tools | Automatic |
| Custom-built site | The developer, in the page template | Server or project setting | The developer: built from the database, never by hand |

## Without access

**The two scripts**
- Duration: two to nine minutes for `crawl.py`, about twenty seconds per page for `screen.py`.
- How: `python scripts/crawl.py https://example.com --out audit`, then `python scripts/screen.py https://example.com/ https://example.com/contact --out audit --reject`.
- Read: `crawl.md`, `sitemap.txt` in full, then `screen.md` and the screenshots.
- Large site: `--codes 500 --minutes 20`. The "extra" pages are read for their code, noindex, canonical, title, description and price, without being kept.
- Tag Manager: `crawl.py` reads the container, which is public. For a container alone: `python scripts/gtm.py GTM-XXXXXXX`. It says which tags fire on every page; it does not say whether a setting in the Google Ads account ignores them.
- To add pages: `crawl.py … --only --url address1 address2 --out audit-extra`.
- `screen.py` needs Chrome, Edge or Chromium already installed. A driven browser (Playwright, extension) does the same job: clean profile, no click before the cookies have been noted.

**Google, Bing, Brave, by hand**
- When: after the crawl, for A14, C1, D6, E3, F6, F13.
- Positions: write about ten searches in `queries.txt`, run `rankings.py --queries`, open each link in `searches.md`, Ctrl+A, Ctrl+C, paste into `results.txt`, then `rankings.py --results`. Ten searches on three search engines make thirty pages to copy: allow half an hour, or stick to Google, ten minutes. The script sets ads aside, reads the map and says whether the AI Overview cites the site. For a local business, the person must be in the city, or set the location at the bottom of Google.
- An agent that drives the person's browser can open these pages one by one. Captcha: it stops.
- By hand: private window, in the customers' language. In this order: `site:example.com`; the brand name; trade + city; offer + price; an exact sentence from the site in quotation marks. Brave also accepts `intitle:`, `loc:fr` and `lang:fr` (here France and French).
- Read: who comes up, what type of page (business profile, directory, comparison), and whether an AI answer is displayed and with which sites.
- Do not: count the number of `site:` results, it is approximate; query search engines in a loop with a robot.

**PageSpeed Insights** (pagespeed.web.dev)
- When: on the home page and one page per template. Start with mobile.
- How: `python scripts/speed.py URL --out audit`, which asks Google for the real figures, then runs its own test to find the cause. Without a key, Google often refuses: create a free key in Google Cloud save it in a text file and add `--key-file that-file.txt`, or paste the address into pagespeed.web.dev.
- Google has announced that real-visitor figures will leave the PageSpeed API (date not given, seen on 2026-12-15). They will stay in CrUX.
- Read: the top block, "Discover what your real users are experiencing", meaning real visitors over 28 days. LCP 2.5 s at most, INP 200 ms at most, CLS 0.1 at most. The score out of 100 comes from a lab test: it helps to look for the cause, it does not judge the site.
- No real data: the site has too few Chrome visits. Write it down.

**CrUX Vis** (cruxvis.withgoogle.com)
- When: to see whether speed has changed, or to compare it with a competitor's.
- How: paste the exact address, with https, and www if the site uses it. 40 weeks of curve.

**Structured data**
- search.google.com/test/rich-results: says what Google can display. validator.schema.org: says whether the code is well written.
- Read: errors first, then compare each value with what is visible on the page. "Valid" does not mean "displayed by Google".

**Question the AI assistants**: follow `assets/ai-questions.md`.
- By program: `ai.py` asks ChatGPT, Gemini, Claude and Perplexity the questions with their web search. You need an OpenRouter key, saved in a text file outside the audit folder and given with `--key-file`, and should allow $0.01 to $0.15 per answer. Run it first without `--max-spend`: it gives the price. The API does not always answer like the app: say so.
- By hand, free: private window, no account, a new conversation for each question. Note the date, the AI assistant, the answer and the sites cited. If the agent has no real access to these AI assistants, give the questions to the owner and write "Not checked".

**AI visibility testers**: HubSpot AI Search Grader, Ahrefs AI Visibility Checker, Semrush AI Visibility
- When: first overview, or to introduce the topic to a client.
- Caution: HubSpot's asks the models what they know from memory, not what they find by searching. Never repeat their score in the report: quote the answers, not the score. Do not enter private data.

**web.archive.org**
- When: missing page, old price, old domain, drop after a redesign.
- How: `crawl.py` already requests the list of old addresses and tests the first 30. By hand: `https://web.archive.org/web/*/example.com*`.
- Irregular copies: absence proves nothing.

**Government registries and maps, free and without a key (France)**
- France: business: `https://recherche-entreprises.api.gouv.fr/search?q=NAME` gives the SIREN, head office, directors and establishments (I1, E13).
- France: address to GPS point: `https://data.geopf.fr/geocodage/search?q=ADDRESS&limit=1`. Compare with the GPS point in the structured data (B15): beyond 100 meters, report it.

**WAVE** (wave.webaim.org): paste the address, read the errors and the contrast, then repeat the keyboard walkthrough. Zero errors does not prove compliance.

**Google Trends**: compare two words or see a season. It is an index from 0 to 100, not a number of searches.

## With the owner's access

**The fastest: `access.py`.** Two ways:
- an export: Search Console > Performance > Export > CSV, twice (the period, then the same one a year earlier). `python scripts/access.py --export new.zip --export-before old.zip --site example.com --brand "Name" --out audit`;
- a Google service account added with read access to Search Console and GA4: `--key key.json --property sc-domain:example.com --ga4 NUMBER`. It adds the Google status of 30 pages, the sitemaps and the visits from AI assistants. Never display or copy the key.

It sorts the facts by code, dates the sharpest drop and compares it with Google updates. It sees neither manual actions nor AI reports: steps 1, 2 and 6 below still have to be done by hand. Its figures are private: they do not leave the report.

Ask for read access, never for a password. In Search Console: Settings > Users and permissions > Add user, with the lowest level offered.

**Search Console**, in this order
1. Security & Manual Actions: both reports (A13). A problem here comes before everything else.
2. Settings > Search generative AI: is the site included? (A8)
3. URL Inspection on the 10 pages that matter (A1), then "Test live URL" to see the text Google receives (A10).
4. Indexing > Pages: read the reasons, not the total. A page excluded on purpose is normal.
5. Performance, in clicks: compare the same period of the previous year, brand and non-brand separated (J4, J5). Queries between position 4 and 20: C19.
6. Performance > Generative AI features: clicks and impressions in AI answers (D5). Insights: question groups and share of impressions on the topics that matter.
7. Links > Export (F1). Crawl stats (B5).

**Bing Webmaster Tools**: import the site from Search Console. Read URL Inspection (A11), Site Explorer, Backlinks (F1), and AI Performance for citations in Copilot (D5). These figures apply to Bing only.

**Site analytics** (GA4, Matomo…): first verify that the tool counts correctly (J2): make a visit, see it arrive. Then leads and sales (J1), then the AI channel (J7). After a cookie banner is installed, the figures drop without visits dropping.

**Google Business Profile**: look at the profile like a customer in Maps (E3, E4, E6, E10), then at calls and directions in the profile (E17).

**Cloudflare, host**: robot and firewall settings (A4, A5). The owner shares the screen; the auditor changes nothing.

## Optional

Only if the person has them, or within their free tier. Free limits change often: read them on screen.

| Tool | Used for | Caution |
|---|---|---|
| Screaming Frog | Read a whole site, up to 500 addresses for free | Set a gentle speed |
| Ahrefs Free | Links and errors of your own site | You must prove the site is yours |
| Ahrefs Backlink Checker, Moz Link Explorer | Preview of a competitor's links | DR and DA scores are not Google scores |
| Semrush, SE Ranking, Haloscan, DataForSEO | Keywords, rankings, competitors | Estimated volumes: give an order of magnitude and the source |
| AlsoAsked, AnswerThePublic | Questions people ask | Choose the ones real customers ask; do not make one page per question |
| Microsoft Clarity | See where visitors click | After their consent |
| Mozilla Observatory, MXToolbox | Security headers, emails | Little effect on visibility |
| IndexNow | Notify Bing and others of a new page | Google does not use it. Writes to the outside: ask for agreement |

## When a tool refuses

| What happens | What to do |
|---|---|
| Agent without a driven browser | The agent's web search tool, stating where it searches from. Google, Bing and Brave almost always show `screen.py` a captcha or an empty page: do not use it for them. Otherwise, give the owner the searches to run |
| Captcha, 403 or 429 code | Stop. Do not change identity or country to get through. A human opens the page, or "Not checked" |
| "HACKED" alert in `crawl.md` | `screen.py` and `speed.py` refuse to open, this is intentional. The owner has the site cleaned by a professional, changes all passwords, then requests a review in Search Console |
| `ai.py` says "no credit left" | Stop and tell the person who pays. The answers received are kept; the same command resumes where it left off |
| PageSpeed quota reached | Free key, or open it in a browser. `speed.py` still gives B13; B11 stays "Not checked" |
| `site:` refused or absurd | Try another search engine; otherwise ask for a Search Console screenshot |
| Search run from another country | Write it down: results in the site's target country may be different |
| No AI assistant accessible, or no agreement to pay | Provide the questions ready to ask, then count the answers with `ai.py --answers`; otherwise D1 "Not checked" |
| The site refuses `crawl.py` (403, 429) | Stop `crawl.py`, `screen.py` and `speed.py`: they come from the same machine and would make the block worse. `speed.py … --google-only` is still possible, it does not open the site. A person opens the pages in their usual browser, or the owner authorizes the tool. Otherwise "Not checked". Never run two crawls at the same time |
| "Connection impossible" | Timeout or interruption: not a proven refusal. Try again an hour later, with `--pause 2` |
| No browser for `screen.py` | A10 from the source code, I2 "Not checked" |

## Reading traps

- A score out of 100 is a tool's opinion. Neither Google nor the AI assistants use it.
- Two tools do not count the same thing. Compare a tool with itself over time, never two tools with each other.
- "Toxic link" is a tool's term, not a Google penalty (F3).
- A result seen once, on a single computer, is an observation. Write it that way.
- Every figure in the report carries its tool and its date.
