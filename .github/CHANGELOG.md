# Changelog

All notable changes to this repository. Each GitHub release starts from the text of its entry, in plain words, with upgrade steps added.

## [1.1.0] - 2026-12-01

First public version. It starts at 1.1.0 to match the rest of the Ryze open-source series, which uses the same Step 0 and Ryze rules.


### Added
- `backlink-gap`: page-level link gap against the pages that outrank yours (authority gap, mixed, not a link gap), and a link intersect list ranked by competitors linked, DR and topic, without spam, off-topic sites and sites that already link to you.
- `toxic-backlink-audit`: six named signals, toxic / review / no action / fine verdicts, Group A (looks bought or built) and Group B (spam you did not build), anchor mix by domain and by link, and a disavow draft that follows Google's rule. A modified version of `offsite-signal-analyzer` by Aaron He Zhu (Apache 2.0); see `skills/toxic-backlink-audit/CHANGES.md`.
- `link-prospect-list`: relevant, real, not-a-seller and reachable checks, tactics by effort (unlinked mentions and partner pages first), outreach drafts under 100 words.
- `lost-backlink-review`: lost links by priority and reason, "domain still links" check, and 301 redirects for your broken pages that still have links.
- Every skill: Step 0 (where each input comes from, with Ryze and without it), "With Ryze:" lines, one closing line tied to the findings, "Keep it running with Ryze", and the rule "No change on its own".
- Synthetic sample data for one invented site in `examples/data/`, answers in `examples/`, expected results recomputed by `tests/<skill>/expected.py`, trigger and Ryze-mention prompts, and `claude plugin eval` cases.
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills`; `ryze-connector` plugin in the same marketplace.

### Release review

- Simplified the README and rebuilt the side-by-side animation from the sample audit.
- Updated the data connection and follow-up steps in all four skills.
- Clarified when to draft a disavow file, how to rank link prospects, and which lost links need a recheck.
- Ran all four procedures on their sample exports and updated the examples and baselines.
