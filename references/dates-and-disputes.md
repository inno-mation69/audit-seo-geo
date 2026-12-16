# Dates that distort the reading, sources that contradict each other

Read this before explaining a curve or quoting a figure.

## Dates that distort the reading

### Google updates in 2026

| Update | Start | End |
|---|---|---|
| Discover (English, United States) | 2026-02-05 | 2026-02-27 |
| Spam | 2026-03-24 | 2026-03-25 |
| Core | 2026-03-27 | 2026-04-08 |
| Core | 2026-05-21 | 2026-06-02 |
| Spam | 2026-06-24 | 2026-06-26 |
| Spam | 2026-08-18 | 2026-08-21 |
| Spam | 2026-09-24 | 2026-10-08 |
| Core | 2026-11-10 | 2026-11-24 |
| Spam | 2026-12-08 | 2026-12-09 |
| Core | announced on 2026-11-24, not started as of 2026-12-15 | |

Source to reread before any diagnosis: [Google's official dashboard](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history). Wait one full week after the end. For November 2026: compare December 1 to 7 with November 3 to 9.

### Measurement failures and display changes

| Date | What happened | Consequence |
|---|---|---|
| 2025-05-13 to 2026-04-27 | Google miscounts impressions. Past data not corrected | Impressions, click-through rate and position cannot be compared. Compare clicks. Clean year-over-year data from 2027-04-28 |
| Around 2025-09-10 to 2025-09-15 | End of the display of 100 results per page | Drop in impressions and keywords in the tools |
| 2026-05-07 | End of the FAQ display in Google | Fewer impressions, through no fault of the site |
| 2026-05-13 | "AI Assistant" channel in GA4 | Before that, these visits were elsewhere |
| 2026-07-22 | Google's AI answers in France | Fewer clicks at the same position |
| 2026-08-13 | Data dip in Discover | Ignore |
| Mid-August 2026 | Reddit drops in ChatGPT | Older studies out of date |
| Since September 2026 | False results served to some rank tracking tools (1.5 to 27.6% of readings depending on the tool, different calculation methods) | Drop seen in a single tool: verify in Search Console |
| Mid-September 2026 | Free product listings almost gone from Google results in Europe | Not a penalty |
| 2026-09-22 | Business Profile views in Google Search down 70 to 80% in the European Economic Area; little change on Maps. Cause not confirmed by Google | Track calls, clicks and directions |
| 2026-10-08 to 2026-10-15 | Failure in the tagging of visits from ChatGPT | Dip to ignore |
| 2026-11-09 to 2026-11-11 | Search Console AI report undercounted | Ignore |
| 2026-12-01 | AI clicks in Search Console, then in GA4 on 2026-12-10 | Data goes back to 2026-05-18. Nothing before that date |
| Day the cookie banner is installed | The statistics drop, the visits do not | Compare with Search Console clicks |

### Upcoming deadlines

| Date | Deadline |
|---|---|
| 2027-01-01 | Google Custom Search API shut down: check the tools that depend on it |
| 2027-01-31 | Product photos of at least 500 × 500 px in Merchant Center |
| 2027-02-01 | Microsoft starts reading the shared "no training" signal |
| Early 2027 | Google plans to read it too, as a refusal of Google-Extended |
| 2027-03-01 | Bing: noarchive and nocache no longer block AI |
| First quarter of 2027 | France: national registration service for furnished tourist rentals, according to the DGE (French government business directorate) |
| May 2027 (planned) | Internal navigation in web apps counts in Core Web Vitals |

## Sources that contradict each other, and which to believe

| Topic | Version A | Version B | What to remember |
|---|---|---|---|
| File size read by Google | 15 MB (general page) | 2 MB for HTML, 64 MB for PDF (Googlebot page) | 2 MB. The 15 MB figure applies to Google's other robots |
| How long to keep redirects | 180 days (Change of Address tool) | At least 1 year (Google guide) | 1 year, and longer if possible |
| Recovery after a domain change | A few weeks (Google) | 304 days, median (one study) | Google is talking about the replacement of addresses, the study about traffic. Give both |
| Pages cited by AI Overviews | 37.9% in the top 10 (worldwide) | 60 to 62% (France) | Use the France figure for a French site |
| Clicks lost to AI in France | −24.4% click-through rate (Ahrefs) | −11.2% on average across 50 sites (agency) | Look at your own figures first |
| Bing and ChatGPT | Microsoft: our service powers ChatGPT | Measurements: OpenAI's own index, or Google depending on the account | Bing helps but is not enough. No fixed percentage |
| FAQ and AI | Twice as many citations when comparing different sites | Nothing proven within a single site | Keep it for the reader |
| Speed and AI | Fast sites cited more | Nothing proven within a single site | Fix a slow site; do not sell speed as an AI lever |
| LinkedIn in AI answers | 11% | 0.3% | Test your own questions |
| Trustpilot in AI answers | Cited very often | Almost absent from ChatGPT | Choose according to the trade |
| YouTube and ChatGPT | 0.02% of citations in France | Being named on YouTube is the signal most closely linked to visibility | The video is not cited, the brand awareness counts. Correlation only |
| Cookie consent | 65 to 71% (among those who respond) | 34% on desktop, 46% on mobile (all visits) | Use the second to estimate what analytics misses |
| Buying links and Bing | Old page, tolerant | Current rules: prohibited | The current rules |
| Copy on a partner's site | Google: noindex, canonical not recommended | Bing: canonical advised | noindex |
| Penalty for fake reviews in France | 2 years, €300,000 | 5 years, €750,000 | Both are true: the second applies when it is online |
| Reviews in exchange for a reward | The law (France and EU) requires disclosing what was given in return | Google, Trustpilot and Tripadvisor prohibit them | No reward at all |
| Rented section in Europe | Manual action without effect since 2026-08-30 | The rule still exists | Do not do it: the section may be ranked separately, and the manual action applies outside Europe |
| Bing Places in France | Unavailable (Microsoft moderator) | Verified French listings exist | Try it, it is free. No guarantee |
| December 2026 core update | Line visible on the dashboard | Text of the line: "announced" | Not started at the time of this reading |
