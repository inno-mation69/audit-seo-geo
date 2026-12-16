# Keywords and competitors

Read this in `public` or `full` scope, after the crawl, to judge C1, C2, C12, C19, F1 and F6. The goal fits in one sentence: **one page for each need that brings sales, better than the pages that already rank.**

Neither this file nor any free tool gives an exact number of searches or a "difficulty": never write one from memory.

## 1. Find the needs

Read the home page first: the trade, the cities served, what is sold. A company name can look like the name of a town.

Fill in `topics.txt`: one need per line, its other wordings after "|". Fifteen to forty lines are enough. Take them in this order:

1. **What is sold**: each offer, with the city or the area if the customer travels.
2. **The customers' words**: emails, calls, reviews, questions asked in the store. Ask the owner for the last ten requests.
3. **Search Console**, if you have access: `access.py` lists the searches in positions 4 to 20 and those that two pages share. These are real searches, they go ahead of everything else.
4. **Google suggestions**, typed by hand, one letter after the offer. They come from real searches, but also from phrases found on the web, and change with the location: an idea, not a measurement.
5. **The questions Google shows** ("People also ask"), and those the AI assistants ask in `ai.md`.

| Free tool | What it tells you | Its trap |
|---|---|---|
| Keyword Planner (Google Ads account, billing to set up) | monthly average over 12 months | **rounded** figure, close variants grouped; "competition" there means **number of advertisers**, not SEO difficulty |
| Bing Webmaster Tools > Keyword Research | searches seen by Bing | a small share of searches in most countries |
| Google Trends | which of two words is rising, and when | index from 0 to 100, not a number of searches |

Do not run a robot on Google to collect rankings or suggestions: its rules forbid it without permission. `rankings.py` prepares the links, a person opens them.

**Several cities**: cross the two or three offers that earn the most with each city served, one line per pair ("plumber Raleigh"). Leave the other offers without a city.

## 2. Group: one page or two?

Two different wordings often hide the same need. The search engine shows it: if it displays almost the same pages, one page is enough. `rankings.md` counts the shared results. A rule of thumb from the trade, not a Google rule: 4 out of 10 or more, one page; 3, look at them; fewer, two pages.

Also look at **the kind of the first five results**: offer page, guide, comparison, directory, map. An article has little chance where the engine shows only offer pages (C1).

## 3. Choose the real competitors

They are not always the ones the owner names. Take three to five sites that sell the same thing, to the same customers, in the same area:

- those that come back most often in `rankings.md`;
- those the AI assistants recommend instead of this site in `ai.md`;
- one or two named by the owner.

Leave out directories, marketplaces and media: you can be listed there (F6), you do not imitate them. A national giant teaches a local tradesperson nothing.

## 4. Compare

```
python scripts/competitors.py https://example.com --competitors https://a.com https://b.com https://c.com --topics audit-example/topics.txt --out audit-example
```

`competitors.md` tells who has a page for each need, what each page shows (prices, lead time, reviews, area, guarantee), and the topics that two competitors cover and this site does not. Then, for the three needs that earn the most, open the page of the site and the page of the best-ranked one. The text of the pages read is in `competitors-text/`. In the table, "related" means that the page is about another job, for instance maintenance only: it does not answer the need. Note by hand:

| Question | Example of a useful finding |
|---|---|
| Is the answer in the first screen? | "Their price is at the top; yours comes after four screens." |
| What do they prove that we do not prove? | "Twelve jobs photographed, with the name of the town." |
| What do we know that they do not say? | "You install within 48 hours; it is written nowhere." |
| Can the customer act right away? | "Their phone number follows the screen; yours is in the footer." |

**The third question is worth more than the others**: copying a competitor gives you, at best, the same page as theirs.

**Links.** For each competitor, the free preview from Ahrefs or Moz shows part of their links; Bing Webmaster Tools compares them with your own site. Look for the sites that mention at least two of them, and not us: trade association, supplier, local press, school. Drop bought links, mass exchanges and directories without visitors (F2). DR and DA scores are for comparing, Google does not use them.

## 5. Decide what to do

Sort each need. One decision per line, never "to be seen".

Without Search Console or a completed `rankings.md`, neither the positions nor the shared results are known. Then decide only what the sites themselves show (missing page, page that answers badly, missing evidence), and write in the report that the choice between one page and two waits for these checks.

| What you find | Decision |
|---|---|
| No page, and the need brings sales | **create** an offer page (C2) |
| A page exists, positions 4 to 20 | **improve** that one, do not create another (C19) |
| Two pages for the same need | **keep the better one** and redirect the other, if the same results come up for both (C12). Ask first whether an ad leads to one of them: a page made for Google Ads is kept, in `noindex` |
| The engine expects another kind of page | **change the kind of page**, or leave this need |
| Directories fill the whole page | **be present on them** (F6) |
| Many searches, but from people who will not buy | **leave** |
| The site has nothing true to say about it | **leave**, or have it written by someone who knows |

Working order: first what earns money, then what is almost won already, then the rest. Three to five pages in a 90-day plan, not fifty.

In the report, a short table: need · current page · best page seen elsewhere · what is missing · decision. The first five needs, the rest in the appendix.

## What not to do

- Copy a text, an outline or photos. Using them to spot a gap is allowed, reusing them is not (C22, I13).
- Write a competitor's name in your own titles without a real comparison (I12).
- Promise a position, a number of visits or a time frame (L4).
- Aim for a number of words because the first result has 2,000: Google prefers none.
- Write one page per word variant or per neighboring town (C11).
- Say "they have no page" from the tool alone: open their site.

## Sources

Read on 2026-12-16.

- Rounded volumes, grouped variants, meaning of "competition": https://support.google.com/google-ads/answer/3022575
- Searches seen by Bing: https://www.bing.com/webmasters/help/keyword-research-628070b6
- Suggestions: https://support.google.com/websearch/answer/7368877
- Rankings collected by robot: https://developers.google.com/search/docs/essentials/spam-policies
- No preferred word count, write for people: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
