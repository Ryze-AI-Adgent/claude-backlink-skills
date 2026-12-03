# Examples

The sample exports feature ShiftNest, a fictional restaurant scheduling app. All sites and contacts are fictional. The prospect list covers individual pages. The backlink export covers entire domains.

| Skill | Request | Sample exports | Answer |
|---|---|---|---|
| `toxic-backlink-audit` | "Which of my backlinks are toxic, and should I disavow anything?" ([full prompt](../tests/toxic-backlink-audit/prompt.md)) | [backlinks](data/backlinks.csv) | [real-run-toxic.md](real-run-toxic.md) |
| `backlink-gap` | "Do I need more links to outrank my competitors for 'restaurant scheduling software'?" ([full prompt](../tests/backlink-gap/prompt.md)) | [referring domains per page](data/page-referring-domains.csv), [link intersect](data/link-intersect.csv), [backlinks](data/backlinks.csv) | [real-run-gap.md](real-run-gap.md) |
| `link-prospect-list` | "Which of these sites should I contact for links, and what should I say?" ([full prompt](../tests/link-prospect-list/prompt.md)) | [prospects](data/prospects.csv) | [real-run-prospects.md](real-run-prospects.md) |
| `lost-backlink-review` | "Which lost backlinks should we try to get back, and are any of our own pages broken?" ([full prompt](../tests/lost-backlink-review/prompt.md)) | [lost backlinks](data/lost-backlinks.csv), [pages with links](data/top-pages.csv), [backlinks](data/backlinks.csv) | [real-run-lost.md](real-run-lost.md) |

## What is planted in the data

- An agency campaign from March 2024: 64 pages of one directory with the same exact-match anchor, plus three "write for us" and "sponsored network" posts, all pointing at the page that should rank.
- Random spam from September 2026: casino, pills, loans and a scraper directory, one of them with a plain brand anchor.
- Links that look odd but are fine: a German page, exact anchors on sites with real traffic, nofollow review sites.
- A competitor that appears in its own intersect in capital letters, spam and off-topic domains, and seven sites the intersect missed. Several point to broken pages.
- Lost links of every kind: removed, page gone, redirected, noindex, not canonical, a crawl error, and two not worth chasing.
- Two pages of the site that return 404 and one that redirects to the homepage, all with links.

## How the answers were made

Codex followed each skill on the included exports and used Python for counting. The answers link to their run logs. The data came from the sample files.
