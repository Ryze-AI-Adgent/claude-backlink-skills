# Expected result: lost-backlink-review

Recomputed from `input/` by `expected.py` (standard library only: `python tests/lost-backlink-review/expected.py`). Rules: `skills/lost-backlink-review/SKILL.md`. The thresholds are rules of thumb, labelled as such in the skill; the numbers below follow from them on the sample data.

## Findings that must be present

- 10 lost links, 2026-09-18 to 2026-11-12: high 3, medium 2, recheck first 1, low 2, ignore 2.
- High: smallbizplaybook.example (DR 61, 88,000, page 404), chainrestaurant-news.example (DR 55, 36,000, link removed), payroll-guides.example (DR 41, 9,800, link removed; domain still links to /blog/tip-pooling-guide).
- Medium: retailops-weekly.example (DR 29, not canonical), shiftwork-health.example (DR 27, link removed).
- Recheck first: workforce-insider.example (DR 44, 12,500, crawl error; high if real).
- Low: hospitalitytech-review.example (nofollow, noindex), kitchen-gear-blog.example (DR 22, redirected; domain still links from /resources).
- Ignore: waiter-tips-blog.example (DR 12, 150), travel-hr-notes.example (DR 14, 90, nofollow "website").
- Three link removals are ready for a restoration request. Check the missing article and the canonical page first.
- Part B: 301 /templates/restaurant-schedule-template to /templates/restaurant-schedule (7 referring domains, 6 dofollow, target 260 clicks); /blog/tip-pooling-guide to /blog/tip-pooling (5, 4, 180 clicks); /features/time-clock, now redirecting to the homepage, to /time-clock (2, 2, 140 clicks). Total 14 distinct referring domains, 12 dofollow.

## Output of expected.py

```
lost links: 10, from 2026-09-18 to 2026-11-12
  [high] smallbizplaybook.example DR 61, traffic 88000, dofollow, Page not found (404), to shiftnest.example/restaurant-scheduling, lost 2026-09-18
  [high] chainrestaurant-news.example DR 55, traffic 36000, dofollow, Link removed, to shiftnest.example/, lost 2026-10-09
  [high] payroll-guides.example DR 41, traffic 9800, dofollow, Link removed, to shiftnest.example/restaurant-scheduling, lost 2026-10-02; domain still links to shiftnest.example/blog/tip-pooling-guide
  [medium] retailops-weekly.example DR 29, traffic 2100, dofollow, Not canonical, to shiftnest.example/, lost 2026-10-14
  [medium] shiftwork-health.example DR 27, traffic 1800, dofollow, Link removed, to shiftnest.example/restaurant-scheduling, lost 2026-10-30
  [recheck first (high if real)] workforce-insider.example DR 44, traffic 12500, dofollow, Crawl error, to shiftnest.example/, lost 2026-11-10
  [low] hospitalitytech-review.example DR 52, traffic 28500, nofollow, Noindex, to shiftnest.example/, lost 2026-11-03
  [low] kitchen-gear-blog.example DR 22, traffic 900, dofollow, Redirected, to shiftnest.example/, lost 2026-10-21; domain still links to shiftnest.example/templates/restaurant-schedule-template
  [ignore] travel-hr-notes.example DR 14, traffic 90, nofollow, Page not found (404), to shiftnest.example/, lost 2026-11-12
  [ignore] waiter-tips-blog.example DR 12, traffic 150, dofollow, Link removed, to shiftnest.example/, lost 2026-09-25
by priority: {'high': 3, 'medium': 2, 'recheck first': 1, 'low': 2, 'ignore': 2}
domains that still link through another page: 2

your linked pages with a missing or unsuitable target:
  shiftnest.example/templates/restaurant-schedule-template: HTTP 404, 7 referring domains (6 dofollow) -> 301 to shiftnest.example/templates/restaurant-schedule (260 clicks); linkers: bakery-business-tips.example, barmanager-academy.example, cafeowners-forum.example, chef-career-hub.example, foodtruck-startup.example, kitchen-gear-blog.example, retail-staffing-blog.example
  shiftnest.example/blog/tip-pooling-guide: HTTP 404, 5 referring domains (4 dofollow) -> 301 to shiftnest.example/blog/tip-pooling (180 clicks); linkers: cityfood-journal.example, diner-ops.example, hospitality-hr.example, payroll-guides.example, tipjar-news.example
  shiftnest.example/features/time-clock: HTTP 301 (now redirects to shiftnest.example/), 2 referring domains (2 dofollow) -> 301 to shiftnest.example/time-clock (140 clicks); linkers: hr-gadgets.example, saas-weekly.example
referring domains on broken or badly redirected pages: 14 (12 dofollow)
```
