# Expected result: link-prospect-list

Recomputed from `input/` by `expected.py` (standard library only: `python tests/link-prospect-list/expected.py`). Rules: `skills/link-prospect-list/SKILL.md`. The thresholds are rules of thumb, labelled as such in the skill; the numbers below follow from them on the sample data.

## Findings that must be present

- 16 prospects: 13 qualified, 3 rejected.
- Rejected: topstartupblog.example (spam outbound, any-topic write for us, 90 visits), seo-link-exchange.example (spam outbound, link exchange, 30 visits), travel-nomad-diary.example (off-topic).
- Tier 1 (6), in order: hospitalitytech-review (unlinked mention, AI cited), smallbizplaybook (unlinked mention), posintegrations (partner page), barmanager-academy (links to a broken page of yours: redirect first), chainrestaurant-news (unlinked mention), shiftwork-health (unlinked mention).
- Tier 2 (6): restaurantowner-hub and hrsoftware-compare (best-of lists, AI cited), payroll-guides (resource page), labor-law-updates (broken link replacement), cafeowners-forum (resource page, no named person), foodtruck-startup (resource page).
- Tier 3 (1): workforce-insider (guest article, "editorial team": no named person).
- First batch: the five tier 1 prospects that are ready, plus restaurantowner-hub. Hold barmanager-academy until the redirect is live.
- Drafts under 100 words, marked "you send"; no invented contact; the rule on bought links said once.

## Output of expected.py

```
  tier 1 | hospitalitytech-review.example | unlinked mention: ask for the link | DR 52 | competitors 3 | AI cited yes | contact: Sam Lee (reviews editor) | niche
  tier 1 | smallbizplaybook.example | unlinked mention: ask for the link | DR 61 | competitors 2 | AI cited no | contact: Priya Nair (managing editor) | near
  tier 1 | posintegrations.example | partner page listing | DR 46 | competitors 2 | AI cited no | contact: Partner team (Ravi Shah) | niche
  tier 1 | barmanager-academy.example | their link points to a broken page of yours: fix with a redirect, then ask to update | DR 31 | competitors 2 | AI cited no | contact: Mia Rossi (course lead) | niche
  tier 1 | chainrestaurant-news.example | unlinked mention: ask for the link | DR 55 | competitors 1 | AI cited no | contact: Jordan Hale (reporter) | niche
  tier 1 | shiftwork-health.example | unlinked mention: ask for the link | DR 27 | competitors 1 | AI cited no | contact: Dr. Ellis Park (author) | niche
  tier 2 | restaurantowner-hub.example | ask to be reviewed for the list | DR 58 | competitors 3 | AI cited yes | contact: Dana Ortiz (editor) | niche
  tier 2 | hrsoftware-compare.example | ask to be reviewed for the list | DR 47 | competitors 2 | AI cited yes | contact: Alex Kim (editor) | niche
  tier 2 | payroll-guides.example | resource page: suggest your template or guide | DR 41 | competitors 3 | AI cited no | contact: Tom Becker (owner) | niche
  tier 2 | labor-law-updates.example | broken link replacement: offer your page instead of the dead one | DR 49 | competitors 2 | AI cited no | contact: Chris Novak (editor) | near
  tier 2 | cafeowners-forum.example | resource page: suggest your template or guide | DR 34 | competitors 2 | AI cited no | contact: no named person: find the page owner first | niche
  tier 2 | foodtruck-startup.example | resource page: suggest your template or guide | DR 18 | competitors 2 | AI cited no | contact: Nora Diaz (founder) | niche
  tier 3 | workforce-insider.example | guest article for an editorial site | DR 44 | competitors 1 | AI cited no | contact: no named person: find the page owner first | niche
qualified: 13; by tier: {1: 6, 2: 6, 3: 1}
named contact missing: 2
rejected: 3
  topstartupblog.example: links out to casino, loans or pills; off-topic (general); traffic 90 < 500 a month; 'write for us' on any topic
  seo-link-exchange.example: links out to casino, loans or pills; off-topic (link exchange); traffic 30 < 500 a month
  travel-nomad-diary.example: off-topic (travel)
```
