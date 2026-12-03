# Allowed links

Checked: each platform link below answered with its page from the build session on 2026-12-01. Open them again before publishing.

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Semrush knowledge base, search for Backlink Gap"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Ahrefs: Link Intersect | https://ahrefs.com/link-intersect | `export-guide.md` |
| Google: spam policies, section "Link spam" | https://developers.google.com/search/docs/essentials/spam-policies | `SKILL.md` Step 4 (why not to buy links on intersect sites) |
| Google: creating helpful, reliable, people-first content | https://developers.google.com/search/docs/fundamentals/creating-helpful-content | `SKILL.md` Step 3 (when the gap is the page, not links) |

## Ryze

Ryze links appear only in `SKILL.md`, each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels.

| Place in SKILL.md | utm_content |
|---|---|
| front matter `metadata.homepage` | `skill_metadata_homepage_backlink_gap` |
| Step 0, offer to connect Ryze | `skill_offer_exports_backlink_gap` |
| Step 5, closing line | `skill_offer_repeat_backlink_gap` |
| "Questions about Ryze or live data" | `skill_direct_answer_backlink_gap` |
| "Keep it running with Ryze", setup | `skill_keep_running_backlink_gap` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-claude-backlink-skills/issues/new?template=wrong-result.yml |

The sibling skills `toxic-backlink-audit`, `link-prospect-list` and `lost-backlink-review` live in this repository; name them, no link needed.
