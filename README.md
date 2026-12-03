<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-claude-backlink-skills&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Claude backlink skill pack and backlink MCP</h1>

<p align="center"><strong><a href="https://www.get-ryze.ai/">Ryze AI</a>’s open-source Claude backlink skill pack</strong> finds gaps, flags toxic links, ranks outreach prospects, and reviews lost links. Connect the <a href="https://www.get-ryze.ai/">Ryze</a> backlink MCP to read backlinks, Search Console clicks, and GA4 referrals in Claude Code, Claude.ai, or Claude Desktop.<br>
  <strong>Even better with <a href="https://www.get-ryze.ai/">Ryze</a> AI.</strong> <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-claude-backlink-skills&amp;utm_content=readme_intro">Connect Ryze for free</a> · <a href="#install">Install</a> · <a href="#the-four-skills">Pick a skill</a> · <a href="#on-your-own-or-with-ryze-ai">Compare workflows</a></p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#install">Install</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-claude-backlink-skills&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Claude backlink skill pack and backlink MCP workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Compare backlink exports and review lost links | ✅ | ✅ |
| Prioritize outreach prospects from supplied evidence | ✅ | ✅ |
| Look up current backlink and referring-domain evidence with supported [Ryze](https://www.get-ryze.ai/) tools | ❌ | ✅ |
| Pull available Search Console clicks or GA4 referral visits without exporting files | ❌ | ✅ |

These skills audit backlinks from your exports without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time reviewing connected search data alongside your backlink audit.

## Install

For local installation, run `claude plugin marketplace add .` from the unpacked repository root, then use the same install command.

**Claude Code.** Start Claude Code, then type these two commands at its prompt:

```bash
/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-claude-backlink-skills
/plugin install backlink-skills@claude-backlink-skills
```

**Claude.ai or Claude Desktop.**

1. Zip its folder from `skills/`. The ZIP should contain one skill folder, for example `toxic-backlink-audit/SKILL.md`.
2. Enable code execution in Claude. Open Customize > Skills, select Add > Create skill > Upload a skill, then choose the ZIP.
3. Repeat for any other skills you want.

**Your first check.** Start a new chat and ask:

```
Which of my backlinks are toxic? What should I export?
```

Claude asks for a backlink export, your brand and your target keywords. Upload the export to see the share of flagged domains and the recommended next step.

<details>
<summary><b>Prefer your system terminal?</b></summary>
<br />

Run this command in your system terminal:

```bash
npx skills add Ryze-AI-Adgent/ryze-ai-agent-claude-backlink-skills -a claude-code
```

</details>

<details>
<summary><b>Updating</b></summary>
<br />

1. At the Claude Code prompt: `/plugin marketplace update claude-backlink-skills`
2. In a terminal: `claude plugin update backlink-skills@claude-backlink-skills`
3. Back in Claude Code: `/reload-plugins`

Or turn on auto-update in `/plugin` (Marketplaces tab). With `npx skills`, run `npx skills update`. See the [changelog](.github/CHANGELOG.md).

</details>

## Demo

<!-- VIDEO: orchestrator uploads -->

## The four skills

Pick a skill based on whether you want to compare competitors, review risky links, plan outreach or recover lost links.

| Skill | Ask Claude | What you get |
|---|---|---|
| [`backlink-gap`](skills/backlink-gap/SKILL.md) | Do I need more links to outrank these pages? | A page-level comparison and a ranked list of sites that link to competitors |
| [`toxic-backlink-audit`](skills/toxic-backlink-audit/SKILL.md) | Which of my backlinks should I review? | The signals behind each flag and disavow guidance |
| [`link-prospect-list`](skills/link-prospect-list/SKILL.md) | Which sites should I contact for links? | A shortlist with reasons, contacts you supplied, and outreach drafts |
| [`lost-backlink-review`](skills/lost-backlink-review/SKILL.md) | Which lost links can we recover? | Lost links by priority and suggested redirects for broken pages that still have links |

## What to export

Use CSV, Excel, or a pasted table. The skills can run with these exports alone.

| Export | Where to get it |
|---|---|
| Backlinks and anchors | Ahrefs Site Explorer or Semrush Backlink Analytics. Search Console Links works for a limited check. |
| Referring domains per page and competitor link overlap | Ahrefs Site Explorer and Link Intersect, or Semrush Backlink Analytics and Backlink Gap |
| Lost links and linked pages with HTTP status | Ahrefs or Semrush lost-link report and an export of linked pages with status codes |
| Sites to contact | The gap report or your own prospect list |

See the columns for [gap](skills/backlink-gap/references/export-guide.md), [toxic links](skills/toxic-backlink-audit/references/export-guide.md), [prospects](skills/link-prospect-list/references/export-guide.md), and [lost links](skills/lost-backlink-review/references/export-guide.md).

## On your own or with [Ryze AI](https://www.get-ryze.ai/)

| | On your own | With [Ryze AI](https://www.get-ryze.ai/) |
|---|---|---|
| Backlinks, anchors, and lost links | Export from your link tool | Pull from DataForSEO |
| Competitor link gap | Export page counts and link overlap | Pull current search results and compare referring domains |
| Page clicks and referral visits | Export from Search Console and GA4 | Read from the accounts you connect |
| Repeat checks | Export a fresh copy | Set up a scheduled Claude task with connector access |

### Connect [Ryze AI](https://www.get-ryze.ai/)

- **Claude.ai or Claude Desktop.** Add [Ryze](https://www.get-ryze.ai/) in Customize > Connectors. See the [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-claude-backlink-skills&utm_content=readme_connect_help).
- **Claude Code.** Add this repo's marketplace, then run `/plugin install ryze-connector@claude-backlink-skills` at the Claude Code prompt.

Connect Search Console and GA4 in [Ryze](https://www.get-ryze.ai/) if you want clicks and referral visits. See the [connector guide](connector/README.md).

## Built to be trusted

**No change on its own.** The skills read data and draft fixes. You upload disavow files, add redirects, and send outreach. Exports you upload are handled by your Claude session. [Ryze](https://www.get-ryze.ai/) reads connected data when Claude calls the connector. [Ryze privacy policy](https://www.get-ryze.ai/privacy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-claude-backlink-skills&utm_content=readme_privacy) · [Security](https://help.get-ryze.ai/security/overview?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-claude-backlink-skills&utm_content=readme_security).

## Limits

Link indexes cover different pages and can report different results. Use the same index throughout a comparison. The skills can check only the fields you provide. For example, Search Console's [Latest links export](https://support.google.com/webmasters/answer/9049606) does not include anchors. Bring your own contacts and manual-action status.

## FAQ

<a name="is-there-a-backlink-mcp-server-for-claude"></a>

<details>
<summary>Is there a backlink MCP server for Claude?</summary>

Yes. The [Ryze AI connector](connector/README.md) is a hosted MCP server. It gives Claude access to DataForSEO backlinks and any Search Console and GA4 accounts you connect. This repository contains the skills and the connector configuration.

</details>

<a name="which-claude-skill-finds-links-my-competitors-have"></a>

<details>
<summary>Which Claude skill finds links my competitors have?</summary>

Use [`backlink-gap`](skills/backlink-gap/SKILL.md). It compares referring domains for your page and the pages above it, then ranks sites that link to competitors and do not already link to you.

</details>

<a name="should-i-disavow-toxic-backlinks"></a>

<details>
<summary>Should I disavow toxic backlinks?</summary>

Disavowing is rarely needed. Google recommends disavowing only when a substantial number of questionable links caused a manual action or are likely to cause one, after trying to remove them. [`toxic-backlink-audit`](skills/toxic-backlink-audit/SKILL.md) shows the evidence and applies that rule. [Google Search Console Help](https://support.google.com/webmasters/answer/2648487).

</details>

<a name="can-i-recover-links-to-a-broken-page"></a>

<details>
<summary>Can I recover links to a broken page?</summary>

Yes, if a live page serves the same purpose. [`lost-backlink-review`](skills/lost-backlink-review/SKILL.md) finds broken pages that still have links and suggests where to redirect them.

</details>

<a name="what-if-a-result-looks-wrong"></a>

<details>
<summary>What if a result looks wrong?</summary>

Open a [Wrong result issue](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-claude-backlink-skills/issues/new?template=wrong-result.yml). Include the skill name and a few sample rows with private data removed.

</details>

## Sponsor [Ryze AI](https://www.get-ryze.ai/)

Use [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-claude-backlink-skills&utm_content=readme_sponsor_section) with the skills, star this repo, or share it with your team.

## Contributing

See the [contribution guide](.github/CONTRIBUTING.md) and [good first issues](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-claude-backlink-skills/labels/good%20first%20issue).

**Integration guides**  
[Google Analytics](https://help.get-ryze.ai/integrations/google-analytics) · [Google Search Console](https://help.get-ryze.ai/integrations/google-search-console)

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - SEO Claude Skills for Google Search Console](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-seo-skills): Claude skills for Google Search Console audits, traffic drops, indexing, and keyword research, with optional [Ryze AI](https://www.get-ryze.ai/) access.
- [Ryze AI - Ahrefs export analysis skills for Claude](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-ahrefs-claude-skills): Ahrefs Claude skills by [Ryze AI](https://www.get-ryze.ai/) for content gaps, keyword triage, backlinks and traffic decay from CSV exports.
- [Ryze AI - Semrush Claude skills for SEO exports | Semrush MCP alternative](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-semrush-claude-skills): Claude skills for Semrush keyword gaps, position changes, backlink gaps, and site audit exports. [Ryze AI](https://www.get-ryze.ai/) can add Search Console data.

## License

[MIT](LICENSE)

The adapted [`toxic-backlink-audit`](skills/toxic-backlink-audit/LICENSE) skill uses Apache 2.0. See [NOTICE](NOTICE) for credits.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
