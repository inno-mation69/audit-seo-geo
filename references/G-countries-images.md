# Phase G. Other countries, other search engines, images and videos

Do this only if the site targets another country or another language, or lives off its images and videos.

## G1. A foreign version exists only if the business serves that country

Important · low effort · Ask the owner · EXPERT OPINION · only if: multilingual

- How to check: Look at actual sales by country and at who answers customers.
- Good result: Support, delivery and invoicing possible in the country.
- Mistake to avoid: Five languages "for the traffic".
- Sources: https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites https://gs.statcounter.com/search-engine-market-share/all/france

## G2. One URL per language, with no forced redirect

Important · medium effort · Public · OFFICIAL · only if: multilingual

- How to check: Switch language: does the URL change? curl -sI -H "Accept-Language: de" URL: 200 expected.
- Good result: One stable URL per version; a banner suggests, the visitor chooses; language selector made of real links.
- Mistake to avoid: Redirecting by country: Googlebot comes mostly from the United States. In the EU, a site that sells cannot redirect a customer because of their country or nationality without their explicit consent (ILLEGAL, except where the law requires it). Based on browser language alone: gray area.
- Sources: https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages http://publications.europa.eu/resource/celex/32018R0302

## G3. The hreflang tags point to each other

Important · medium effort · Public · OFFICIAL · only if: multilingual

- How to check: Open A and B, compare the list. Screaming Frog, Hreflang tab.
- Good result: Reciprocal links, including to the page itself, correct codes (fr-CH, en-GB), pages that return 200 and are canonical.
- Mistake to avoid: en-UK, ch alone, canonical from one language to another. Paying for hreflang on a single-language site.
- Sources: https://developers.google.com/search/docs/specialty/international/localized-versions https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls https://blogs.bing.com/webmaster/2025/12/Does-Duplicate-Content-Hurt-SEO-and-AI-Search-Visibility/

## G4. Translations are reviewed and adapted

Important · medium effort · Ask the owner · PROHIBITED (in bulk without value) · only if: multilingual

- How to check: Have a native speaker read 5 pages.
- Good result: Prices, units, laws and contact details of the country; menus and emails translated. Page not reviewed: noindex, and removed from the hreflang tags.
- Mistake to avoid: 5,000 pages translated in one go.
- Sources: https://developers.google.com/search/docs/specialty/international/localized-versions https://developers.google.com/search/docs/essentials/spam-policies https://developers.google.com/search/docs/crawling-indexing/canonicalization

## G5. Mandatory languages are respected

Important · medium effort · Public · ILLEGAL otherwise (France, Quebec) · only if: multilingual

- How to check: Place a complete order, emails included.
- Good result: Sales to consumers in France: everything the customer reads is in French (between businesses: to be verified). Quebec: equal French version.
- Mistake to avoid: Product page left in English.
- Sources: https://www.culture.gouv.fr/thematiques/langue-francaise-et-langues-de-france/agir-pour-les-langues/garantir-l-emploi-du-francais https://web.archive.org/web/20241214103854/https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000349929 https://www.victorisavocat.com/blog/langue-francaise-vendeur-etranger-site-cgv-etiquettes-notices

## G6. Small search engines do not need a separate budget

Useful · low effort · Public · OFFICIAL

- How to check: Check that Qwantbot, Qwantify, DuckDuckBot and MojeekBot get through.
- Good result: DuckDuckGo: mostly through Bing. Yahoo: at least in part. Qwant: its own index + Bing. Ecosia: mostly the European index in France.
- Mistake to avoid: Paying for "Qwant SEO".
- Sources: https://help.qwant.com/hc/fr-fr/articles/51727621886353 https://help.qwant.com/hc/en-us/articles/49027002807313 https://search.brave.com/help/independence

## G7. China, Russia, Korea, Czechia: only if targeted

Useful · high effort · Public · OFFICIAL · only if: distant-market

- How to check: Baidu, Yandex, Naver, Seznam: the country's webmaster tool.
- Good result: Hosting, language and rules of the country studied beforehand.
- Mistake to avoid: Believing that Google opens these markets.
- Sources: https://developers.cloudflare.com/china-network/concepts/icp/ https://yandex.com/support/webmaster/en/yandex-indexing/locale-pages https://www.alibabacloud.com/help/en/icp-filing/basic-icp-service/product-overview/icp-filing-requirements-for-a-regular-website

## G8. Results for a country are tested correctly

Useful · low effort · Rule for the auditor · OFFICIAL

- How to check: Google URL with gl (country) and hl (language), or VPN; note both.
- Good result: Country and language written next to each reading.
- Mistake to avoid: Opening google.be from Paris.
- Sources: https://www.google.com/search?q=mot&gl=ch&hl=fr https://blogs.bing.com/search/2026/11/your-choice-turn-ai-answers-on-or-off-in-bing/ https://blog.google/products-and-platforms/products/search/country-code-top-level-domains/

## G9. The video that matters has its own page

Important · medium effort · Needs account access · OFFICIAL

- How to check: Search Console > Video indexing.
- Good result: Player visible right away, stable thumbnail, VideoObject data, page that already ranks well.
- Mistake to avoid: Video in the middle of an article, or loaded on click: Google may not see it. YouTube or other player that sets trackers: the law comes first (France and EU), so thumbnail, then player after consent (I2). To have both: a player without trackers.
- Sources: https://developers.google.com/search/docs/appearance/video https://search.google.com/test/rich-results https://developers.google.com/search/case-studies/vidio-case-study

## G10. Photos can appear in Google Images and Lens

Useful · medium effort · Public · OFFICIAL

- How to check: Photograph 5 products with Google Lens.
- Good result: Sharp photos of your own, several angles, license stated if useful.
- Mistake to avoid: Only photo: the manufacturer's.
- Sources: https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata https://developers.google.com/search/docs/fundamentals/using-gen-ai-content

## G11. Discover and News are a bonus

Important · low effort · Public · OFFICIAL

- How to check: Search Console > Discover and Google News.
- Good result: Image of 1,200 px, 16:9, honest title. No sign-up needed.
- Mistake to avoid: Paying for a "Google News registration"; building the budget on it.
- Sources: https://developers.google.com/search/docs/appearance/google-discover https://developers.google.com/search/docs/appearance/structured-data/article https://support.google.com/webmasters/answer/9044175

## G12. Apps and marketplaces have their own rules

Useful · medium effort · Needs account access · OFFICIAL · only if: app-or-marketplace

- How to check: App Store Connect, Play Console, Seller Central.
- Good result: Fields filled in within the limits; Amazon: title of 75 characters at most, except books, music and video.
- Mistake to avoid: A competitor's name in the keywords; fake reviews.
- Sources: https://developer.apple.com/app-store/search/ https://support.google.com/googleplay/android-developer/answer/13393723 https://developers.google.com/search/docs/appearance/structured-data/speakable
