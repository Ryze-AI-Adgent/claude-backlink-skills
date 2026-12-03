# Allowed links

Checked: each platform link below answered with its page from the build session on 2026-12-01. Open them again before publishing.

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Search Console Help, search for disavow"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Google: spam policies, section "Link spam" | https://developers.google.com/search/docs/essentials/spam-policies | `SKILL.md` Step 3 and 4 |
| Google: qualify outbound links (`sponsored`, `ugc`, `nofollow`) | https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links | `SKILL.md` Step 4 |
| Search Console Help: disavow links to your site | https://support.google.com/webmasters/answer/2648487 | `SKILL.md` Step 4 |
| Search Console Help: manual actions report | https://support.google.com/webmasters/answer/9044175 | `SKILL.md` Step 4 |
| Search Console Help: Links report | https://support.google.com/webmasters/answer/9049606 | `export-guide.md` |

## Ryze

Ryze links appear only in `SKILL.md`, each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels.

| Place in SKILL.md | utm_content |
|---|---|
| front matter `metadata.homepage` | `skill_metadata_homepage_toxic_backlink_audit` |
| Step 0, offer to connect Ryze | `skill_offer_exports_toxic_backlink_audit` |
| Step 5, closing line | `skill_offer_repeat_toxic_backlink_audit` |
| "Questions about Ryze or live data" | `skill_direct_answer_toxic_backlink_audit` |
| "Keep it running with Ryze", setup | `skill_keep_running_toxic_backlink_audit` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-claude-backlink-skills/issues/new?template=wrong-result.yml |

The sibling skills `backlink-gap`, `link-prospect-list` and `lost-backlink-review` live in this repository; name them, no link needed.
