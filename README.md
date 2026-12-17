![Can Google and AI find your website? The 180 checks of audit-seo-geo, sorted by subject and severity.](images/banner.png)

**audit-seo-geo** is a skill for [Claude Code](https://claude.com/claude-code). You give it the address of a website. It looks for what keeps the site out of Google, Bing and Brave, or out of the answers of ChatGPT, Claude, Gemini and Perplexity. You get a PDF report, in your language, with the fixes.

**Contents**: [Install](#install) · [The report](#the-report) · [The method](#the-method) · [The tools](#the-tools) · [Which tool for which improvement](#which-tool-for-which-improvement) · [The 180 checks](#the-180-checks) · [Advice not to follow](#advice-not-to-follow) · [Comparison with claude-seo](#comparison-with-claude-seo) · [Cost and limits](#cost-and-limits) · [Privacy](#privacy) · [What is in this repository](#what-is-in-this-repository) · [License](#license)

## Install

```bash
git clone https://github.com/inno-mation69/audit-seo-geo ~/.claude/skills/audit-seo-geo
```

You need Claude Code, Python 3.9 or later, and Chrome, Edge or Chromium. There is no Python package to install.

Then ask in your own words:

| You write | You get |
|---|---|
| "Take a quick look at https://example.com" | A first opinion, 35 to 50 checks |
| "Run an SEO and GEO audit of https://example.com" | The public audit, 75 to 120 checks |
| "Here is my Search Console export, do the full audit" | The audit with your own figures, 90 to 150 checks |
| "My traffic dropped in November" | The date, the pages affected, the possible causes |
| "What do my competitors cover that I don't?" | The customer needs to target, page against page, and a decision for each |
| "Does ChatGPT mention my business?" | What the AI assistants answer and the sites they cite |

The number of checks depends on the type of site: an online store does not have the same points as a news site.

## The report

The first page says where the site stands and where to start.

[![First page of the sample report: two blocking points, a table with the status of the checks and three actions to do first.](images/report-summary.png)](https://github.com/inno-mation69/audit-seo-geo/releases/download/v1.0.0/sample-report.pdf)

Each problem comes with its evidence, its fix, the person in charge and the way to check.

[![One problem from the sample report: opening hours differ between the site, Facebook and ChatGPT's answer.](images/report-fix.png)](https://github.com/inno-mation69/audit-seo-geo/releases/download/v1.0.0/sample-report.pdf)

The report also contains:

- the pages to create or strengthen, and the searches to target;
- what works and should be kept;
- the traps specific to this site;
- a 90-day plan;
- what could not be checked, and the access that would settle it.

Two files come with it. `paste-ready.md` gives the webmaster the titles, descriptions, structured data and redirects to copy. `appendix.md` gives the status and evidence of every check.

[Open the full sample report (PDF)](https://github.com/inno-mation69/audit-seo-geo/releases/download/v1.0.0/sample-report.pdf), or read its [text version](example/report.md). The bakery is invented.

## The method

![Five steps: scope, collect, judge, conclude, write.](images/method.png)

- It looks and changes nothing. It fills in no form and orders nothing.
- What it could not see is marked "Not checked", never "Pass".
- It follows robots.txt and stops when a site refuses it.

## The tools

The whole audit runs on free tools. Paid tools are used only if you already have them.

### Included with the skill

| Tool | What it does |
|---|---|
| [`crawl.py`](scripts/crawl.py) | Reads the site: robots.txt, sitemap, titles, dead links, structured data, hidden pages, signs of hacking |
| [`screen.py`](scripts/screen.py) | Opens the page like a phone. Lists the cookies before consent, then after "Reject" |
| [`gtm.py`](scripts/gtm.py) | Reads a Tag Manager container: what fires on every page, and conversions counted by mistake |
| [`speed.py`](scripts/speed.py) | Gives the speed real visitors get, then looks for what slows the page down |
| [`rankings.py`](scripts/rankings.py) | Counts your positions in Google, Bing and Brave, from the pages you copy, and says which searches can share one page |
| [`competitors.py`](scripts/competitors.py) | Compares your pages with those of three to five competitors: who answers which need, and the subjects you do not cover |
| [`ai.py`](scripts/ai.py) | Asks ChatGPT, Gemini, Claude and Perplexity the same questions and counts who gets cited |
| [`access.py`](scripts/access.py) | Reads Search Console and Google Analytics, read-only |
| [`conclude.py`](scripts/conclude.py) | Chooses the checks, counts the results, refuses a "Pass" without evidence |
| [`pdf.py`](scripts/pdf.py) | Turns the report into a PDF, with your logo and color |
| [`compare.py`](scripts/compare.py) | Compares two audits: repaired, not repaired, new |

### Free tools on the web

| Tool | Used for | Account needed |
|---|---|---|
| **Google** | | |
| [Search Console](https://search.google.com/search-console/about) | Indexed pages, clicks, searches, penalties, links received | Yes |
| [PageSpeed Insights](https://pagespeed.web.dev) | Speed for real visitors and causes of slowness | No |
| [CrUX Vis](https://cruxvis.withgoogle.com) | Speed over time, yours or a competitor's | No |
| [Rich Results Test](https://search.google.com/test/rich-results) | What Google can display: prices, reviews, products | No |
| [Business Profile](https://www.google.com/business/) | Google Maps listing, reviews, calls, directions | Yes |
| [Google Trends](https://trends.google.com/trends/) | Compare two words, see a season | No |
| [Google Analytics](https://analytics.google.com) | Visits, leads, visits coming from AI assistants | Yes |
| [Google Search Status](https://status.search.google.com) | Dates of updates, to understand a drop | No |
| **Bing, Brave, Apple** | | |
| [Bing Webmaster Tools](https://www.bing.com/webmasters/about) | Presence in Bing, links, citations in Copilot | Yes |
| [Bing Places](https://www.bing.com/forbusiness/) | The business listing in Bing | Yes |
| [IndexNow](https://www.indexnow.org) | Tell Bing about a new page. Google does not use it | No |
| [Brave Search](https://search.brave.com) | Check your presence with `site:example.com` | No |
| [Apple Business](https://business.apple.com) | The business listing in Apple Maps | Yes |
| **AI answers** | | |
| ChatGPT, Gemini, Claude, Perplexity | Ask your customers' questions by hand, in a private window | No, except Claude |
| [HubSpot AI Search Grader](https://www.hubspot.com/ai-search-grader) | A first glimpse. Its score does not go in the report | Depends on use |
| **Technical, security, accessibility** | | |
| [Screaming Frog](https://www.screamingfrog.co.uk/seo-spider/) | Read a whole site, up to 500 addresses for free | No |
| [Schema Markup Validator](https://validator.schema.org) | Check that structured data is written correctly | No |
| [Squoosh](https://squoosh.app) | Make images lighter | No |
| [WAVE](https://wave.webaim.org) | Accessibility defects and contrast | No |
| [Sucuri SiteCheck](https://sitecheck.sucuri.net) | Look for signs of hacking | No |
| [Mozilla Observatory](https://developer.mozilla.org/en-US/observatory) | Security settings of the site | No |
| [MXToolbox](https://mxtoolbox.com) | Email settings | No |
| **Words, links, history, company** | | |
| [AlsoAsked](https://alsoasked.com), [AnswerThePublic](https://answerthepublic.com) | Questions people ask. Limited free use | Depends on use |
| [Ahrefs Backlink Checker](https://ahrefs.com/backlink-checker/), [Moz Link Explorer](https://moz.com/link-explorer) | A view of a competitor's links | Moz only |
| [Ahrefs Webmaster Tools](https://ahrefs.com/webmaster-tools) | Links and errors of your own site | Yes |
| [Wayback Machine](https://web.archive.org) | Old version of a page, old addresses | No |
| [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr) | Registration, head office, directors (France) | No |
| [Microsoft Clarity](https://clarity.microsoft.com) | See where visitors click, after their consent | Yes |

### Paid, optional

| Tool | Used for | Price |
|---|---|---|
| [OpenRouter](https://openrouter.ai), with `ai.py` | Ask the AI assistants automatically | 1 to 15 cents per answer |
| [Semrush](https://www.semrush.com), [SE Ranking](https://seranking.com), [Haloscan](https://www.haloscan.com), [DataForSEO](https://dataforseo.com) | Search volumes, positions, competitors. These are estimates | Only if you already have them |

When to use each one, how to read the result and what to do if it refuses: [tools sheet](references/tools.md).

## Which tool for which improvement

| You want to | Find the problem | Fix | Check |
|---|---|---|---|
| **Be in Google** | Search Console, URL Inspection | Indexing setting, robots.txt | "Test live URL", right away |
| **Be in Bing, Brave, Copilot** | Bing Webmaster Tools | Import the site, submit the sitemap | Same tool, after 1 to 2 weeks |
| **Let AI assistants in** | `crawl.py`, Cloudflare | robots.txt, Cloudflare rules | Server logs: code 200 |
| **Have text readable without JavaScript** | `crawl.py`, then `screen.py` | The developer | Ctrl+U, search for a price |
| **Repair dead pages** | `crawl.py`, Screaming Frog | Site redirects | Run the same tool again |
| **Clean the sitemap** | `crawl.py`, Search Console | The site's SEO plugin | Search Console, Sitemaps |
| **Link pages together** | `crawl.py`, Screaming Frog | Links in the texts | Run the same tool again |
| **Speed up the site** | `speed.py`, PageSpeed Insights | Squoosh, cache, fewer scripts | Real visitors, after 28 days |
| **Choose the right words** | Search Console, Trends, AlsoAsked | One page per need | `rankings.py`, after 2 to 3 months |
| **Rewrite titles and descriptions** | `crawl.py`, Search Console | The site's SEO fields | Clicks, after 4 weeks |
| **Improve a text** | The top 3 results in Google | Your facts, prices, photos, cases | Search Console, after 1 to 3 months |
| **Show prices, reviews, products** | Rich Results Test | SEO plugin or JSON-LD | Same test, then Schema Validator |
| **Be found nearby** | Google Maps, like a customer | Google Business Profile, Bing Places, Apple | Calls and directions, every month |
| **Get reviews** | Google Business Profile | Link or QR code sent to everyone | Number and dates, every month |
| **Be cited by AI** | `ai.py`, or by hand | Your text, then the sites they cite | Same questions, after 1 month |
| **Receive links** | Search Console, Ahrefs Backlink Checker | Partners, press, trade directories | Search Console, after 1 to 3 months |
| **Images and videos** | `crawl.py`, Google Images | Alt text, YouTube channel | Search Console, Image or Video type |
| **Cookies in order (EU)** | `screen.py --reject` | Banner settings | Run again: nothing before consent |
| **A site everyone can use** | Keyboard alone, WAVE | The developer | WAVE, then the keyboard |
| **More leads** | Analytics, Microsoft Clarity | Short form, visible phone number | Leads, same length before and after |
| **Understand a drop** | `access.py`, Google Search Status | Depends on the cause found | Same period, the year before |
| **Check for hacking** | `crawl.py`, Search Console, Sucuri | A professional | Search Console, request a review |

<details>
<summary>Where to make the fix: WordPress, Shopify, PrestaShop, Wix, custom</summary>

| Site built with | Titles and descriptions | Redirects | Sitemap |
|---|---|---|---|
| WordPress | Yoast, Rank Math or SEOPress, only one at a time | Redirection plugin or Rank Math | Made by the SEO plugin |
| Shopify | Bottom of the product, "Search engine listing" | Content > Menus > URL redirects | Automatic |
| PrestaShop | SEO tab of the product | SEO tab, "Redirection page" | Through a module |
| Wix, Squarespace | SEO settings of each page | Wix: redirect manager. Squarespace: "URL mappings" | Automatic |
| Custom | The developer, in the page template | Server setting | Built from the database |

</details>

## The 180 checks

Click a subject to see its checks.

<details>
<summary><b>Being visible</b> (16): robots, hidden pages, sitemap</summary>

| Code | Check | Severity |
|---|---|---|
| A1 | The important pages are in Google | Blocking |
| A2 | No "noindex" set by mistake | Blocking |
| A3 | The robots.txt file responds and blocks nothing useful | Blocking |
| A4 | The firewall and the host let the good bots through | Blocking |
| A5 | The Cloudflare settings are reviewed (if the site uses it) | Important |
| A6 | The AI search bots are allowed | Blocking |
| A7 | The choice on AI training is deliberate | Important |
| A8 | The site is included in Google Search's AI | Important |
| A9 | No tag forbids snippets by mistake | Blocking |
| A10 | The important text is in the initial code | Blocking |
| A11 | The important pages are in Bing | Important |
| A12 | The important pages are in Brave | Important |
| A13 | No penalty and no security alert | Blocking |
| A14 | The site has not been silently hacked | Blocking |
| A15 | Nothing private is visible | Blocking |
| A16 | Pages to be removed are removed the right way | Important |

How to check each point: [Being visible sheet](references/A-visibility.md)

</details>
<details>
<summary><b>Technical</b> (23): addresses, links, speed, structured data</summary>

| Code | Check | Severity |
|---|---|---|
| B1 | One single URL per page, in https | Important |
| B2 | The official version (canonical) is clear | Important |
| B3 | Pages that are gone really answer 404 or 410 | Important |
| B4 | Redirects are short and of the right type | Important |
| B5 | The server does not go down | Blocking |
| B6 | The sitemap contains only good pages | Important |
| B7 | Internal links are real links, with clear words | Important |
| B8 | No important page is orphaned | Important |
| B9 | The phone version contains everything and can be read right away | Blocking |
| B10 | The Back button works | Important |
| B11 | Real-world speed is good | Important |
| B12 | No decision comes from a tool score | Important |
| B13 | Pages are not too heavy | Important |
| B14 | Pagination and filters are under control | Important |
| B15 | Structured data is accurate and useful | Important |
| B16 | The company is described only once, cleanly | Useful |
| B17 | Site name and icon display well in Google | Useful |
| B18 | Search engines are told about changes | Useful |
| B19 | Server logs are read (medium or large site) | Useful |
| B20 | Every release is checked | Important |
| B21 | The public cannot post spam | Important |
| B22 | URLs are simple and stable | Useful |
| B23 | No time is wasted on minor topics | Useful |

How to check each point: [Technical sheet](references/B-technical.md)

</details>
<details>
<summary><b>Pages and titles</b> (24): titles, evidence, prices, duplicate pages</summary>

| Code | Check | Severity |
|---|---|---|
| C1 | Each page answers the right need | Important |
| C2 | A real page for each offer | Important |
| C3 | The page brings something the others do not have | Important |
| C4 | The answer is at the top, in complete sentences | Important |
| C5 | Title tag, main heading and URL say the same thing | Important |
| C6 | The description makes people want to click | Useful |
| C7 | The facts are accurate and the same everywhere | Important |
| C8 | The dates tell the truth | Important |
| C9 | Readers know who is speaking and how to reach them | Important |
| C10 | Texts written with AI are proofread | Important |
| C11 | No mass-produced pages without value | Blocking |
| C12 | City pages are genuine | Important |
| C13 | Sensitive topics are handled by a named expert | Important |
| C14 | Comparisons and rankings are honest | Important |
| C15 | The price is public and in text | Important |
| C16 | The FAQ serves the reader | Useful |
| C17 | Images and documents are readable by a machine | Important |
| C18 | Old content is sorted, not razed | Important |
| C19 | Nearly won queries are worked on first | Important |
| C20 | The blog stays close to what is sold | Important |
| C21 | Nothing is hidden or reserved for bots | Blocking |
| C22 | The content is yours, and the original comes up first | Important |
| C23 | The proof can be verified | Important |
| C24 | The audit contains no myth | Important |

How to check each point: [Pages and titles sheet](references/C-content.md)

</details>
<details>
<summary><b>AI answers</b> (16): what they say about you, and from which sites</summary>

| Code | Check | Severity |
|---|---|---|
| D1 | What AI assistants say about the company is true | Important |
| D2 | The list of questions is good and frozen | Important |
| D3 | Each question is asked several times, in neutral conditions | Important |
| D4 | Four results are counted separately | Important |
| D5 | The free AI reports are read every month | Important |
| D6 | The company is present on the sites that AI assistants cite | Important |
| D7 | Google and ChatGPT are judged separately | Important |
| D8 | The ChatGPT business profile is claimed by the company | Important |
| D9 | No attempt to deceive AI assistants | Important |
| D10 | No money spent on fake AI recipes | Useful |
| D11 | An AI agent can use the site | Useful |
| D12 | Google's new European features are understood | Important |
| D13 | Readers can add the site to their favorites in Google | Useful |
| D14 | The effect of AI work is proven with a control group | Important |
| D15 | The paid AI tracking tool is useful | Important |
| D16 | New features still closed or experimental can wait | Useful |

How to check each point: [AI answers sheet](references/D-ai.md)

</details>
<details>
<summary><b>Google Business Profile and reviews</b> (17): contact details, hours, reviews</summary>

| Code | Check | Severity |
|---|---|---|
| E1 | The business is entitled to a Google Business Profile | Blocking |
| E2 | The address on the profile is a real workplace | Blocking |
| E3 | One profile per location, under the real name | Blocking |
| E4 | The primary category is the most specific one | Important |
| E5 | The business owns its profile | Important |
| E6 | The profile is complete and accurate | Important |
| E7 | Real photos, useful posts | Useful |
| E8 | Verification and suspension are prepared for | Important |
| E9 | Reviews are requested from everyone, with nothing offered | Important |
| E10 | Reviews are regular, recent and answered | Important |
| E11 | Fake reviews, blackmail and missing reviews are handled properly | Important |
| E12 | No self-awarded stars | Important |
| E13 | Name, address and phone number are the same everywhere | Important |
| E14 | The other maps are filled in | Useful |
| E15 | The page linked from the profile covers the service and the city | Important |
| E16 | Rankings are measured on a map, not from the office | Important |
| E17 | Actions are tracked, not views | Important |

How to check each point: [Google Business Profile and reviews sheet](references/E-local.md)

</details>
<details>
<summary><b>Links and social networks</b> (16): who talks about you, and where</summary>

| Code | Check | Severity |
|---|---|---|
| F1 | The links received are known | Important |
| F2 | No links bought or exchanged in bulk | Blocking |
| F3 | No panic over "toxic links" | Important |
| F4 | Links to dead pages are recovered | Important |
| F5 | Real mentions arrive every quarter | Important |
| F6 | Directories are chosen for their visitors | Important |
| F7 | No part of the site is rented out | Blocking |
| F8 | A purchased domain has a clean past | Important |
| F9 | Social networks are used to be found, not to "rank higher" | Important |
| F10 | YouTube is used where Google shows videos | Important |
| F11 | LinkedIn is public and original (business-to-business activities) | Important |
| F12 | Reddit, forums, GitHub: a person, not an ad | Important |
| F13 | The brand is not confused with another | Important |
| F14 | Wikipedia and Wikidata: only if the criteria are met | Useful |
| F15 | Providers are under control | Important |
| F16 | The review platform is the one used in the trade | Important |

How to check each point: [Links and social networks sheet](references/F-reputation.md)

</details>
<details>
<summary><b>Languages and images</b> (12): versions per country, images, videos</summary>

| Code | Check | Severity |
|---|---|---|
| G1 | A foreign version exists only if the business serves that country | Important |
| G2 | One URL per language, with no forced redirect | Important |
| G3 | The hreflang tags point to each other | Important |
| G4 | Translations are reviewed and adapted | Important |
| G5 | Mandatory languages are respected | Important |
| G6 | Small search engines do not need a separate budget | Useful |
| G7 | China, Russia, Korea, Czechia: only if targeted | Useful |
| G8 | Results for a country are tested correctly | Useful |
| G9 | The video that matters has its own page | Important |
| G10 | Photos can appear in Google Images and Lens | Useful |
| G11 | Discover and News are a bonus | Important |
| G12 | Apps and marketplaces have their own rules | Useful |

How to check each point: [Languages and images sheet](references/G-countries-images.md)

</details>
<details>
<summary><b>Type of site</b> (16): store, media, software, directory, migration</summary>

| Code | Check | Severity |
|---|---|---|
| H1 | Shop: feed and pages say the same thing | Important |
| H2 | Shop: photos, barcodes and variants are clean | Important |
| H3 | Shop: out-of-stock and discontinued products are handled well | Important |
| H4 | Shop: the product page really helps people choose | Important |
| H5 | Shop: no reason for suspension | Blocking |
| H6 | Shop: reviews and stars come from real buyers | Important |
| H7 | Shop: what really exists in France is known | Useful |
| H8 | Media: who writes, who pays, what date | Important |
| H9 | Online software: open pricing and documentation | Important |
| H10 | Directory or comparison site: data that others do not have | Important |
| H11 | Regulated trades: their own rules are applied | Important |
| H12 | The site's tool (CMS) is set up properly | Important |
| H13 | Next.js or React site: correct rendering, codes and titles | Important |
| H14 | Migration: prepared line by line | Blocking |
| H15 | Migration: clean launch day | Blocking |
| H16 | Migration: monitored for a long time, with the risk announced | Important |

How to check each point: [Type of site sheet](references/H-site-types.md)

</details>
<details>
<summary><b>Law</b> (15): legal notice, cookies, forms (France and EU)</summary>

| Code | Check | Severity |
|---|---|---|
| I1 | Legal notice is complete | Important |
| I2 | Cookie banner: refusing is as simple as accepting | Blocking |
| I3 | Analytics and session recording: framework chosen | Important |
| I4 | Forms: clear information, single purpose | Important |
| I5 | Email and phone prospecting within the rules | Important |
| I6 | Online sales: terms of sale, prices, mandatory buttons | Blocking |
| I7 | Genuine promotions | Important |
| I8 | Accessibility (site usable with a disability): obligation verified | Important |
| I9 | No fake reviews; review display rules respected | Blocking |
| I10 | Advertising disclosed: articles, links, influencers | Important |
| I11 | Proven claims: "No. 1", labels, ecology | Important |
| I12 | Competitors mentioned fairly | Important |
| I13 | Texts, images and data: rights in hand | Important |
| I14 | AI is disclosed when the law requires it | Important |
| I15 | Attacks and disputes: the right route, quickly | Important |

How to check each point: [Law sheet](references/I-law.md)

</details>
<details>
<summary><b>Measurement</b> (9): Search Console, analytics, traffic drop</summary>

| Code | Check | Severity |
|---|---|---|
| J1 | Real leads and sales are counted | Blocking |
| J2 | The analytics tool is installed correctly | Important |
| J3 | Gaps between tools are explained | Important |
| J4 | The reference is Search Console, in clicks | Important |
| J5 | A drop is diagnosed in order | Important |
| J6 | Expectations for recovery after a drop are realistic | Important |
| J7 | Visits from AI assistants are counted | Important |
| J8 | Every change is dated and tested | Important |
| J9 | A one-page dashboard exists | Important |

How to check each point: [Measurement sheet](references/J-measurement.md)

</details>
<details>
<summary><b>Usability and security</b> (7): accessibility, AI agents, protecting the site</summary>

| Code | Check | Severity |
|---|---|---|
| K1 | The offer is clear within 5 seconds | Important |
| K2 | Form and payment are simple | Important |
| K3 | Everyone can read and click | Important |
| K4 | The site is up to date and all access is known | Important |
| K5 | A backup has already been restored | Important |
| K6 | Subdomains, headers and emergency plan | Important |
| K7 | Stolen content or false complaint: response ready | Important |

How to check each point: [Usability and security sheet](references/K-usability-security.md)

</details>
<details>
<summary><b>Preparing the audit</b> (5): purpose, access, starting snapshot</summary>

| Code | Check | Severity |
|---|---|---|
| P1 | The goal of the audit is written down | Important |
| P2 | Access is given as read-only | Important |
| P3 | The free tools are connected right away | Important |
| P4 | The starting snapshot is taken | Important |
| P5 | The dates that distort the reading are noted | Important |

How to check each point: [Preparing the audit sheet](references/P-prepare.md)

</details>
<details>
<summary><b>Delivering the report</b> (4): handover, follow-up</summary>

| Code | Check | Severity |
|---|---|---|
| L1 | Every finding has an example, a cause, a consequence | Important |
| L2 | The result counts problems, without a score that hides them | Important |
| L3 | Ten actions at most, in the right order | Important |
| L4 | Nothing is promised | Important |

How to check each point: [Delivering the report sheet](references/L-handover.md)

</details>

## Advice not to follow

| What you hear | Reality |
|---|---|
| You need an llms.txt file | Google ignores it. No proof of any effect elsewhere |
| You need 1,500 words per page | Google has no preferred word count |
| Google scores you 43 out of 100 | That score comes from a tool, not from Google |
| Changing the date makes a page rise | No, Google says so in writing |
| You must clean toxic links every month | Useless for most sites, and risky |

<details>
<summary>The 32 myths</summary>

| What you hear | Reality |
|---|---|
| You need 1,500 words | Google: no preferred word count. No ideal length for AI either |
| You need a keyword density | No official percentage; forced repetition is prohibited |
| You must fill in the "keywords" tag | Google does not use it |
| Changing the date moves you up | No, stated in writing by Google |
| E-E-A-T is a ranking score | No. Several signals point in that direction, but there is no score |
| Google gives you 43 out of 100 | That is a tool's score (Lighthouse, Ahrefs, Semrush…) |
| DA or DR is a Google factor | No. No tool has access to ranking data |
| Duplicate content is punished | Not in itself. Copying others is |
| You must clean up toxic links every month | Pointless for most sites, and risky |
| Likes move you up in Google | No evidence |
| Paying for Google Ads helps free rankings | No, stated in writing by Google |
| You need a single H1 and a perfect order | Not for rankings. The order helps screen readers |
| An old domain or a .com ranks better | No |
| A 404 penalizes the site | Normal if the page no longer exists |
| You need an llms.txt | Google ignores it. No evidence of any effect elsewhere |
| You need "special AI" markup | Google does not ask for it; two studies with no proven gain |
| You must cut the text into small blocks for AI | Google: not necessary. Structuring for the reader is enough |
| Adding statistics gives +40% in AI assistants | Laboratory figure from 2023, rejected as a general promise |
| FAQ markup gives you space in Google | Display removed on 2026-05-07 |
| Being first on Bing is enough for ChatGPT | Outdated. Bing is only one source among others |
| Reddit is the no. 1 source for AI assistants | Outdated for ChatGPT since August 2026 |
| One search by a Brave user is enough to get into Brave | The tests failed |
| Blocking Google-Extended removes you from AI Overviews | No. It affects the training of Gemini models and the sources of the Gemini app, not Google Search |
| AI answers are not available in France | False since 2026-07-22 |
| Search Console does not show AI clicks | False since 2026-12-01 |
| You must sign up for Google News | Sign-up no longer exists |
| 50% of searches are voice searches | False |
| Photos with GPS coordinates help the Google Business Profile | No measured effect |
| AI traffic converts 23 times better | Measured on a single site. A study of 973 shops says the opposite |
| GA4 is banned, or GA4 is exempt from consent (France and EU) | Both are false or not demonstrated |
| The obligation to disclose AI has been postponed (in the EU) | False. It has applied since 2026-08-02 |
| Every brochure site must be accessible by law (in France and the EU) | The obligation mainly covers online sales to consumers, with an exemption for very small service businesses |

</details>

## Comparison with claude-seo

[claude-seo](https://github.com/AgriciDaniel/claude-seo) is a very complete SEO skill by another author. Both skills audited the same ten French websites, with the same request.

**8 wins for audit-seo-geo, 2 for claude-seo, on 10 sites.** Only 2 of the wins are clear. Average: 24.9 against 22.8 out of 30.

![Scores of audit-seo-geo: average, by criterion and by site.](images/scores-audit-seo-geo-light.png)

![Scores of claude-seo: average, by criterion and by site.](images/scores-claude-seo-light.png)

For each site, a judge read both reports without knowing who wrote them, checked the facts on the site, then scored six criteria out of 5. The judge chooses on the whole and can prefer the audit with slightly fewer points.

**Take these figures with caution.**

- The judges are AI models, and the author of this skill organized the match.
- The match was played in French, with the French edition of `audit-seo-geo` (version 8). This English edition is a translation of version 9, which fixes the defects the judges reported. It has not played the match again.
- `audit-seo-geo` could question ChatGPT and Perplexity through a paid service, $0.70 at most per site, except on the news site. `claude-seo` could not.
- The news site had already been used to develop `audit-seo-geo`. Its sitemap of 35,000 addresses blocked the crawl: one line of the script was corrected during the audit.
- An eleventh site was removed: it cut off access because both audits were reading it at the same time.

<details>
<summary>The figures, site by site</summary>

| Site | audit-seo-geo | claude-seo | The judge's choice |
|---|---|---|---|
| Plumber, 14 pages | 25 | 25 | claude-seo, narrowly |
| Hotel and restaurant | 23 | 25 | claude-seo, narrowly |
| Invoicing software | 25 | 22.5 | audit-seo-geo, narrowly |
| Dental practice | 25 | 22 | audit-seo-geo, narrowly |
| Chocolate maker, online store | 27 | 20 | audit-seo-geo, clearly |
| Health nonprofit | 24 | 24.5 | audit-seo-geo, narrowly |
| Training provider | 24 | 20 | audit-seo-geo, clearly |
| Organic store in several languages | 25 | 22 | audit-seo-geo, narrowly |
| Online lease templates | 25 | 22.5 | audit-seo-geo, narrowly |
| News site | 26 | 24.5 | audit-seo-geo, narrowly |

</details>

### What three AI models say

On December 16, 2026, three AI models read both skills, shown as A and B, and scored each one out of 100. One run per model.

| Model | audit-seo-geo | claude-seo |
|---|---|---|
| ChatGPT | 85 | 83 |
| Gemini, on excerpts | 86 | 80 |
| Claude | 85 | 72 |

Gemini had added up its own points wrong: the totals here are the sum of its scores. All three would choose `audit-seo-geo` to audit a site. All three gave `claude-seo` one more point on classic SEO, because of keywords and competitors. The version they read had no such part; this one does, and has not been scored again.

## Cost and limits

- **Free**, except one optional step: asking the AI assistants automatically, with an OpenRouter key. The price is shown first, and you set the ceiling. Without a key, you ask the questions by hand.
- **Your positions in Google** cannot be collected automatically: Google's rules forbid robots without permission. Someone has to open the result pages, or give access to Search Console.
- **Search volumes**: the skill gives none. Free tools only publish rounded figures, and it never invents one.
- **Large sites**: it reads some of the pages, not all.
- **Tested on Windows**, with Python 3.12. The scripts use only Python's standard library, but nobody has reported a run on macOS or Linux yet.
- **The English edition is young**: one real US site so far, plus the automatic checks. If something breaks, please open an issue.
- **Law**: the legal checks describe France and the European Union. Elsewhere, skip them and ask a local lawyer. In France and the EU, have them confirmed by a professional.
- **Date of the rules**: December 15, 2026. After three months, check again the ones about robots and AI assistants.

## Privacy

The scripts run on your computer, and Inno-Mation receives nothing. They contact the audited site, the competitors you name, web.archive.org and Google's public services (PageSpeed Insights, Search Status, Tag Manager). Search Console, Analytics and OpenRouter are contacted only if you give a key, and each key goes only to its own service. Details: [PRIVACY.md](PRIVACY.md).

Questions or problems: open an [issue](https://github.com/inno-mation69/audit-seo-geo/issues) or write to contact@inno-mation.com.

## What is in this repository

| Folder | Contents |
|---|---|
| [`SKILL.md`](SKILL.md) | The method Claude follows, step by step |
| [`references/`](references/) | The check sheets with their sources, the tools, the AI robots, the dates to know |
| [`scripts/`](scripts/) | The Python tools |
| [`assets/`](assets/) | The templates for the report and the webmaster's file, the questions to ask AI assistants |
| [`example/`](example/) | A full report, on an invented site |
| [`tests/`](tests/) | Twenty-seven automatic checks of the scripts, on a fake site full of known defects and on a clean one. Run `python tests/run_tests.py .` |

## License

[MIT](LICENSE). You can use, change and share this skill, including in paid work, as long as you keep the license notice.
