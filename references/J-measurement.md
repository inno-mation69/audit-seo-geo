# Phase J. Measurement and tracking

Know what works, and why a curve moves.

## J1. Real leads and sales are counted

Blocking · medium effort · Needs account access · OFFICIAL

- How to check: With the owner's agreement, run a real test of every form, call and purchase; compare 30 days with the mailbox. Tag Manager can be read without access: its file is public. Look at what fires on every page opened.
- Good result: 2 to 5 key events, once each, sent only after success.
- Mistake to avoid: Counting a "page view" as a result. An ad conversion triggered by simply opening a page: bidding then adjusts to a false signal.
- Sources: https://support.google.com/analytics/answer/9267568 https://support.google.com/analytics/answer/9216061 https://support.google.com/analytics/answer/9164320

## J2. The analytics tool is installed correctly

Important · low effort · Needs account access · OFFICIAL

- How to check: Tag Assistant on 5 page templates; internal filters; data retention period.
- Good result: One tag, once only, on every page; internal traffic excluded.
- Mistake to avoid: A tag in the code AND in Tag Manager: visits counted twice.
- Sources: https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console https://support.google.com/analytics/answer/7667196 https://support.google.com/analytics/answer/13296761

## J3. Gaps between tools are explained

Important · low effort · Needs account access · OFFICIAL; rate: MEASURED, single study

- How to check: Overlay Google clicks and visits, same period, same country.
- Good result: Same curve shape, stable gap, cookie consent rate given as a figure.
- Mistake to avoid: "70% accept, so we see 70% of visits": across all visits, the consent rate measured in France is 34% on desktop and 46% on mobile.
- Sources: https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console https://www.cnil.fr/fr/evolution-des-pratiques-du-web-en-matiere-de-cookies-la-cnil-evalue-limpact-de-son-plan-daction https://developers.google.com/search/blog/2022/10/performance-data-deep-dive

## J4. The reference is Search Console, in clicks

Important · low effort · Needs account access · OFFICIAL

- How to check: 16 months, clicks first; brand and non-brand separated.
- Good result: A conclusion based on clicks, never on the curve of a paid tool.
- Mistake to avoid: Announcing a penalty based on Semrush or Ahrefs.
- Sources: https://developers.google.com/search/docs/fundamentals/third-party-seo https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops https://developers.google.com/search/docs/essentials/spam-policies

## J5. A drop is diagnosed in order

Important · medium effort · Needs account access · OFFICIAL · only if: drop

- How to check: 1) measurement failure; 2) outage or hack; 3) season (same month last year); 4) Google update; 5) AI answers; 6) competitor; 7) page.
- Good result: A dated cause that matches the curve. Compare one full week, at least 7 days after the end of an update.
- Mistake to avoid: Rewriting everything over two lost positions; drawing conclusions during an update.
- Sources: https://support.google.com/webmasters/answer/6211453 https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history

## J6. Expectations for recovery after a drop are realistic

Important · high effort · Needs account access · OFFICIAL · only if: drop

- How to check: Choose the likely causes, fix broadly, record the dates.
- Good result: A few days to several months; sometimes the next update. Spam: several months.
- Mistake to avoid: Promising a date; changing domains to escape.
- Sources: https://developers.google.com/search/docs/ranking/core-updates https://developers.google.com/search/docs/ranking/spam-updates https://developers.google.com/search/docs/ranking/submit-feedback

## J7. Visits from AI assistants are counted

Important · low effort · Needs account access · OFFICIAL

- How to check: Custom channel group (chatgpt, perplexity, claude, gemini, copilot) + the question "How did you hear about us?".
- Good result: A minimum, presented as such; sales rate given with the number of visits.
- Mistake to avoid: "AI traffic converts 23 times better"; looking for AI Overviews in this channel: they are in "Organic".
- Sources: https://community.openai.com/t/1422209 https://community.openai.com/t/1425958 https://developers.cloudflare.com/ai-crawl-control/reference/bots/

## J8. Every change is dated and tested

Important · medium effort · Ask the owner · EXPERT OPINION

- How to check: Log: date, page, change, reason. Two sets of similar pages, only one changed, 4 to 8 weeks.
- Good result: A result given as a range, or "no conclusion".
- Mistake to avoid: Three changes at once (except after a drop or a manual action: in that case, fix everything involved, record the dates, and do not claim to prove the effect of each change); copying a test that worked elsewhere.
- Sources: https://support.google.com/webmasters/answer/16530728 https://www.searchenginejournal.com/seo-split-testing-prove-change-worked/594529/ https://www.oncrawl.com/technical-seo/quality-causalimpact-predictions/

## J9. A one-page dashboard exists

Important · medium effort · Needs account access · EXPERT OPINION

- How to check: 8 figures at most: sales or leads, non-brand clicks, brand clicks, Google AI, AI visits, reviews, indexed pages, speed.
- Good result: Compared with last year, one sentence per figure (Google AI in France: nothing before 2026-07-22).
- Mistake to avoid: Putting average position or a score at the top.
- Sources: https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console https://developers.google.com/search/docs/monitor-debug/search-console-start https://www.searchenginejournal.com/google-warns-against-relying-on-seo-audit-tool-scores/560190/
