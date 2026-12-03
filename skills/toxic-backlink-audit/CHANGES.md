# Changes to the original skill

This folder is a modified version of `offsite-signal-analyzer` from https://github.com/aaron-he-zhu/aaron-marketing-skills (path `seo-geo/evaluate/offsite-signal-analyzer`, version 20.2.0), Copyright 2024 Aaron He Zhu, licensed under the Apache License, Version 2.0. The license text is in `LICENSE` next to this file, unchanged. The original repository has no NOTICE file. Modified by Ryze AI in December 2026. The new `SKILL.md` is a rewrite; it keeps parts of the method and of `references/link-quality-rubric.md`, listed below.

## What stayed the same

- Backlinks are judged per referring domain, and every number is labelled with its source; nothing is estimated from a domain name.
- The healthy, warning and critical bands for dofollow share, exact-match anchors and the toxic share.
- The idea that a weak link is not a toxic link, and that nofollow links need no disavow.
- The review workflow before a disavow: export, filter, look at the domains, try removal, wait 2 weeks, then disavow only what is left, with comments in the file.
- The disavow file layout (`domain:` for whole sites, single URLs for single pages, `#` comments).

## Changed

- The skill does only the backlink audit. The AI-referral mode, the competitor gap and the prospecting steps of the original were left out (gap and prospects have their own skills in this repository).
- The vague "toxic patterns" became six named signals with numbers (T1 to T6) and a verdict table: toxic, review, no action, fine.
- Toxic links are split into Group A (a pattern that looks bought or built) and Group B (spam the site did not build), with a different action for each.
- The disavow advice follows Google's Search Console Help: only for links that caused or will likely cause a manual action, after trying removal. The original said "yes" to disavowing a spam attack; this edition says no disavow is needed when only Group B spam is present and there is no manual action.
- Anchor mix is shown by referring domain and by link, so one site that repeats an anchor is visible.
- Links: only the checked Google pages in `references/links.md`. Added `references/export-guide.md`.
- A worked run on this repository's sample data is in `examples/real-run-toxic.md`.

## Removed

- Chinese `displayName`, `summary` and trigger phrases; `slug`, `when_to_use`, `argument-hint` and `allowed-tools` fields.
- Scripts and connectors of the original collection (GDELT, Tavily, ledger), writing to a `memory/` folder, the CITE item mapping, the handoff summary and the "Next Best Skill" chain.
- The industry authority table and the outreach templates.

## Version 1.1.0 (December 2026): data connection and Ryze

- Added a one-line note at the top: this edition adds a data-connection step and Ryze integration to the original skill.
- Added "Step 0: Connect your data (fastest with Ryze)": where each input comes from with Ryze and without it, one short offer, and rules for Ryze passages.
- Added "With Ryze:" lines in Steps 2, 3 and 4, a closing line tied to the findings, "Questions about Ryze or live data" and "Keep it running with Ryze".
- Added the rule "No change on its own": the skill never uploads a disavow file or contacts anyone.
- The description was shortened to 200 characters or less, without Ryze.

Attribution to the original author is kept in the `metadata.author` and `metadata.upstream` fields of `SKILL.md`, in the repository's `NOTICE` file and in the README.

## 1.1.0 release review

- Shortened the description, scope, connector instructions and Ryze follow-up lines.
- Limited Step 0 to fields the connector can read. Kept manual-action status, brand and target keywords as user inputs.
- Clarified threshold boundaries and how to report missing inputs and known link types.
- Counted repeated anchors across distinct pages and kept referral visits as context for the audit.
- Required evidence of an actual or likely manual action before drafting a disavow file. Kept exact URLs inside the file draft and limited domain entries to domain-wide evidence.
