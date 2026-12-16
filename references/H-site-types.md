# Phase H. By type of site

Take only the lines for the type of site being audited.

## H1. Shop: feed and pages say the same thing

Important · medium effort · Needs account access · OFFICIAL · only if: shop

- How to check: Compare 10 products: page, code, Merchant Center feed (including 3 on sale, 2 out of stock).
- Good result: Zero difference in price, currency, stock. All required fields filled in, shipping costs included.
- Mistake to avoid: Price changed in JavaScript after loading; price date expired.
- Sources: https://developers.google.com/search/docs/specialty/ecommerce/share-your-product-data-with-google https://developers.google.com/search/docs/appearance/structured-data/merchant-listing https://support.google.com/merchants/answer/12159029?hl=en

## H2. Shop: photos, barcodes and variants are clean

Important · medium effort · Needs account access · OFFICIAL · only if: shop

- How to check: Merchant Center > Needs attention; feed export.
- Good result: Photos of at least 500 × 500 px before 2027-01-31 (1,500 recommended); real GTIN and brand; variants linked together, one URL each.
- Mistake to avoid: Enlarging a small image; inventing a barcode.
- Sources: https://support.google.com/merchants/answer/7052112?hl=en https://support.google.com/merchants/answer/16989427?hl=en https://developers.google.com/search/docs/appearance/structured-data/product-variants

## H3. Shop: out-of-stock and discontinued products are handled well

Important · low effort · Public · OFFICIAL · only if: shop

- How to check: Open 3 out-of-stock products and 5 old URLs.
- Good result: Out of stock: page kept at 200, stock status stated. Discontinued: 404/410, or 301 to the true replacement.
- Mistake to avoid: Deleting at every stockout; sending everything to the home page.
- Sources: https://support.google.com/merchants/answer/7052112?hl=en https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites https://developers.google.com/search/docs/specialty/ecommerce/how-to-launch-an-ecommerce-website

## H4. Shop: the product page really helps people choose

Important · high effort · Public · OFFICIAL · only if: shop

- How to check: Copy a sentence from the product page into Google, in quotation marks.
- Good result: Measurements, in-house photos, use, limits, customer questions. Start with the products that sell.
- Mistake to avoid: Supplier's text, or text reworded in bulk by an AI.
- Sources: https://developers.google.com/search/docs/essentials/spam-policies https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews https://www.perplexity.ai/help-center/en/articles/10352906-what-is-instant-buy

## H5. Shop: no reason for suspension

Blocking · medium effort · Public · PROHIBITED · only if: shop

- How to check: Read as a customer: company, address, contact, fees, returns, final price.
- Good result: Everything is stated before payment.
- Mistake to avoid: Fake French address; fees discovered at the end.
- Sources: https://support.google.com/merchants/answer/6150127?hl=en https://support.google.com/merchants/answer/4752265?hl=en

## H6. Shop: reviews and stars come from real buyers

Important · low effort · Public · OFFICIAL · only if: shop

- How to check: Compare the rating in the code with the one on screen; trace 10 orders.
- Good result: Identical, specific to the site. Shopping: at least 50 reviews.
- Mistake to avoid: Copying Amazon, Google or Trustpilot into your own markup.
- Sources: https://developers.google.com/search/docs/appearance/structured-data/review-snippet https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/avis-en-ligne-attention-aux-faux-commentaires https://support.google.com/merchants/answer/14620732?hl=en

## H7. Shop: what really exists in France is known

Useful · medium effort · Public · OFFICIAL · only if: shop

- How to check: Read the country list of each program: the BUYER's country is the one that counts.
- Good result: France: free listings (down sharply since September 2026), Google checkout link. ChatGPT product feed: submission possible, display in France not confirmed by OpenAI; take care of the Google Shopping feed first.
- Mistake to avoid: Paying for built-in checkout in ChatGPT, Copilot or Google for French customers. Sending a feed to ChatGPT without knowing that you then accept all its bots, training included.
- Sources: https://support.google.com/merchants/answer/16837055?hl=en https://chatgpt.com/merchants https://help.openai.com/en/articles/11128490-shopping-with-chatgpt-search

## H8. Media: who writes, who pays, what date

Important · medium effort · Public · OFFICIAL · only if: media

- How to check: Open 5 recent articles and 2 old ones, in different sections.
- Good result: Author, publisher, true dates, advertising disclosed, paid content marked up. AI choice written down. News sitemap, if there is one: articles from the last two days only, 1,000 at most (optional). Donation or subscription banner: it lets people read, and its space is reserved in advance (B9, B11).
- Mistake to avoid: "The editorial team" everywhere; disguised advertising; same modification date on dozens of articles.
- Sources: https://support.google.com/news/publisher-center/answer/6204050 https://developers.google.com/search/docs/appearance/structured-data/article https://developers.google.com/search/docs/fundamentals/creating-helpful-content

## H9. Online software: open pricing and documentation

Important · medium effort · Public · EXPERT OPINION · only if: software

- How to check: Read /pricing without JavaScript; also open the documentation, even on another domain; site:app.example.com; follow Contact and Trial without an account.
- Good result: Prices as text, documentation indexed, customer area closed.
- Mistake to avoid: 200 identical "integration with X" pages; Contact that leads to a login page.
- Sources: https://developers.google.com/search/docs/appearance/structured-data/software-app https://vercel.com/blog/the-rise-of-the-ai-crawler https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

## H10. Directory or comparison site: data that others do not have

Important · high effort · Public · PROHIBITED (empty pages); ILLEGAL in France and the EU (large-scale scraping, hidden paid placement) · only if: directory

- How to check: Compare 5 listings with the Google Business Profile.
- Good result: Comparable criteria, date of verification, published method, ranking and paid links disclosed (in France, article L111-7 of the Consumer Code).
- Mistake to avoid: Scraping other sites; selling the ranking without saying so; manufactured titles that mean nothing ("The 10 best in Family in …").
- Sources: https://developers.google.com/search/docs/essentials/spam-policies https://developers.google.com/search/docs/appearance/aggregator-feature https://developers.google.com/search/docs/appearance/overview-regional-differences

## H11. Regulated trades: their own rules are applied

Important · medium effort · Public · OFFICIAL; health and hotels: LAW (France) · only if: regulated-trade

- How to check: Jobs, training, events, furnished rentals, hotels, restaurants, recipes, real estate, health: open 3 pages.
- Good result: Filled job offer removed; training: one page each; restaurant: menu as text and dated (the PDF too), public holiday hours, groups, booking or waiting, wheelchair access; furnished-rental registration number shown where required. Hotel in France: final price known throughout the online booking. Doctor or dentist in France: fees and payment methods stated; no patient testimonials and no comparison with fellow practitioners.
- Mistake to avoid: Marking up a webinar as an event; waiting for the Events block in France; keeping old offers. Dentist in France: recommending paid ads or a technique for getting ahead of fellow dentists in a search engine is prohibited by their professional code. For the other health professions in France, read their own code before recommending reviews or advertising.
- Sources: https://www.conseil-national.medecin.fr/code-deontologie/devoirs-generaux-medecins-art-2-31/article-19-1-communication-professionnelle https://www.information-dentaire.fr/wp-content/uploads/2021/05/publicite-recommandations-ordinales-06052021.pdf https://questions.assemblee-nationale.fr/dyn/15/questions/QANR5L15QE6197.pdf

## H12. The site's tool (CMS) is set up properly

Important · low effort · Public · OFFICIAL

- How to check: WordPress: a single SEO plugin, "Discourage search engines from indexing this site" box unchecked. WooCommerce: "Live". Shopify: "Public". Wix, Squarespace: indexing allowed. Webflow: duplicate on webflow.io closed.
- Good result: Settings checked in a private window.
- Mistake to avoid: Pasting a robots.txt found on a forum; changing the URL format of an online shop.
- Sources: https://wordpress.org/documentation/article/settings-reading-screen/ https://make.wordpress.org/core/2019/09/02/changes-to-prevent-search-engines-indexing-sites/ https://help.shopify.com/en/manual/promoting-marketing/seo/editing-robots-txt

## H13. Next.js or React site: correct rendering, codes and titles

Important · medium effort · Public · OFFICIAL

- How to check: curl -I on a missing page; curl -s on a page (initial code, without JavaScript): are text, title and canonical present in the head?
- Good result: Real 404, text rendered by the server, canonical specific to each page, 301 or 308.
- Mistake to avoid: Fixed "/" canonical in the root layout.
- Sources: https://nextjs.org/docs/app/api-reference/file-conventions/loading https://nextjs.org/docs/app/api-reference/file-conventions/not-found https://nextjs.org/docs/app/api-reference/functions/generate-metadata

## H14. Migration: prepared line by line

Blocking · high effort · Ask the owner · OFFICIAL · only if: migration

- How to check: Table of old URL → new URL; full snapshot of the old site less than 2 weeks old.
- Good result: 100% of pages with clicks or links have an equivalent page. Only one big thing at a time.
- Mistake to avoid: Domain + design + texts on the same evening. Sending everything to the home page.
- Sources: https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes https://support.google.com/webmasters/answer/9370220?hl=en https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history

## H15. Migration: clean launch day

Blocking · low effort · Ask the owner · OFFICIAL · only if: migration

- How to check: 10 typical pages: noindex, robots.txt, 200 code, canonical, redirects, form.
- Good result: 10 out of 10. Change of address declared in Search Console only for a new domain.
- Mistake to avoid: noindex from the test site left online; new firewall that blocks Google.
- Sources: https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes https://support.google.com/webmasters/answer/9370220?hl=en https://support.google.com/webmasters/answer/9370220

## H16. Migration: monitored for a long time, with the risk announced

Important · medium effort · Ask the owner · OFFICIAL; time frames: EXPERT OPINION · only if: migration

- How to check: Every day in the 1st week, then every week for 12 weeks.
- Good result: Redirects kept for at least 1 year, old domain still paid for. Possible drop written in the quote.
- Mistake to avoid: "Zero loss guaranteed"; removing the redirects after 3 months; second redesign out of panic.
- Sources: https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes https://sitebulb.com/resources/guides/when-website-migrations-go-wrong-a-practical-guide-to-disaster-recovery/ https://www.searchenginejournal.com/how-long-should-an-seo-migration-take/531219/
