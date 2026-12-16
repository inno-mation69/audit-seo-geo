# Asking AI assistants without fooling yourself

Ask each question in a new conversation, without an account when possible, in the language and from the country the site targets. Copy the answer and the sites cited. Do not scrape the answers of the apps with a robot: by hand, or through the API with `ai.py`, and say so.

Write the questions in `questions.txt`, one per line, with their family:

```
identity | Who is [brand] in [city]?
identity | What services or products does [brand] offer, and at what prices?
identity | Where is [brand] and how do I contact it?
brand | What do customers think of [brand]?
recommendation | Which [trade] should I choose in [city] for [need]?
price | How much does [service] cost in [city]?
comparison | [option A] or [option B] for [need]?
```

First audit: these seven lines are enough, plus two or three recommendations, asked once. It is a glimpse. To measure and follow over time, see below.

**What it costs:** one question asked to the four assistants comes to about $0.25, so seven questions to $1.75. With less money: keep all the families and drop assistants, starting with the most expensive (Claude, Gemini). ChatGPT and Perplexity alone: about $0.08 per question. The `--max-spend` limit covers the whole folder, earlier runs included.

**The name is also a trade or a city** ("Denver Roofing", "Pizza Lyon"): give the domain as the brand (`--brand denverroofing-example.com`), otherwise any answer about that trade counts as a mention.

The recommendation, price and comparison families never contain the name of the business: the script refuses. "[brand] or [competitor]?" goes in `brand`.

Two assistants that give two phone numbers, two addresses or two different prices: report it (D1) and look for the wrong source.

## Check what the assistant knows about the business (D1)

One conversation per assistant, the four questions as they are:

1. Who is [brand] in [city]?
2. What services or products does [brand] offer, and at what prices?
3. Where is [brand] and how do I contact it?
4. What do customers think of [brand]?

Compare each answer with the site: correct, wrong, outdated or absent. A wrong answer points back to the page or directory that caused it.

## Measure presence (D2 to D4)

To follow over time: 20 questions from real customers, 70% without the brand name, in four families:

- recommendation: "Which [trade] should I choose in [city] for [need]?"
- price: "How much does [service] cost in [city]?"
- comparison: "[option A] or [option B] for [need]?"
- brand: "Is [brand] reliable?"

8 runs per question, over several days. Fewer than 100 answers per assistant: give the counts ("3 times out of 16"), not a percentage. A single run proves nothing: it shows who gets cited.

## Record

`ai.py` fills it in `ai.md`. By hand:

| Date | Assistant | Model shown | Account? | Question | Family | Run | Page cited | Name mentioned | Recommended | Correct | Sites cited | Competitors |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

Count separately, assistant by assistant: page cited, name mentioned, recommended, correct. Never a single "GEO score".
