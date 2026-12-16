# Phase K. Usability, conversion, security

A visitor won and then lost on the page is worth nothing. Neither is a hacked site.

## K1. The offer is clear within 5 seconds

Important · low effort · Public · EXPERT OPINION

- How to check: Show the page for 5 seconds to 5 people from outside the company.
- Good result: 4 out of 5 answer correctly: what, for whom, what to do next. A button visible without scrolling.
- Mistake to avoid: Vague slogan; fake countdown; fake stock level.
- Sources: https://developers.google.com/search/docs/appearance/page-experience

## K2. Form and payment are simple

Important · low effort · Public · EXPERT OPINION

- How to check: Count the fields and read the steps on a phone, without sending anything. The owner runs a complete test personally: does the message really arrive? Tap the phone number and the email address: they must open.
- Good result: Contact: 3 to 5 fields, errors explained, "sent" message only if it is true. Shop: total including shipping before payment, purchase without an account.
- Mistake to avoid: Asking for budget and address "just in case".
- Sources: https://baymard.com/research-articles/checkout-flow-average-form-fields https://www.nngroup.com/articles/web-form-design/ https://baymard.com/blog/cart-abandonment-rate

## K3. Everyone can read and click

Important · medium effort · Public · OFFICIAL (standard)

- How to check: WAVE or Lighthouse on each template; Tab key from top to bottom.
- Good result: Contrast 4.5 to 1; buttons at least 24 × 24 px; fields and images named.
- Mistake to avoid: Installing an accessibility widget and believing the problem is solved; promising traffic from accessibility.
- Sources: https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html https://github.com/w3c/wcag

## K4. The site is up to date and all access is known

Important · low effort · Needs account access · OFFICIAL

- How to check: List of plugins with their dates; list of accounts for the site, the host and the domain.
- Good result: Automatic security updates, two-factor authentication, no unknown account.
- Mistake to avoid: An abandoned plugin "deactivated but still there"; a pirated copy.
- Sources: https://developers.google.com/search/docs/monitor-debug/security/prevent-malware https://web.dev/articles/fixing-the-japanese-keyword-hack https://sucuri.net/reports/2023-hacked-website-report/

## K5. A backup has already been restored

Important · low effort · Needs account access · OFFICIAL

- How to check: Restore to a closed test address, twice a year.
- Good result: Automatic copy, at least one stored off the server, restore dated.
- Mistake to avoid: Backups on the same server.
- Sources: https://www.cybermalveillance.gouv.fr/tous-nos-contenus/bonnes-pratiques/sauvegardes

## K6. Subdomains, headers and emergency plan

Important · low effort · Public · OFFICIAL

- How to check: List of DNS records, including SPF, DKIM and DMARC; Mozilla Observatory; emergency sheet.
- Good result: Every subdomain has a known use; basic headers; authenticated emails (otherwise quotes and orders can end up in spam); emergency contacts written down.
- Mistake to avoid: Closing a service before removing its DNS record; selling headers as a ranking gain.
- Sources: https://www.cybermalveillance.gouv.fr/tous-nos-contenus/fiches-reflexes/attaque-en-deni-de-service-ddos https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Subdomain_takeover https://www.searchenginejournal.com/google-says-x-frame-options-matters-for-seo/580126/

## K7. Stolen content or false complaint: response ready

Important · medium effort · Public · OFFICIAL

- How to check: A rare sentence in quotation marks; Search Console messages; Lumen database. Look for the brand in the addresses of the sites that AI assistants cite: a complete copy of the shop is sometimes hiding there.
- Good result: The original ranks ahead: nothing to do. Page wrongly removed: dispute it quickly with evidence.
- Mistake to avoid: False statement; rewriting the page in the belief that it was penalized. Ordering or logging in on the copy to take a look.
- Sources: https://developers.google.com/search/docs/ranking/ranking-systems-guide https://developers.google.com/search/docs/essentials/spam-policies https://www.seroundtable.com/fake-dmca-takedowns-google-search-41596.html
