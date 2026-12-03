# What to export for the toxic backlink audit

Menu names change; if one has moved, look for the nearest "Backlinks" or "Links" report and say so in the chat.

## File 1: backlinks, one row per link (needed)

| Tool | Where | Notes |
|---|---|---|
| Ahrefs | Site Explorer > your domain > Backlinks > show all links (not "one link per domain") > Export > CSV | Has DR, domain traffic, anchor, link type, external links, language, first seen |
| Semrush | Backlink Analytics > your domain > Backlinks > Export | Authority Score replaces DR; say so in the report |
| Moz | Link Explorer > Inbound Links > Export CSV | Domain Authority replaces DR; no traffic column (T3 and T4 become "unknown") |
| Google Search Console | Links > Export external links > Latest links (or More sample links) > CSV | Limited sample. No DR, traffic, anchors or link type. Flag visible spam or placement clues for review |

Columns the skill reads (names may differ by tool): referring page URL, referring page title, referring domain, Domain rating, Domain traffic, target URL, anchor, link type, external links on page, language, first seen.

Keep backlink rows for accurate counts. Remove any private fields the audit does not use.

## File 2: GA4 traffic acquisition (optional)

GA4 > Reports > Acquisition > Traffic acquisition > primary dimension "Session source" > last 90 days > Share > Download file (CSV). Referral visits add context to the audit.

## Your answers (in the chat)

Brand names, the 3 to 6 money keywords, whether Search Console shows a manual action for unnatural links, and whether links were ever bought or built.
