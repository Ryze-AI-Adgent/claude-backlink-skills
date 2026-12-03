# Sample run: backlink-gap

Codex followed [the skill](../skills/backlink-gap/SKILL.md) on the sample exports in [data](README.md) using [the test prompt](../tests/backlink-gap/prompt.md). See the [run log](../tests/backlink-gap/runs.md).

# Backlink gap: shiftnest.example/restaurant-scheduling for "restaurant scheduling software"

I used one index for all four pages. The exports do not show whether your page is indexed or matches the query.

## 1. Verdict

Your page ranks 8th with **9 dofollow referring domains**. The three pages above it have 33, 26 and 22: a **median of 26, 2.89 times yours**. That meets the skill's **authority gap** threshold. The difference is **17 dofollow referring domains**. Check indexing and search intent before prioritizing links. Your page has 2,150 words, 90% of the competitors' median of 2,400. Four of its nine referring domains show link scheme signals. Keep them visible when interpreting the raw count.

## 2. Pages

| Page | Position | Referring domains | Dofollow referring domains | Words |
|---|---|---|---|---|
| rotaly.example/restaurant-scheduling-software | 2 | 41 | 33 | 2,400 |
| crewclock.example/industries/restaurants | 3 | 33 | 26 | 1,900 |
| staffgrid.example/restaurant-staff-scheduling | 4 | 27 | 22 | 2,600 |
| **shiftnest.example/restaurant-scheduling** | **8** | **9** | **9** | **2,150** |

## 3. Prospect list (link intersect, 26 rows read)

| Priority | Domain | DR | Traffic | Topic | Competitors linked | What to look at |
|---|---|---|---|---|---|---|
| 1 highest | restaurantowner-hub.example | 58 | 41,000 | restaurant management (niche) | 3 of 3 | find the pages linking to the three competitors |
| 1 highest | hospitalitytech-review.example | 52 | 28,500 | hospitality technology (niche) | 3 of 3 | look for scheduling reviews linking to those sites |
| 2 high | smallbizplaybook.example | 61 | 88,000 | small business (nearby) | 2 of 3 | find the pages linking to both competitors |
| 2 high | labor-law-updates.example | 49 | 16,800 | employment law (nearby) | 2 of 3 | look for articles linking to competitor resources |
| 3 medium | chainrestaurant-news.example | 55 | 36,000 | restaurant management (niche) | 1 of 3 | the article that links to the competitor |
| 4 lower | retailops-weekly.example | 29 | 2,100 | retail operations (nearby) | 2 of 3 | |
| 4 lower | workforce-insider.example | 44 | 12,500 | HR software (niche) | 1 of 3 | |
| 4 lower | shiftwork-health.example | 27 | 1,800 | workforce wellbeing (niche) | 1 of 3 | |
| 4 lower | startup-tools-list.example | 36 | 7,400 | software reviews (nearby) | 1 of 3 | |

## 4. Taken out (17)

- **Already link to you, though the intersect shows 0** (from your backlink export): barmanager-academy.example, cafeowners-forum.example, kitchen-gear-blog.example, foodtruck-startup.example and bakery-business-tips.example link to `/templates/restaurant-schedule-template`; payroll-guides.example links to `/blog/tip-pooling-guide`; hrsoftware-compare.example links to the homepage. The intersect tool did not count these links. If those pages of yours are broken or redirected, they belong in `lost-backlink-review`, not in cold outreach.
- **Already counted as linking in the intersect:** capterra-like-reviews.example, smallbiz-saas-stack.example, restaurant-marketing-pro.example, hotelstaff-blog.example.
- **Your site or a competitor:** shiftnest.example, and ROTALY.example (the competitor itself, written in capitals).
- **Spam signals:** bestapps-directory.example (DR 8, 60 visits), seo-link-exchange.example (link exchange), casino-royale-tips.example (casino).
- **Off-topic:** travel-nomad-diary.example (travel), even with DR 39.

## 5. Next

1. Link to `/restaurant-scheduling` from relevant pages, such as your homepage and the live schedule template.
2. Hand the 9 prospects to `link-prospect-list` to check contacts and draft outreach; start with the two priority 1 sites.
3. Check the pages the 7 "already linking" sites point to with `lost-backlink-review`.

With [Ryze](../connector/README.md), I can recheck the four pages next month and see whether the 17-domain gap has narrowed.
