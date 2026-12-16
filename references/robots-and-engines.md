# Robots, search engines and AI: who reads what

Status on 2026-12-15. Changes within 1 to 3 months: after that, reread the official pages.

## Robots and search engines

### The robots to know

| Robot | Company | Used for | If you block it | Advice |
|---|---|---|---|---|
| Googlebot | Google | Google Search and Google's AI answers | No more Google; no more Brave either; Apple follows the same rule if Applebot is not named | Always allow |
| Google-Extended (just a line in robots.txt) | Google | Training and sources for the Gemini app | No effect on Google Search or AI Overviews. The site drops out of the Gemini app's sources | Allow it to be cited everywhere |
| bingbot | Microsoft | Bing, Copilot, part of ChatGPT, DuckDuckGo, Yahoo | Missing from all these services, fully or partly | Always allow |
| OAI-SearchBot | OpenAI | ChatGPT search | Missing from answers; a plain link to the site may still appear | Allow |
| ChatGPT-User | OpenAI | Page opened at a person's request | May bypass robots.txt; does not decide whether the site is present in search | Allow. Blocked on purpose: the owner's choice, to record in A7 |
| GPTBot | OpenAI | Training | Excluded from training only | Your choice |
| OAI-AdsBot | OpenAI | Checking of ad landing pages | Ad hampered | Allow if you advertise on ChatGPT |
| Claude-SearchBot, Claude-User | Anthropic | Search and reading on request | Less visible in Claude | Allow |
| ClaudeBot | Anthropic | Training | Excluded from training only | Your choice |
| PerplexityBot | Perplexity | Search | Risk of being missing | Allow |
| Perplexity-User | Perplexity | Reading on request | Generally ignores robots.txt | Allow |
| MistralAI-Index, MistralAI-User | Mistral | Search and reading on request | Not read | Allow |
| Applebot | Apple | Siri, Spotlight, Safari | Drops out of Apple search | Allow |
| meta-webindexer | Meta | Meta AI | Less likely to be cited | Allow |
| facebookexternalhit | Meta | Link previews | Broken previews on Facebook, Instagram, Messenger | Allow |
| Amzn-SearchBot | Amazon | Alexa | Not eligible | Allow |
| DuckDuckBot, DuckAssistBot | DuckDuckGo | Search, AI answers | Missing from AI answers | Allow |
| Qwantbot, Qwantify | Qwant (and European index shared with Ecosia) | Search | Not read | Allow |
| CCBot, Applebot-Extended, meta-externalagent, Amazonbot, MistralAI-Training | Various | Mostly training | No known effect on their search | Your choice |

A robot's name is easy to copy. Verify the IP address before trusting a server log. No official robot is documented for Grok.

### Who feeds whom

| Service | Known source | Practical lever |
|---|---|---|
| Google AI Overviews and AI Mode | Google's index | Rank well in Google |
| Copilot | Bing's index | Bing Webmaster Tools |
| ChatGPT | OpenAI's own index and partners, including Microsoft. The share varies by account | OAI-SearchBot allowed, a page that answers, presence on the cited sites |
| Claude | Brave, at least in part, and its own robot | Be in Brave; text in the initial code |
| Perplexity | Its own index; Brave lists it among its customers | PerplexityBot allowed |
| Mistral | Its own index; Brave lists it among its customers | MistralAI-Index allowed |
| DuckDuckGo | Mostly Bing | Bing |
| Yahoo | Bing at least in part (share not verified) | Bing |
| Ecosia | In France, mostly the European index shared with Qwant, supplemented by Bing and Google | Qwantbot allowed, Bing |
| Qwant | Shared European index, supplemented by Bing (share not published) | Qwantbot allowed, Bing |

### Cloudflare: the 2026 trap

Since 2026-09-15, choosing "Block" on the Training line also stops Googlebot, Bingbot and Applebot. "Block on pages with ads" does the same on pages with ads. To refuse training only, the right choice is "Disallow AI Training". However, it also refuses Google-Extended (and therefore the Gemini app's sources), and some sites have seen PerplexityBot refused. To keep every door open, Gemini included: Search, Agent and Training on "Allow". Nothing proves that training improves rankings. To refuse training without losing Gemini or Perplexity: Training on "Allow", and refusals written robot by robot in robots.txt.

### Typical robots.txt for a site that wants to be cited

```
User-agent: *
Disallow: /admin/
Disallow: /cart/

Sitemap: https://www.example.com/sitemap.xml
```

No line is needed to allow a robot. This file is public and protects nothing: a truly private document needs a password.
