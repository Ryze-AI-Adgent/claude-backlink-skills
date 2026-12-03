# Expected result: toxic-backlink-audit

Recomputed from `input/` by `expected.py` (standard library only: `python tests/toxic-backlink-audit/expected.py`). Rules: `skills/toxic-backlink-audit/SKILL.md`. The thresholds are rules of thumb, labelled as such in the skill; the numbers below follow from them on the sample data.

## Findings that must be present

- 105 links, 41 referring domains (after lower-casing and dropping `www.`).
- Dofollow: 36 of 41 domains = 87.8% (watch band); 99 of 105 links = 94.3%.
- Anchor mix by domain: brand 19 (46.3%), descriptive 7 (17.1%), exact match 6 (14.6%), generic 5 (12.2%), URL 3 (7.3%), off-topic 1 (2.4%). By link: exact match 69 of 105 = 65.7%, driven by `bestbiztools-hub.example` (64 links, one anchor).
- Toxic: 8 of 41 domains = 19.5% (critical band); 71 of 105 links = 67.6%. Review: 0.
- Group A (T4, T5 or T6), 4 domains, 67 links, first seen 2024-03-04 to 2024-03-09, all to `/restaurant-scheduling`: bestbiztools-hub.example (T2 T3 T4 T5), topstartupblog.example (T2 T3 T4 T6), growthpost-daily.example (T2 T3 T4 T6), bizarticles-network.example (T2 T3 T4 T6).
- Group B, 4 domains, 4 links, September 2026: casino-bonus-hub.example (T1 T2 T3), free-seo-links-dir.example (T2 T3), pills-discount-shop.example (T1 T2 T3), cheap-loans-today.example (T1 T2 T3).
- Not toxic: workforce-insider-de.example (German page, no signal); opsbook.example and saas-weekly.example (exact anchors but real traffic); nofollow links need no action.
- Action: ask to remove the likely scheme links and recheck in two weeks. No manual action was reported and the evidence does not establish one is likely. Leave out the disavow draft.
- Traps: 64 links from one domain (by-link vs by-domain mix), a foreign-language page that is fine, a brand anchor on a spam directory (still toxic by T2 and T3), a "click here" anchor on a pills site.

## Output of expected.py

```
links: 105, referring domains: 41
dofollow domains: 36 of 41 = 87.8%
dofollow links: 99 of 105 = 94.3%
anchor mix by domain: {'brand': '19 (46.3%)', 'descriptive': '7 (17.1%)', 'exact': '6 (14.6%)', 'generic': '5 (12.2%)', 'url': '3 (7.3%)', 'off-topic': '1 (2.4%)'}
anchor mix by link: {'exact': '69 (65.7%)', 'brand': '19 (18.1%)', 'descriptive': '7 (6.7%)', 'generic': '5 (4.8%)', 'url': '4 (3.8%)', 'off-topic': '1 (1.0%)'}

toxic domains: 8 of 41 = 19.5%
links from toxic domains: 71 of 105 = 67.6%
review domains: 0

Group A: pattern that looks bought or built: 4 domains, 67 links
  bestbiztools-hub.example: links 64, DR 12, traffic 40, external links 210, first seen 2024-03-04, anchor 'restaurant scheduling software', signals: T2 link farm page; T3 no real traffic; T4 exact-match anchor from a weak site; T5 repeated across 10+ pages
  bizarticles-network.example: links 1, DR 16, traffic 55, external links 310, first seen 2024-03-09, anchor 'staff scheduling software', signals: T2 link farm page; T3 no real traffic; T4 exact-match anchor from a weak site; T6 sold placement named on the page
  growthpost-daily.example: links 1, DR 19, traffic 70, external links 240, first seen 2024-03-07, anchor 'restaurant scheduling software', signals: T2 link farm page; T3 no real traffic; T4 exact-match anchor from a weak site; T6 sold placement named on the page
  topstartupblog.example: links 1, DR 21, traffic 90, external links 186, first seen 2024-03-06, anchor 'employee scheduling app', signals: T2 link farm page; T3 no real traffic; T4 exact-match anchor from a weak site; T6 sold placement named on the page

Group B: apparent unsolicited spam: 4 domains, 4 links
  casino-bonus-hub.example: links 1, DR 9, traffic 0, external links 950, first seen 2026-09-12, anchor 'online casino bonus', signals: T1 spam topic; T2 link farm page; T3 no real traffic
  cheap-loans-today.example: links 1, DR 6, traffic 0, external links 870, first seen 2026-09-16, anchor 'best staff app', signals: T1 spam topic; T2 link farm page; T3 no real traffic
  free-seo-links-dir.example: links 1, DR 3, traffic 0, external links 1480, first seen 2026-09-13, anchor 'shiftnest', signals: T2 link farm page; T3 no real traffic
  pills-discount-shop.example: links 1, DR 4, traffic 0, external links 1120, first seen 2026-09-15, anchor 'click here', signals: T1 spam topic; T2 link farm page; T3 no real traffic

referring domains without the toxic ones: 33
toxic links by target page: {'shiftnest.example/restaurant-scheduling': 67, 'shiftnest.example/': 4}
non-English page with no signal (not toxic): workforce-insider-de.example (de)
```
