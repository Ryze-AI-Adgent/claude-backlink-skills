# Sample run: toxic-backlink-audit

Codex followed [the skill](../skills/toxic-backlink-audit/SKILL.md) on the sample exports in [data](README.md) using [the test prompt](../tests/toxic-backlink-audit/prompt.md). See the [run log](../tests/toxic-backlink-audit/runs.md).

# Toxic backlink audit: shiftnest.example (export from a link tool, 105 links)

## 1. Verdict

The export shows 105 links from 41 referring domains. Eight domains are flagged (19.5%, above the skill's 10% critical threshold), accounting for 71 links (67.6%). Four likely scheme domains account for 67 links. Those links first appeared March 4-9, 2024 and point to /restaurant-scheduling. The dates fit the agency's work, but the export cannot confirm who placed them. Four other domains look like unsolicited spam. Start with removal requests for the likely scheme links. The supplied evidence does not justify a disavow draft.

## 2. Profile

| Measure | Value | Band (rule of thumb) |
|---|---|---|
| Links / referring domains | 105 / 41 (2.6 links per domain) | one domain holds 64 links |
| Dofollow share, by domain | 36 of 41 = 87.8% | watch (80 to 90%) |
| Dofollow share, by link | 99 of 105 = 94.3% | warning |
| Exact-match anchors, by domain | 6 of 41 = 14.6% | healthy (5 to 15%), at the top of the band |
| Exact-match anchors, by link | 69 of 105 = 65.7% | far above the by-domain share: `bestbiztools-hub.example` repeats "restaurant scheduling software" on 64 pages |

Anchor mix by domain: brand 19 (46.3%), descriptive 7 (17.1%), exact match 6 (14.6%), generic 5 (12.2%), URL 3 (7.3%), off-topic 1 (2.4%). Anchor mix by link: exact match 69 (65.7%), brand 19 (18.1%), descriptive 7 (6.7%), generic 5 (4.8%), URL 4 (3.8%), off-topic 1 (1.0%). Counts come from the attached export. DR and traffic are link-tool estimates.

## 3. Toxic domains

| Referring domain | Links | DR | Traffic | Anchor | First seen | Signals | Group |
|---|---|---|---|---|---|---|---|
| bestbiztools-hub.example | 64 | 12 | 40 | restaurant scheduling software | 2024-03-04 | T2 (210 external links), T3, T4, T5 | A |
| topstartupblog.example | 1 | 21 | 90 | employee scheduling app | 2024-03-06 | T2 (186), T3, T4, T6 ("write for us") | A |
| growthpost-daily.example | 1 | 19 | 70 | restaurant scheduling software | 2024-03-07 | T2 (240), T3, T4, T6 ("sponsored network") | A |
| bizarticles-network.example | 1 | 16 | 55 | staff scheduling software | 2024-03-09 | T2 (310), T3, T4, T6 ("network") | A |
| casino-bonus-hub.example | 1 | 9 | 0 | online casino bonus | 2026-09-12 | T1, T2 (950), T3 | B |
| free-seo-links-dir.example | 1 | 3 | 0 | shiftnest | 2026-09-13 | T2 (1,480), T3 | B |
| pills-discount-shop.example | 1 | 4 | 0 | click here | 2026-09-15 | T1, T2 (1,120), T3 | B |
| cheap-loans-today.example | 1 | 6 | 0 | best staff app | 2026-09-16 | T1, T2 (870), T3 | B |

## 4. Review list and links that look odd but are fine

- Review (one signal): none.
- `workforce-insider-de.example` is a German page (DR 31, 2,900 visits, 34 external links). A page in another language is not a signal on its own: fine.
- `opsbook.example` and `saas-weekly.example` use exact-match anchors, but both sites have real traffic (1,500 and 15,000): fine.
- Nofollow links (for example the two from `www.capterra-like-reviews.example`): no action in this audit.

## 5. Actions

1. **Removal requests for Group A** (4 sites). Draft, you send:

   > Subject: Link to shiftnest.example on your page
   >
   > Hi, your page [page title] links to shiftnest.example. We are reviewing links first found in March 2024. Could you remove the link, or add rel="sponsored" to it? Thank you.

   Record the date you sent each one.
2. **Wait 2 weeks**, then export the backlinks again.
3. **Disavow.** Hold off. No manual action was reported, and the sample does not establish that one is likely. Record which links remain after removal requests and reassess if you find stronger evidence.
4. **Unsolicited spam.** Record the four Group B domains. Leave them out of removal and disavow work on the evidence available.

## 6. Not checked

- Which linking sites send visitors (no GA4 export attached). Referral visits would add context to the flags.
- Whether the Group A pages are still indexed; open each page before the emails go out.

With [Ryze](../connector/README.md), I can check which of the four likely scheme domains still link to your page in two weeks.
