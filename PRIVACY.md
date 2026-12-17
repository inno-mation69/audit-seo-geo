# Privacy

Last updated: December 17, 2026.

`audit-seo-geo` runs on your computer. Inno-Mation, its publisher, receives nothing: no address of an audited site, no report, no usage statistics. There is no server behind this plugin and no account to create.

## What is written on your computer

The scripts save the pages they read, the screenshots and the report in the audit folder you choose. They stay there until you delete them. Pages of a site can contain personal data, such as names or email addresses: delete the folder when you no longer need it.

## What is sent, to whom and when

| Sent to | What | When |
|---|---|---|
| The audited site, and the competitors you name | Ordinary requests for public pages | `crawl.py`, `screen.py`, `speed.py`, `competitors.py` |
| Services that site loads (statistics, ads, maps) | What a browser sends when it opens the page | `screen.py`, `speed.py` |
| web.archive.org | The domain name of the audited site | `crawl.py`, to find old addresses |
| Google Tag Manager | The public container ID of the site | `crawl.py` and `gtm.py`, if the site uses one |
| Google PageSpeed Insights | The addresses to test, and your Google key if you give one with `--key-file` | `speed.py` |
| Google Search Console and Google Analytics | Read-only requests, signed with your own service account key | `access.py --key`, only if you give a key |
| Google Search Status | Nothing about you or the site | `access.py`, to get the dates of Google updates |
| OpenRouter, which passes it to the AI models | The questions you prepared and the country, with your OpenRouter key | `ai.py`, only if you give a key with `--key-file` and a spending limit with `--max-spend` |

The scripts never look for keys on your computer: you name the file that holds each one. Each key is sent only to the service it belongs to. The scripts do not write it in the report.

These services have their own privacy policies: [Google](https://policies.google.com/privacy), [OpenRouter](https://openrouter.ai/privacy), [Internet Archive](https://archive.org/about/terms). What Claude reads during the audit is covered by [Anthropic's privacy policy](https://www.anthropic.com/legal/privacy).

## Questions

Open an [issue](https://github.com/inno-mation69/audit-seo-geo/issues), or write to contact@inno-mation.com.
