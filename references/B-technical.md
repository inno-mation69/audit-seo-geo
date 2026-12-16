# Phase B. Technical

The mechanics of the site: URLs, redirects, speed, links, releases.

## B1. One single URL per page, in https

Important · low effort · Public · OFFICIAL

- How to check: Test the 4 versions: http, https, with and without www; then with and without the final "/".
- Good result: Only one answers 200, the others go to it in one 301 or 308 redirect (two at most). Certificate renewed automatically.
- Mistake to avoid: Two versions open; certificate expired on a weekend.
- Sources: https://developers.google.com/search/docs/crawling-indexing/url-structure https://support.google.com/webmasters/answer/9370220 https://support.google.com/webmasters/answer/11396518

## B2. The official version (canonical) is clear

Important · medium effort · Public · OFFICIAL

- How to check: Look for "canonical" in the code; compare with the one chosen by Google (URL Inspection).
- Good result: One single tag per page. Page to show: pointing to itself, identical to the sitemap and the internal links. Duplicate: pointing to the main version.
- Mistake to avoid: Every page with the home page as canonical. A canonical to an unknown domain: possible hack.
- Sources: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure

## B3. Pages that are gone really answer 404 or 410

Important · low effort · Public · OFFICIAL

- How to check: Open a made-up URL and read the response code (curl -sI). Test all the URLs in the sitemap and the menu, then the old URLs known to web.archive.org. Pages report > "Soft 404" and "Not found (404)".
- Good result: 404 or 410, helpful error page; no internal link to a dead page.
- Mistake to avoid: Redirecting everything to the home page: Google treats this as a soft 404. Panicking over normal 404s.
- Sources: https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics https://support.google.com/webmasters/answer/7440203

## B4. Redirects are short and of the right type

Important · low effort · Public · OFFICIAL

- How to check: curl -sIL old-url: count the steps.
- Good result: Permanent move: 301 or 308. Temporary: 302 or 307. One step, 3 at most (rule of thumb), ending in 200 on an equivalent page.
- Mistake to avoid: 302 forgotten on a permanent move; chain http → https → www → new page; step blocked by robots.txt.
- Sources: https://developers.google.com/search/docs/crawling-indexing/301-redirects https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors

## B5. The server does not go down

Blocking · medium effort · Needs account access · OFFICIAL

- How to check: Search Console > Settings > Crawl stats; free monitoring every 5 minutes.
- Good result: 5xx errors close to zero. Maintenance: code 503 with Retry-After, 2 days at most.
- Mistake to avoid: "Under maintenance" page in code 200. Answering 404 during an outage: Google believes the pages are deleted. 503 on robots.txt: all crawling stops.
- Sources: https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors https://developers.google.com/crawling/docs/troubleshooting/http-status-codes https://developers.google.com/search/docs/crawling-indexing/pause-online-business

## B6. The sitemap contains only good pages

Important · low effort · Public · OFFICIAL

- How to check: Open /sitemap.xml; test every URL; compare the dates with the real changes. Read the whole list of URLs. Also open /sitemap.xml when robots.txt declares another one.
- Good result: Only pages that are in 200, indexable and canonical. True "lastmod" dates. Submitted to Google and to Bing.
- Mistake to avoid: Today's date everywhere at each release: search engines stop believing it. Another domain's sitemap declared in robots.txt, left over from a copy or a move.
- Sources: https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap https://support.google.com/webmasters/answer/7451001

## B7. Internal links are real links, with clear words

Important · medium effort · Public · OFFICIAL

- How to check: Right-click > Inspect on 10 links: there must be <a href="URL">.
- Good result: 100% of important links in <a href>, with text that says where they lead.
- Mistake to avoid: JavaScript button without a URL; "click here" everywhere; always the same exact keyword.
- Sources: https://developers.google.com/search/docs/crawling-indexing/links-crawlable https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure https://zyppy.com/seo/google-updates-punish-good-seo/

## B8. No important page is orphaned

Important · medium effort · Public · OFFICIAL

- How to check: Compare the sitemap list with the list of pages found by following links (Screaming Frog, free up to 500 URLs).
- Good result: Each key page receives several links from pages on the same topic.
- Mistake to avoid: Counting on the sitemap alone; 100 links in the footer.
- Sources: https://developers.google.com/search/docs/crawling-indexing/links-crawlable https://help.openai.com/en/articles/20001203-offline-web-search-for-chatgpt-workspaces https://www.searchpilot.com/resources/case-studies/seo-split-test-lessons-increasing-internal-linking

## B9. The phone version contains everything and can be read right away

Blocking · medium effort · Public · OFFICIAL

- How to check: Open 5 pages on a phone from Google.
- Good result: Same text as on a computer. Partial banner, content visible behind it.
- Mistake to avoid: Removing text on mobile: Google indexes only this version. Sending visitors to a separate consent page.
- Sources: https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/

## B10. The Back button works

Important · low effort · Public · PROHIBITED

- How to check: Phone, private window, ads on: Google > page > wait > Back. On 5 pages.
- Good result: Immediate return.
- Mistake to avoid: Letting an ad script alter the history: the site remains responsible. Penalized since 2026-06-15.
- Sources: https://developers.google.com/search/blog/2026/04/back-button-hijacking https://developers.google.com/search/docs/essentials/spam-policies

## B11. Real-world speed is good

Important · medium effort · Public · OFFICIAL

- How to check: pagespeed.web.dev, top block "real users"; Core Web Vitals report in Search Console. Empty block: the site does not have enough visits, this is not a failure; in that case read the simulated test, as an indication.
- Good result: On a phone, the content appears quickly, the buttons respond right away and nothing moves while reading. Thresholds, for 75% of visits, over 28 days: main content display (LCP) ≤ 2.5 s; response to a click (INP) ≤ 200 ms; stable page (CLS) ≤ 0.1.
- Mistake to avoid: Judging the day after a fix. Spending weeks going from "good" to "perfect".
- Sources: https://developers.google.com/search/docs/appearance/page-experience https://web.dev/articles/defining-core-web-vitals-thresholds https://web.dev/articles/optimize-lcp

## B12. No decision comes from a tool score

Important · low effort · Rule for the auditor · FALSE (myth)

- How to check: For each alert, ask: which page loses what?
- Good result: The score is used to compare or to sort.
- Mistake to avoid: "Google gives you 43/100": false. Aiming for 100/100.
- Sources: https://web.dev/articles/optimize-lcp https://developers.google.com/speed/docs/insights/v5/about https://developer.chrome.com/docs/lighthouse/performance/performance-scoring

## B13. Pages are not too heavy

Important · medium effort · Public · OFFICIAL (2 MB and 64 MB); whole page: EXPERT OPINION

- How to check: curl -s --compressed URL | wc -c on the largest pages. Then the whole page, scrolled to the bottom: lazy-loaded images, videos and scripts included.
- Good result: HTML under 2 MB uncompressed (aim for much less), PDF under 64 MB: Google's limits. Common rule of thumb for the whole page on a phone: less than 3 MB, and no image over 300 KB without a reason.
- Mistake to avoid: Looking at the compressed size. Whatever exceeds the limit is ignored without any message. Saying "pass" after weighing the code alone: images often weigh ten times more.
- Sources: https://developers.google.com/search/docs/crawling-indexing/googlebot https://developers.google.com/crawling/docs/crawlers-fetchers/overview-google-crawlers

## B14. Pagination and filters are under control

Important · high effort · Public · OFFICIAL

- How to check: Open page 2 of a list; count the URLs with "?" in the crawl stats.
- Good result: Page 2 names itself as the official version (canonical), and a real link leads to it. Filters of no interest blocked in robots.txt; already in Google: noindex left readable, or 404. Blocking them afterward saves bot visits, but the URL can come back without text in Google if other pages link to it. Empty combination = 404.
- Mistake to avoid: Canonical from all pages to page 1. Thousands of filter URLs.
- Sources: https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading https://developers.google.com/crawling/docs/faceted-navigation https://developers.google.com/search/docs/crawling-indexing/crawling-managing-faceted-navigation

## B15. Structured data is accurate and useful

Important · medium effort · Public · OFFICIAL

- How to check: search.google.com/test/rich-results on one template of each page; then validator.schema.org.
- Good result: Zero errors; each value is also visible on screen; the GPS point falls on the right address; types still displayed by Google.
- Mistake to avoid: Piling up types "for AI". Promising stars or FAQs in Google: the FAQ display has been removed since 2026-05-07.
- Sources: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide https://developers.google.com/search/docs/appearance/structured-data/search-gallery https://developers.google.com/search/docs/appearance/structured-data/carousels-beta

## B16. The company is described only once, cleanly

Useful · low effort · Public · OFFICIAL

- How to check: Look for "Organization" or "LocalBusiness" in the code of the home page.
- Good result: Name, legal name, site URL, logo, VAT number, real profiles (sameAs). Breadcrumb and Article where they are useful.
- Mistake to avoid: A different description on each page; expecting a rise in rankings.
- Sources: https://developers.google.com/search/docs/appearance/structured-data/organization https://developers.google.com/search/docs/appearance/structured-data/article https://developers.google.com/search/docs/appearance/structured-data/breadcrumb

## B17. Site name and icon display well in Google

Useful · low effort · Public · OFFICIAL

- How to check: Search for the brand on a phone.
- Good result: WebSite markup on the home page (name, url). Square icon, larger than 48 × 48 px, in PNG or ICO, fixed URL.
- Mistake to avoid: Icon only in SVG or WebP: these formats are not on Google's list.
- Sources: https://developers.google.com/search/docs/appearance/favicon-in-search https://developers.google.com/search/docs/appearance/site-names https://developers.google.com/search/docs/appearance/sitelinks

## B18. Search engines are told about changes

Useful · low effort · Public · OFFICIAL

- How to check: Check IndexNow (Bing and others, not Google); for Google: sitemap, links, one indexing request at most.
- Good result: Sent at the time of the real change; 10,000 URLs at most per submission; 5 minutes between two submissions of the same page.
- Mistake to avoid: Paying for "guaranteed indexing". Using Google's Indexing API for anything other than job postings and live videos.
- Sources: https://www.indexnow.org/faq https://www.indexnow.org/searchengines.json https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a

## B19. Server logs are read (medium or large site)

Useful · medium effort · Needs account access · OFFICIAL

- How to check: Count visits by bot, by code and by page; verify identity by IP address.
- Good result: Useful pages receive 200s; no spike in errors.
- Mistake to avoid: Believing the bot's name, which is easy to copy. Taking a bot visit for a citation.
- Sources: https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests https://support.google.com/webmasters/answer/9679690 https://www.bing.com/toolbox/verify-bingbot

## B20. Every release is checked

Important · medium effort · Ask the owner · EXPERT OPINION

- How to check: Within the hour, on one page of each type: code, noindex, robots.txt, canonical, title, text without JavaScript, form.
- Good result: No difference from the crawl taken before; rollback possible.
- Mistake to avoid: Looking only at the home page: a broken template affects every page of the same type.
- Sources: https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript https://developers.google.com/search/docs/crawling-indexing/website-testing

## B21. The public cannot post spam

Important · medium effort · Public · OFFICIAL

- How to check: Search for site:example.com inurl:profile, inurl:comment, inurl:?s= ; with the owner's agreement, create a test piece of content.
- Good result: Moderation, links in ugc or nofollow, new accounts in noindex.
- Mistake to avoid: Forgotten forum or form, filled by bots.
- Sources: https://developers.google.com/search/docs/monitor-debug/prevent-abuse https://developers.google.com/search/updates https://developers.google.com/search/docs/monitor-debug/security/prevent-malware

## B22. URLs are simple and stable

Useful · medium effort · Public · OFFICIAL

- How to check: Sort the sitemap by length and by number of "?".
- Good result: Words, hyphens, few parameters.
- Mistake to avoid: Changing good old URLs "for SEO": a migration risk for almost nothing.
- Sources: https://developers.google.com/search/docs/crawling-indexing/url-structure https://developers.google.com/search/docs/fundamentals/seo-starter-guide https://developers.google.com/search/docs/ranking/ranking-systems-guide

## B23. No time is wasted on minor topics

Minor · low effort · Rule for the auditor · OFFICIAL

- How to check: Check whether the topic really concerns the site.
- Good result: Crawl budget: mostly very large sites. AMP: no need to create it. Lighthouse "Agentic Browsing": indicative.
- Mistake to avoid: Billing a small site for these topics.
- Sources: https://developers.google.com/crawling/docs/crawl-budget https://developers.google.com/crawling/docs/crawlers-fetchers/overview-google-crawlers https://web.dev/blog/crux-experimental-soft-navs
