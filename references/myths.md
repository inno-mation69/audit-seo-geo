# Myths and advice that backfires

Reread this before delivering the report: no recommendation may fall into these lists.

## Myths to remove from any audit

| What people say | Reality |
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

## When good advice becomes a mistake

Each recommendation was compared with each mistake, in both directions. Here are all the friction points found, with the limit.

| Advice | Becomes a mistake when… | Limit to remember |
|---|---|---|
| Create one page per offer | you create one page per synonym or per question | New page only if the need AND the answer change |
| Make city pages | only the name changes | Customers, team, lead time or prices specific to the place, and a spot in the menu |
| Write with AI | nobody reviews and volume replaces value | A named reviewer, an original contribution |
| Update | you change only the date | Date changed after a real change |
| Redirect old pages | everything goes to the home page | Equivalent page, otherwise 404 |
| Delete weak pages | you cut in bulk after a drop | Improve, merge, then delete as a last resort, in small batches. Exception: entire sections made for search engines, to be removed as a block after checking visits, links and sales |
| Hide a page from Google | you set noindex AND a robots.txt block | noindex alone to remove; robots.txt alone to save crawl visits; password for a secret |
| Block a shop's filters | they are already in Google | noindex left readable, or 404. If blocked afterward, they can come back without text if links lead to them |
| Protect the site from robots | the firewall stops Google or AI assistants | Filter on the verified IP address, never on the name alone or by country |
| Refuse AI training | you cut off search along with it | Refuse GPTBot or ClaudeBot; keep OAI-SearchBot and Claude-SearchBot; never "Block" or "Block on pages with ads" in Cloudflare |
| Send ChatGPT a product feed | you wanted to refuse training | You cannot have both: the feed terms require you to accept OpenAI's robots. Claiming your profile, without a feed, requires nothing of the kind |
| Hide a passage (data-nosnippet) | you hide the whole page | The passage only |
| Put the site in maintenance mode (503) | it lasts, or robots.txt also returns 503 | 2 days at most; robots.txt stays at 200 |
| Add internal links | you put them everywhere, unrelated | The link helps the reader |
| Get links and mentions | you pay, give gifts or exchange in bulk | Paid = disclosed to the reader and "sponsored" |
| Register in directories | they are empty or submission is automated | Directories for the trade, with real visitors |
| Let a partner republish | the copy ranks ahead of the original | Copy set to noindex (Google rule). Bing also accepts a canonical to the original |
| Ask for reviews | you filter, reward or dictate | Same message to everyone, nothing offered. Read each site's rule: Yelp prohibits even asking |
| Reply to reviews | you reveal information about the customer | No personal data, ever |
| Compare yourself with competitors | you make things up or disparage | Verifiable, dated facts, conflict of interest disclosed |
| Show reviews on the site | you mark up your own star rating | Text and source, without rating markup for your own business |
| Publish the price | it is no longer up to date | Price really charged, with its conditions |
| Show an address | nobody receives customers there | Reception, signage and staff: address shown. Travel to customers from a real workplace: address hidden. Neither: no profile |
| Set longer opening hours on the profile | nobody answers | Real hours only |
| Help on forums | most of it is about you | Identity shown; rules of the place. Some communities limit self-promotion to 10% |
| Make videos | they are almost identical and automated | One real video per real question |
| Use collapsed menus | nobody can open the hidden text | Essentials visible, details collapsed |
| Mark up the page | the code says something different from the screen | Same information on both sides |
| Translate | you publish without review | Only what a native speaker has reviewed |
| Adapt to the country | you force a redirect | A banner that offers, a customer who chooses |
| Speed up the site | you remove content or sales tracking | Aim for "good", not "perfect" |
| Track your rankings | you query Google by robot | Search Console for yourself; paid tool for competitors, knowing the implications |
| Repeat the measurement in AI assistants | you scrape ChatGPT or Perplexity | By hand, official reports, or official API, disclosed as such and never mixed with on-screen readings |
| Record visits to improve the page | you do it before consent | After consent, fields masked |
| Close the test version (password; failing that, noindex) | you forget to reopen the real site | A named person checks it on launch day |
