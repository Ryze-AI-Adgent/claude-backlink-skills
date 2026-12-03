# Sample run: lost-backlink-review

Codex followed [the skill](../skills/lost-backlink-review/SKILL.md) on the sample exports in [data](README.md) using [the test prompt](../tests/lost-backlink-review/prompt.md). See the [run log](../tests/lost-backlink-review/runs.md).

# Lost backlink review: shiftnest.example, 2026-09-18 to 2026-11-12

## 1. Verdict

10 links were lost in the period: **3 high, 2 medium, 1 to recheck first, 2 low and 2 to ignore**. Three removals are ready for a restoration request. Check the missing article and the canonical page before contacting those editors. Three of your linked pages are broken or redirect to the homepage. Suggested 301 redirects would address links from 14 distinct referring domains, 12 dofollow.

## 2. Part B first: your broken pages that still have links

| Old URL | HTTP | Referring domains (dofollow) | Proposed 301 target (please confirm) | Target clicks, 28 days | Linking domains |
|---|---|---|---|---|---|
| shiftnest.example/templates/restaurant-schedule-template | 404 | 7 (6) | shiftnest.example/templates/restaurant-schedule | 260 | bakery-business-tips, barmanager-academy, cafeowners-forum, chef-career-hub, foodtruck-startup, kitchen-gear-blog, retail-staffing-blog |
| shiftnest.example/blog/tip-pooling-guide | 404 | 5 (4) | shiftnest.example/blog/tip-pooling | 180 | cityfood-journal, diner-ops, hospitality-hr, payroll-guides, tipjar-news |
| shiftnest.example/features/time-clock | 301 to the homepage | 2 (2) | shiftnest.example/time-clock | 140 | hr-gadgets, saas-weekly |

The time-clock page redirects to the homepage, which Google may treat like a lost page: point it at the matching page instead. Use permanent server-side redirects (301). Then, optionally, ask cityfood-journal (DR 52) and saas-weekly (DR 48) to update the URL.

## 3. Part A: lost links

| Referring domain | DR | Traffic | Type | Reason | Target | Lost | Priority | Action |
|---|---|---|---|---|---|---|---|---|
| smallbizplaybook.example | 61 | 88,000 | dofollow | Page not found (404) | /restaurant-scheduling | 2026-09-18 | high | find where the article moved; ask for the link on the new page |
| chainrestaurant-news.example | 55 | 36,000 | dofollow | Link removed | homepage | 2026-10-09 | high | ask the editor to restore it |
| payroll-guides.example | 41 | 9,800 | dofollow | Link removed | /restaurant-scheduling | 2026-10-02 | high | ask to restore it. The domain still links, to /blog/tip-pooling-guide, which is broken: the proposed redirect would lead that link to the current guide |
| retailops-weekly.example | 29 | 2,100 | dofollow | Not canonical | homepage | 2026-10-14 | medium | check the canonical version of issue 80; ask there only if it lacks the link |
| shiftwork-health.example | 27 | 1,800 | dofollow | Link removed | /restaurant-scheduling | 2026-10-30 | medium | ask to restore it |
| workforce-insider.example | 44 | 12,500 | dofollow | Crawl error | homepage | 2026-11-10 | recheck first (high if real) | recheck in 7 days before doing anything |
| hospitalitytech-review.example | 52 | 28,500 | nofollow | Noindex | homepage | 2026-11-03 | low | no action; the page is out of search |
| kitchen-gear-blog.example | 22 | 900 | dofollow | Redirected | homepage | 2026-10-21 | low | check the new page for the original link. The site also links to the broken template from /resources |

## 4. Email to draft (draft: you send)

For smallbizplaybook, chainrestaurant-news, payroll-guides and shiftwork-health:

> Subject: ShiftNest link in [page title]
>
> Hi [name], your article used to link to ShiftNest at [our URL], Would you consider restoring it if it still fits the article? Thanks.

For smallbizplaybook, first find the article's new address on their site.

## 5. Ignored

- waiter-tips-blog.example: DR 12, 150 visits a month.
- travel-hr-notes.example: DR 14, 90 visits a month, nofollow, anchor "website".

With [Ryze](../connector/README.md), I can recheck the workforce-insider link next week and inspect the three old URLs in Search Console after you add the redirects.
