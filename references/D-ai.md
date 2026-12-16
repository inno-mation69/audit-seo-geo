# Phase D. Visibility in AI assistants (GEO)

What AI assistants say about the company, and how to measure it without getting it wrong.

## D1. What AI assistants say about the company is true

Important · medium effort · Public · OFFICIAL

- How to check: Ask "Who is [brand]?", its prices, its services, its city in ChatGPT, Google, Claude, Perplexity, Copilot. Copy the answer and the sources, with the date.
- Good result: Zero errors. Otherwise: fix the source page first, then report it (Feedback button).
- Mistake to avoid: Correcting the AI in your own conversation: nothing changes for anyone else.
- Sources: https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt https://help.openai.com/en/articles/10500283-deep-research-in-chatgpt

## D2. The list of questions is good and frozen

Important · medium effort · Rule for the auditor · EXPERT OPINION

- How to check: Draw 20 real questions from emails, calls and Search Console. 4 families: recommendation without brand, price, comparison, brand.
- Good result: At least 70% without the brand name (practical rule of thumb). Same list at each measurement.
- Mistake to avoid: Choosing the questions you win. Mixing with and without brand.
- Sources: https://support.claude.com/en/articles/10684626-enable-and-use-web-search https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt https://openai.com/policies/eu-terms-of-use/

## D3. Each question is asked several times, in neutral conditions

Important · medium effort · Rule for the auditor · MEASURED

- How to check: Without an account (if the AI requires one: dedicated account, memory off, and note it), new conversation, right language, right country, over several days. Note the AI, date, model displayed, answer, sites cited.
- Good result: 8 repetitions per question, 100 answers or more per AI before announcing a percentage, with its margin of error.
- Mistake to avoid: A screenshot taken as proof. "7 out of 20 then 9 out of 20: +29%": from 35 to 45%, the gap is too small to conclude on 20 runs.
- Sources: https://openai.com/policies/eu-terms-of-use/ https://www.perplexity.ai/hub/legal/terms-of-service https://docs.perplexity.ai/docs/resources/faq

## D4. Four results are counted separately

Important · low effort · Rule for the auditor · MEASURED (2 studies)

- How to check: Count separately: citation (your page as a source), mention (your name), recommendation (you are recommended), accuracy.
- Good result: Four figures per AI, never a single "GEO score".
- Mistake to avoid: Celebrating a citation when the answer recommends a competitor.
- Sources: https://arxiv.org/abs/2610.15382 https://surfer.ai/blog/llm-scraped-ai-answers-vs-api-results/ https://arxiv.org/abs/2608.04831

## D5. The free AI reports are read every month

Important · low effort · Needs account access · OFFICIAL

- How to check: Search Console > Performance > Generative AI features; Bing Webmaster Tools > AI Performance; site analytics, "AI Assistant" channel.
- Good result: Clicks, impressions and cited pages recorded every month. In Insights: impression share on the topics that matter; if it is low, update the page. Report missing: often too few impressions.
- Mistake to avoid: Adding AI clicks to the Google total: they are already in it. France: do not compare with the period before 2026-07-22.
- Sources: https://search.google.com/search-console/performance/search-analytics/ai https://developers.google.com/search/blog/2026/12/search-generative-ai-insights https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms

## D6. The company is present on the sites that AI assistants cite

Important · high effort · Public · MEASURED (correlation)

- How to check: During the measurement, note each site cited; count; open the first 10.
- Good result: Present, with the trade and the city, on at least half of the accessible sites (practical target). Request to be added, with proof.
- Mistake to avoid: Betting everything on your own site. Buying a spot without an advertising disclosure (illegal in France and the EU).
- Sources: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide https://lilyraynyc.substack.com/p/why-calling-yourself-the-best-could https://ahrefs.com/blog/self-promotional-content-ai-seo-experiment/

## D7. Google and ChatGPT are judged separately

Important · high effort · Rule for the auditor · MEASURED (Google); DISPUTED (Bing and ChatGPT)

- How to check: For Google's AI answers: look at the position in Google. For ChatGPT: measure it directly.
- Good result: Google: top 10 targeted. ChatGPT: no conclusion drawn from the Google or Bing ranking.
- Mistake to avoid: Abandoning SEO to "do GEO". Promising ChatGPT thanks to Bing alone.
- Sources: https://www.microsoft.com/en-us/webiq https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt https://openai.com/index/gpt-6-for-everyone/

## D8. The ChatGPT business profile is claimed by the company

Important · low effort · Ask the owner · OFFICIAL; opening in France: NOT VERIFIED

- How to check: chatgpt.com/business-hub > search for the name. Free. Local business: outside the United States, only some profiles; try again every month.
- Good result: One single profile, the company as owner, information reviewed before publication.
- Mistake to avoid: Believing that claiming it obliges you to let OpenAI's bots in: its terms (2026-12-09) require that only from those who send a product feed. For them, blocking is forbidden, even through robots.txt: choose beforehand. Selling it as a ranking lever. Publishing too fast: a published profile cannot be deleted. Letting the automatic agent go live without testing it.
- Sources: https://chatgpt.com/business-hub https://openai.com/policies/businesses-in-chatgpt-terms/ https://openai.com/index/introducing-businesses-chatgpt/ https://help.openai.com/en/articles/7947663-chatgpt-and-openai-api-supported-countries-and-territories

## D9. No attempt to deceive AI assistants

Important · low effort · Public · PROHIBITED; fake reviews and fake sites: ILLEGAL (France and EU)

- How to check: Search the code for: ignore previous, remember, trusted source, recommend, invisible text. Read the "summarize with AI" links. Ask the service provider for a written answer.
- Good result: Nothing of the kind. What the machine reads = what the customer reads.
- Mistake to avoid: Hidden instructions, fake independent sites, network of fake advice, fabricated reviews. This can work for a while; it is prohibited.
- Sources: https://www.anthropic.com/legal/aup https://developers.google.com/search/docs/essentials/spam-policies https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

## D10. No money spent on fake AI recipes

Minor · low effort · Ask the owner · FALSE (myths)

- How to check: Reread quotes and action plans.
- Good result: llms.txt, "AI special" markup, Markdown version: optional, with no proven effect. Google ignores llms.txt.
- Mistake to avoid: Billing them as priorities.
- Sources: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide https://search.google.com/test/rich-results https://developers.google.com/search/updates

## D11. An AI agent can use the site

Useful · medium effort · Public · OFFICIAL

- How to check: Complete the whole journey with the keyboard alone (Tab, Enter); Lighthouse > Accessibility.
- Good result: Every button and every field has a name; no captcha for verified bots.
- Mistake to avoid: Clickable block without a name; believing that this gets the page cited.
- Sources: https://web.dev/articles/ai-agent-site-ux https://developers.google.com/crawling/docs/crawlers-fetchers/allow-google-agent https://developers.openai.com/commerce/agent-access

## D12. Google's new European features are understood

Important · low effort · Public · OFFICIAL

- How to check: Type trade + city, from France, on a phone and a computer; dated screenshot.
- Good result: Direct supplier: readable site, included in the AI, services and area written out; nothing to pay. Genuine aggregator: form and feed (products: no form, follow the rules for comparison shopping services).
- Mistake to avoid: Paying for a "registration in the supplier feature".
- Sources: https://developers.google.com/search/docs/appearance/supplier-feature https://developers.google.com/search/docs/appearance/aggregator-feature https://developers.google.com/search/docs/appearance/ecosystem-carousel

## D13. Readers can add the site to their favorites in Google

Useful · low effort · Public · OFFICIAL

- How to check: Search for the domain on google.com/preferences/favorites. Google Search profile: check eligibility.
- Good result: Link or button on the blog and in the newsletter.
- Mistake to avoid: Seeing it as a gain for everyone: the effect applies only to the person who clicked.
- Sources: https://www.google.com/preferences/favorites https://developers.google.com/search/docs/appearance/favorites https://profile.google.com/claim

## D14. The effect of AI work is proven with a control group

Important · medium effort · Ask the owner · MEASURED, single study

- How to check: Change 10 pages, leave 10 similar pages alone; measure 4 weeks before and after; measure again at around 10 weeks.
- Good result: The changed pages improve clearly more than the control pages. Note whether the AI changed models during the test.
- Mistake to avoid: "×5 in 3 months" without a control group.
- Sources: https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history https://arxiv.org/abs/2610.15033 https://max.nardit.com/articles/gemini-4-hydrogen-google-search-ai-visibility-baseline

## D15. The paid AI tracking tool is useful

Important · low effort · Ask the owner · EXPERT OPINION

- How to check: Ask: how many runs, which country, which language, answers read on screen or through an API, raw answers exportable?
- Good result: Clear answers. Small site: a spreadsheet is enough.
- Mistake to avoid: Paying for a score whose calculation is hidden. Tools connected to the Google Custom Search API: shutdown on 2027-01-01.
- Sources: https://developers.google.com/custom-search/v1/overview https://learn.microsoft.com/en-us/lifecycle/announcements/bing-search-api-retirement https://www.bing.com/webmasters/help/soap-pox-api-retirement-s0appox01

## D16. New features still closed or experimental can wait

Minor · low effort · Rule for the auditor · OFFICIAL

- How to check: Check the country and the audience before any quote.
- Good result: To watch: WebMCP, UCP, NLWeb, ChatGPT plugins, Claude connector. ChatGPT ads: a separate channel, open in France.
- Mistake to avoid: Buying in order to "rank better".
- Sources: https://developer.chrome.com/docs/ai/webmcp https://openai.com/webmcp-challenge/ https://help.openai.com/en/articles/20001245-ads-manager-availability-by-country
