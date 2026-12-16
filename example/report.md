# Visibility audit: linden-bakery.example

2026-12-15 · example on an invented site · 24 pages read

## 1. In short

**2 blocking points to fix before anything else. Then 5 important points.**

Your bakery has a good website: fast, clear, with real photos. But the page that sells your custom cakes is hidden from Google, and ChatGPT gives the wrong opening hours.

| | To fix | Pass | Not checked | Does not concern you |
|---|---|---|---|---|
| Blocking | 2 | 11 | 8 | 3 |
| Important | 5 | 39 | 18 | 19 |
| Useful | 3 | 8 | 2 | 1 |

"Blocking" means: prevents you from being found, distorts your money, or exposes you to a legal risk.

**Do first**

1. Make the "Custom cakes" page visible in Google.
2. Write the same opening hours on the site, the Google Business Profile and Facebook.
3. Give a real title to the home page and the bread page.

**Your call**

- Whether or not to let AI companies learn from your published recipes.

**Check first**

- Is the Google Business Profile in your name? Read access is enough to find out.

## 2. What to fix

### 2.1 The "Custom cakes" page asks Google not to show it

**What we saw.** The page /custom-cakes contains the "noindex" instruction. Read on 2026-12-15. The 23 other pages do not have it.

**What it changes for you.** Someone searching for "custom birthday cake" in your town cannot land on this page.

**Fix.** In WordPress, open the page, then the Yoast SEO box, "Advanced" section. To the question "Allow search engines to show this content in search results?", answer "Yes".

**To copy**, the line to remove if your webmaster works in the code:

```
<meta name="robots" content="noindex">
```

**Who, how long.** You or your webmaster: five minutes.

**How to check.** Search Console, "URL Inspection", then "Test live URL". The page must be reported as indexable.

### 2.2 Your opening hours change from one place to another

**What we saw.**

| Where | Sunday | Monday |
|---|---|---|
| Your site, Contact page | 7 am to 1 pm | closed |
| Your Facebook page | closed | 7 am to 7 pm |
| ChatGPT's answer, 2026-12-15 | closed | 7 am to 7 pm |

**What it changes for you.** A customer may find the door closed on Monday, or not come on Sunday.

**Fix.** Correct Facebook, then the Google Business Profile if it carries the same error. The site is right, you have nothing to change there.

**Who, how long.** You: fifteen minutes.

**How to check.** Ask ChatGPT again one month later: "What are the opening hours of Linden Bakery?"

### What your customers look for, against your competitors

Three bakeries in the same town, read on 2026-12-15.

| What the customer looks for | Your page | Best page seen elsewhere | What yours lacks | Decision |
|---|---|---|---|---|
| Custom birthday cake | /custom-cakes, hidden | Bakery A, /birthday-cakes | Prices per serving, notice needed | Improve |
| Gluten-free bread | none | Bakery B, /gluten-free | You bake it on Thursdays and say so nowhere | Create |
| Bread delivery | none | Bakery C, /delivery | You do not deliver | Leave |

### Titles and descriptions to replace

| Page | Today's title | Proposed title |
|---|---|---|
| Home page | Home | Sourdough bakery, Linden Bakery |
| /custom-cakes | Our cakes | Custom birthday cakes, ready in 48 hours |
| /breads | Page 2 | Sourdough and specialty breads, with prices |

The descriptions and the other pages are in `paste-ready.md`.

## 3. What works, to keep

- The site loads fast on a phone.
- Bread prices are written as text: Google and AI assistants can read them.
- Each product page has its own photo.

## 4. What not to do

- Do not create one page per neighboring town with the same text. Google may see it as filler.
- Do not offer a pastry in exchange for a Google review: Google prohibits it.

## 5. Plan

| When | Action | Owner | How you know it is done |
|---|---|---|---|
| Week 1 | Make the cake page visible | Webmaster | Search Console accepts it |
| Week 1 | Correct the hours everywhere | You | Three places, same hours |
| Days 8 to 30 | Write the gluten-free bread page | You, then the webmaster | The page is online, with days and prices |
| Days 8 to 30 | Replace the three titles | Webmaster | The new titles show in Google |
| Days 31 to 90 | Ask the AI assistants again | You | The right hours come back |

## 6. What could not be checked

- **Your clicks and positions in Google.** Read access to Search Console is needed.
- **Your Google Business Profile.** Access is needed, or a screenshot of its statistics.
- **Your reviews.** Tell us how you ask your customers for them.
