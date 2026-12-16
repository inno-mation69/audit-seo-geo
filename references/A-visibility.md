# Phase A. Can the site be seen?

Can the site be read by Google, Bing, Brave and the AI assistants? As long as the answer is no, the rest waits.

## A1. The important pages are in Google

Blocking · low effort · Needs account access · OFFICIAL

- How to check: Search Console > URL Inspection, on the 10 key pages; then the Indexing > Pages report.
- Good result: 10 out of 10 indexed, with the right canonical URL. Unimportant pages excluded: normal.
- Mistake to avoid: Relying on "site:" alone, or wanting 100% of URLs indexed.
- Sources: https://developers.google.com/search/docs/essentials/technical https://support.google.com/webmasters/answer/7440203 https://support.google.com/webmasters/answer/9012289

## A2. No "noindex" set by mistake

Blocking · low effort · Public · OFFICIAL

- How to check: Look for "noindex" in the page code (Ctrl+U) AND in the header (curl -sI URL, X-Robots-Tag line). Without a terminal: ask the webmaster whether the header contains noindex. WordPress: Settings > Reading. Look at every page that sells, beyond the home page.
- Good result: No useful page under "Excluded by 'noindex' tag".
- Mistake to avoid: Looking only at the page: the header is invisible to the eye.
- Sources: https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag https://wordpress.org/documentation/article/settings-reading-screen/ https://make.wordpress.org/core/2019/09/02/changes-to-prevent-search-engines-indexing-sites/

## A3. The robots.txt file responds and blocks nothing useful

Blocking · low effort · Public · OFFICIAL

- How to check: Open /robots.txt on the site and on each subdomain. Look for "Disallow: /".
- Good result: Code 200 (or 404 = no restriction). Pages, images, CSS and JavaScript allowed.
- Mistake to avoid: The test version's block left in place on the live site. Believing that the "*" rules add to those of a named bot: it follows only the rules under its own name (combined if they are written in several places).
- Sources: https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors

## A4. The firewall and the host let the good bots through

Blocking · medium effort · Needs account access · OFFICIAL

- How to check: Read the security events and the server logs over 30 days: codes 403, 429, 503 for Googlebot, Bingbot, OAI-SearchBot, PerplexityBot, Claude-SearchBot. Compare the IP addresses with the official lists.
- Good result: Almost nothing but 200 codes on public pages.
- Mistake to avoid: Concluding "allowed" from robots.txt alone, or from a test run from your own PC under a fake bot name.
- Sources: https://developers.google.com/crawling/docs/crawlers-fetchers/overview-google-crawlers https://developers.google.com/search/blog/2026/11/crawling-cdn https://openai.com/searchbot.json

## A5. The Cloudflare settings are reviewed (if the site uses it)

Important · low effort · Needs account access · OFFICIAL

- How to check: Security > Settings > Bot traffic > AI bot rules. Also open the live robots.txt: Cloudflare can add lines to it.
- Good result: Search and agents set to "Allow". Training: according to the decision in check A7. "Allow" also keeps the Gemini app, but nothing proves that training improves rankings.
- Mistake to avoid: Setting training to "Block" or "Block on pages with ads": Googlebot, Bingbot and Applebot are cut off too (on pages with ads for the second option). "Disallow AI Training" also refuses Google-Extended; some users report PerplexityBot blocked (not confirmed by Cloudflare). Pay Per Crawl turned on: a bot that does not pay reads nothing. Bot Fight Mode ignores exceptions.
- Sources: https://blog.cloudflare.com/accountable-mixed-use-ai-crawlers https://community.cloudflare.com/t/official-perplexitybot-ips-receive-403-from-bot-preference-sync-training-rule/986566 https://developers.cloudflare.com/bots/additional-configurations/block-ai-bots/

## A6. The AI search bots are allowed

Blocking · low effort · Public · OFFICIAL

- How to check: In robots.txt, look for OAI-SearchBot, PerplexityBot, Claude-SearchBot, Claude-User, MistralAI-Index, meta-webindexer, Applebot, Amzn-SearchBot, DuckAssistBot, Qwantbot.
- Good result: None is blocked on public pages. Full table in robots-and-engines.md.
- Mistake to avoid: Blocking "all AI" in one go: you also disappear from their searches.
- Sources: https://developers.openai.com/api/docs/bots https://www.perplexity.ai/perplexitybot.json https://docs.perplexity.ai/docs/resources/perplexity-crawlers

## A7. The choice on AI training is deliberate

Important · low effort · Public · OFFICIAL

- How to check: Ask the owner, then read robots.txt: GPTBot, ClaudeBot, Google-Extended, CCBot, __usage_ai-training.
- Good result: A written decision. Small business that wants to be known: allow. Media or paid content: refusing is defensible. ChatGPT-User opens a page at a person's request, it is used for neither training nor search: blocking it is also a choice, to be noted here.
- Mistake to avoid: Refusing in the belief that it takes you out of AI Overviews (false), or allowing in the belief that it lifts rankings (nothing says so). Google-Extended also cuts off the sources of the Gemini app.
- Sources: https://developers.openai.com/api/docs/bots https://openai.com/index/helping-websites-express-ai-training-preferences/ https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler

## A8. The site is included in Google Search's AI

Important · low effort · Needs account access · OFFICIAL

- How to check: Search Console > Settings > Search generative AI. Also open each declared subdomain and folder.
- Good result: Setting on "included" (this is the default), everywhere.
- Mistake to avoid: Excluding the site "just to see": no more links or visits from AI Overviews and AI Mode.
- Sources: https://search.google.com/search-console/settings/search-gen-ai https://support.google.com/webmasters/answer/16908024 https://developers.google.com/search/docs/fundamentals/gen-ai-controls

## A9. No tag forbids snippets by mistake

Blocking · low effort · Public · OFFICIAL

- How to check: Look for nosnippet, max-snippet, data-nosnippet, noarchive, nocache in the code and in the headers.
- Good result: Absent, or max-snippet:-1. Passage to hide: data-nosnippet on that passage only.
- Mistake to avoid: nosnippet everywhere: the page can no longer be used by the AI of Google, Bing or Apple. Bing: noarchive and nocache will no longer block AI from 2027-03-01.
- Sources: https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag https://developers.google.com/search/docs/fundamentals/gen-ai-controls https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

## A10. The important text is in the initial code

Blocking · high effort · Public · OFFICIAL

- How to check: Ctrl+U (not "Inspect"), then Ctrl+F on a sentence and a price.
- Good result: The sentence, the price and the menu links are found.
- Mistake to avoid: Site built entirely in JavaScript: Google reads it with limits, most AI bots do not read it. Before saying "blocking" for Google, look at the page as Google sees it in URL Inspection: if the text is there, the problem mostly concerns the AI assistants.
- Sources: https://developers.google.com/search/docs/crawling-indexing/javascript/dynamic-rendering https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading

## A11. The important pages are in Bing

Important · low effort · Needs account access · OFFICIAL

- How to check: Bing Webmaster Tools > URL Inspection and Site Explorer.
- Good result: Indexed. Bing also feeds Copilot, DuckDuckGo and part of Yahoo, Qwant and Ecosia.
- Mistake to avoid: Inferring the state of Bing from Google: these are two different indexes.
- Sources: https://www.bing.com/webmasters/help/why-is-my-site-not-in-the-index-2141dfab https://www.bing.com/webmasters/help/site-explorer-c680da37 https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/

## A12. The important pages are in Brave

Important · low effort · Public · OFFICIAL (link with Claude); form: MEASURED, single study

- How to check: On search.brave.com: site:example.com, then the exact title in quotation marks. Page missing: submit it once through Brave's form.
- Good result: Home page, offers, pricing and best articles found. Claude relies on Brave; Mistral and Perplexity also use it in part.
- Mistake to avoid: Believing that Google is enough. Submitting the same page ten times instead of looking for the cause.
- Sources: https://search.brave.com/help/brave-search-crawler https://search.brave.com/help/operators https://search.brave.com/submit-url

## A13. No penalty and no security alert

Blocking · low effort · Needs account access · OFFICIAL

- How to check: Search Console > Security & Manual Actions: open both reports (Manual actions, Security issues). Complete with Google's "Safe Browsing" tool.
- Good result: Both are empty.
- Mistake to avoid: Talking about a "penalty" without a manual action. Believing that an empty report rules out an algorithmic drop. Requesting a review before fixing ALL the pages, or while leaving them blocked: nothing comes back, even in part.
- Sources: https://developers.google.com/search/docs/essentials/spam-policies https://developers.google.com/search/docs/appearance/structured-data/sd-policies https://support.google.com/webmasters/answer/9044175

## A14. The site has not been silently hacked

Blocking · low effort · Public · OFFICIAL

- How to check: Search for site:example.com casino, then viagra, then crypto (set aside genuine uses of the word, such as the French supermarket chain Casino). Open the site FROM a Google result, on a phone. Read the source code, without running the page: a deliberately obfuscated script (names in _0x…) or one that calls a blockchain (eth_call) is a strong sign. Read the list of users of the site and of Search Console.
- Good result: No unknown page, no strange redirect, no unknown account.
- Mistake to avoid: Testing only by typing the address: the hacker hides the redirect from the owner. Continuing the audit in a browser after a hacker's script has been seen.
- Sources: https://developers.google.com/search/docs/essentials/spam-policies https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site https://developers.google.com/search/docs/monitor-debug/security/prevent-malware

## A15. Nothing private is visible

Blocking · low effort · Public · OFFICIAL

- How to check: Search for site:example.com filetype:pdf, then xlsx, docx. Test the address of the staging site in a private window.
- Good result: Password on everything private; staging site closed.
- Mistake to avoid: Counting on robots.txt for protection: it is public and does not stop the URL from being shown.
- Sources: https://developers.google.com/search/docs/crawling-indexing/keep-redacted-information-out https://developers.google.com/crawling/docs/robots-txt/useful-robots-txt-rules https://developers.openai.com/api/docs/bots

## A16. Pages to be removed are removed the right way

Important · low effort · Public · OFFICIAL

- How to check: Check that the page to hide carries noindex AND stays readable by bots. Read the list in the Removals tool.
- Good result: noindex + page not blocked; or 404/410; or password.
- Mistake to avoid: noindex + robots.txt block: the instruction is never read. The Removals tool lasts only about 6 months and removes from all of Search.
- Sources: https://developers.google.com/crawling/docs/robots-txt/useful-robots-txt-rules https://developers.google.com/search/docs/monitor-debug/prevent-abuse https://support.google.com/webmasters/answer/9689846
