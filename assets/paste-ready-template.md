# Template: paste-ready.md, the webmaster's file

A separate file, delivered with the report. The webmaster opens it and works without calling us. Keep it plain: an empty part disappears. No word limit, but no sentence that does not help to do the work.

Three rules, because a mistake here goes live:

- **Only facts read on the site or in a register.** An unknown value stays in brackets and reappears under "To confirm" at the end.
- **Each piece is tried before it is given**: redirect to a page that answers 200, JSON checked with `python -m json.tool`, title that contradicts no finding in the report.
- **Each verification step proposed is tried too.** A command that does not work on this site destroys trust in everything else.

---

# Paste-ready: [site]

[date] · For the webmaster. The reasons are in the report.

## 1. Titles and descriptions

[The 10 to 15 pages that sell or bring the most visits, even when only one of the two boxes changes. On a smaller site: all of them. Title: subject first, about 60 characters. Description: about 150 characters, a fact specific to the page. Say "keep" when the existing one is good.]

| Page | Title | Description |
|---|---|---|

[Main heading (H1) missing or duplicated: one line per page, with the text to use.]

## 2. Structured data

[One complete block for the business, on the home page: name, address, phone, hours, official identifier, social profiles. One block per useful page template: product, article, course, job posting. Real values, nothing that is not visible on the page. No stars for yourself.]

```html
<script type="application/ld+json">
{ }
</script>
```

## 3. Redirects

| Old address | New address | Why |
|---|---|---|

[Then the same list in the form the site's tool expects: .htaccess, plugin, host setting.]

## 4. Settings

[Complete robots.txt if it changes; tag or header to remove; canonical per page template; sitemap. Give the whole file, not the line alone.]

## 5. Texts

[First paragraph of the pages that sell, missing legal information, sentence under the form, questions and answers. Ready to publish.]

## 6. Images

| Image | Today's weight | Description to use |
|---|---|---|

[Heaviest first, with the useful width.]

## 7. Searches to target, and who holds them

[8 to 12 real searches: Google autocomplete, customer questions, Search Console if access is given. Without a known volume, say so: never invent a number.]

| Search | Page of the site that should answer | Who shows up today | What they have that you lack |
|---|---|---|---|

## 8. Similar pages to merge

[Page kept, pages to fold into it, what is taken from each, redirect. Only if they share the same search.]

## To confirm before publishing

[All the values in brackets, and the questions for the owner.]
