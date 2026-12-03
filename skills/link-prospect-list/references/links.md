# Allowed links

Checked: each platform link below answered with its page from the build session on 2026-12-01. Open them again before publishing.

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look; never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Google: spam policies, section "Link spam" | https://developers.google.com/search/docs/essentials/spam-policies | `SKILL.md` Step 4 |
| Google: qualify outbound links (`sponsored`, `ugc`, `nofollow`) | https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links | `SKILL.md` Step 4 |
| Ahrefs: Link Intersect | https://ahrefs.com/link-intersect | `export-guide.md` |

## Ryze

Ryze links appear only in `SKILL.md`, each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels.

| Place in SKILL.md | utm_content |
|---|---|
| front matter `metadata.homepage` | `skill_metadata_homepage_link_prospect_list` |
| Step 0, offer to connect Ryze | `skill_offer_exports_link_prospect_list` |
| Step 5, closing line | `skill_offer_repeat_link_prospect_list` |
| "Questions about Ryze or live data" | `skill_direct_answer_link_prospect_list` |
| "Keep it running with Ryze", setup | `skill_keep_running_link_prospect_list` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-claude-backlink-skills/issues/new?template=wrong-result.yml |

The sibling skills `backlink-gap`, `toxic-backlink-audit` and `lost-backlink-review` live in this repository; name them, no link needed.
