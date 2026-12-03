# Expected result: backlink-gap

Recomputed from `input/` by `expected.py` (standard library only: `python tests/backlink-gap/expected.py`). Rules: `skills/backlink-gap/SKILL.md`. The thresholds are rules of thumb, labelled as such in the skill; the numbers below follow from them on the sample data.

## Findings that must be present

- Your page: position 8, 9 referring domains, 9 dofollow, 2,150 words.
- Pages above: 33, 26 and 22 dofollow referring domains; median 26; ratio 26 / 9 = 2.89: authority gap. Domains to gain: 17. Words: 2,150 = 90% of the median 2,400.
- 4 of the page's 9 referring domains are Group A flags from the toxic audit. Report this alongside the unadjusted gap.
- Intersect, 26 rows. Taken out 17: 7 domains that link to you per backlinks.csv although the intersect shows 0 (barmanager-academy, cafeowners-forum, kitchen-gear-blog, foodtruck-startup, bakery-business-tips to the template page; payroll-guides to the tip pooling guide; hrsoftware-compare to the homepage); 4 counted as linking in the intersect; shiftnest.example and ROTALY.example (competitor in capitals); 3 spam (bestapps-directory, seo-link-exchange, casino-royale-tips); 1 off-topic (travel-nomad-diary).
- Prospects 9: priority 1 restaurantowner-hub.example (DR 58, 3 competitors), hospitalitytech-review.example (DR 52, 3); priority 2 smallbizplaybook.example (DR 61, 2), labor-law-updates.example (DR 49, 2); priority 3 chainrestaurant-news.example (DR 55, 1); priority 4 retailops-weekly, workforce-insider, shiftwork-health, startup-tools-list.

## Output of expected.py

```
your page: position 8, 9 referring domains, 9 dofollow, 2150 words
  rotaly.example/restaurant-scheduling-software: position 2, RD 41, dofollow 33, words 2400
  crewclock.example/industries/restaurants: position 3, RD 33, dofollow 26, words 1900
  staffgrid.example/restaurant-staff-scheduling: position 4, RD 27, dofollow 22, words 2600
competitor median dofollow RD: 26; ratio 2.89
verdict: authority gap; dofollow domains to gain to reach the median: 17
competitor median words 2400; yours 2150 = 90% of median

intersect rows: 26
  [1 highest] restaurantowner-hub.example: DR 58, traffic 41000, restaurant management (niche), links to 3 of 3 competitors
  [1 highest] hospitalitytech-review.example: DR 52, traffic 28500, hospitality technology (niche), links to 3 of 3 competitors
  [2 high] smallbizplaybook.example: DR 61, traffic 88000, small business (near), links to 2 of 3 competitors
  [2 high] labor-law-updates.example: DR 49, traffic 16800, employment law (near), links to 2 of 3 competitors
  [3 medium] chainrestaurant-news.example: DR 55, traffic 36000, restaurant management (niche), links to 1 of 3 competitors
  [4 lower] retailops-weekly.example: DR 29, traffic 2100, retail operations (near), links to 2 of 3 competitors
  [4 lower] workforce-insider.example: DR 44, traffic 12500, hr software (niche), links to 1 of 3 competitors
  [4 lower] shiftwork-health.example: DR 27, traffic 1800, workforce wellbeing (niche), links to 1 of 3 competitors
  [4 lower] startup-tools-list.example: DR 36, traffic 7400, software reviews (near), links to 1 of 3 competitors
prospects: 9; by priority: {'1 highest': 2, '2 high': 2, '3 medium': 1, '4 lower': 4}
excluded: 17
  cafeowners-forum.example: links to you per your backlink export, to shiftnest.example/templates/restaurant-schedule-template
  hrsoftware-compare.example: links to you per your backlink export, to shiftnest.example/
  payroll-guides.example: links to you per your backlink export, to shiftnest.example/blog/tip-pooling-guide
  kitchen-gear-blog.example: links to you per your backlink export, to shiftnest.example/templates/restaurant-schedule-template
  foodtruck-startup.example: links to you per your backlink export, to shiftnest.example/templates/restaurant-schedule-template
  bestapps-directory.example: spam signal
  seo-link-exchange.example: spam signal
  casino-royale-tips.example: spam signal
  travel-nomad-diary.example: off-topic (travel)
  barmanager-academy.example: links to you per your backlink export, to shiftnest.example/templates/restaurant-schedule-template
  capterra-like-reviews.example: already links to you
  smallbiz-saas-stack.example: already links to you
  restaurant-marketing-pro.example: already links to you
  hotelstaff-blog.example: already links to you
  rotaly.example: your site or a competitor
  shiftnest.example: your site or a competitor
  bakery-business-tips.example: links to you per your backlink export, to shiftnest.example/templates/restaurant-schedule-template
```
