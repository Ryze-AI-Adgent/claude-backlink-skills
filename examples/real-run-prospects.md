# Sample run: link-prospect-list

Codex followed [the skill](../skills/link-prospect-list/SKILL.md) on the sample exports in [data](README.md) using [the test prompt](../tests/link-prospect-list/prompt.md). See the [run log](../tests/link-prospect-list/runs.md).

# Link prospect list: shiftnest.example, target page /restaurant-scheduling

## 1. Summary

16 prospects read: **13 qualified, 3 rejected**. Six are tier 1, but one requires a redirect first. Start with the five remaining tier 1 contacts and Dana Ortiz from tier 2. Two qualified prospects lack a named contact.

## 2. Qualified list

| Tier | Domain | Tactic | Why it fits | Contact |
|---|---|---|---|---|
| 1 | hospitalitytech-review.example | unlinked mention: ask for the link | mentions ShiftNest; best-of list cited by AI for your prompt; links to 3 competitors; DR 52 | Sam Lee (reviews editor) |
| 1 | smallbizplaybook.example | unlinked mention | mentions ShiftNest in "Hiring your first staff"; 2 competitors; DR 61 | Priya Nair (managing editor) |
| 1 | posintegrations.example | partner page listing | POS partner directory, restaurant technology; 2 competitors listed | Partner team (Ravi Shah) |
| 1 | barmanager-academy.example | their link points to a broken page of yours | links to `/templates/restaurant-schedule-template`; add the redirect first (`lost-backlink-review`), then ask them to update the URL | Mia Rossi (course lead) |
| 1 | chainrestaurant-news.example | unlinked mention | mentions ShiftNest in the labour-costs article; DR 55 | Jordan Hale (reporter) |
| 1 | shiftwork-health.example | unlinked mention | mentions ShiftNest on "Sleep and shift work"; DR 27 | Dr. Ellis Park (author) |
| 2 | restaurantowner-hub.example | ask to be reviewed for the list | best-of list cited by AI; 3 competitors on it; DR 58 | Dana Ortiz (editor) |
| 2 | hrsoftware-compare.example | ask to be reviewed for the list | comparison page cited by AI; 2 competitors | Alex Kim (editor) |
| 2 | payroll-guides.example | resource page: suggest the tip pooling guide | payroll resources, 3 competitors | Tom Becker (owner) |
| 2 | labor-law-updates.example | broken link replacement | a dead link on "Tip pooling rules by state"; offer your tip pooling guide | Chris Novak (editor) |
| 2 | cafeowners-forum.example | resource page: suggest the schedule template | community wiki of tools for cafe owners | no named person: find the page owner first |
| 2 | foodtruck-startup.example | resource page: suggest the schedule template | launch checklist, 650 visits a month | Nora Diaz (founder) |
| 3 | workforce-insider.example | guest article for an editorial site | HR software site with an editorial "write for us" page | no named person: find the page owner first |

## 3. Rejected

- topstartupblog.example: links out to casino, loans or pills; "write for us" on any topic; 90 visits a month.
- seo-link-exchange.example: links out to casino, loans or pills; a link exchange; 30 visits a month.
- travel-nomad-diary.example: off-topic (travel), although DR 39.

## 4. Outreach drafts (draft: you send)

**Unlinked mention** (hospitalitytech-review, smallbizplaybook, chainrestaurant-news, shiftwork-health):

> Subject: Thanks for mentioning ShiftNest
>
> Hi [name], thank you for including ShiftNest in "[page title]". Readers who want to try it would land on the right page if the name linked to shiftnest.example/restaurant-scheduling. Would you be open to adding the link?

**Partner page** (posintegrations):

> Hi Ravi, I saw your scheduling partners page. Would you consider ShiftNest for the list if we can show it works with your POS? I can share integration details for your review.

**Best-of review** (restaurantowner-hub):

> Hi Dana, I saw your guide to restaurant scheduling software. Would you consider reviewing ShiftNest for it? I can show you the scheduling features your roundup covers.

**Hold for later** (barmanager-academy, after the redirect is live):

> Hi Mia, your "Free bar management templates" page links to our old schedule template address. It now lives at shiftnest.example/templates/restaurant-schedule. Could you update the link so your readers reach it directly?

Rule on bought links, said once: if a site asks for money for a followed link, Google's spam policy counts that as link spam; a sponsored placement is fine with `rel="sponsored"` or `rel="nofollow"`. The choice is yours.

## 5. Tracker columns

domain, page, tactic, contact, date sent, reply, link live (yes/no), target page.

With [Ryze](../connector/README.md), I can check which of the six first-batch sites have added links.
