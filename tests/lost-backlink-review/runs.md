# Runs for lost-backlink-review

## 2026-12-01 · Codex export run · 1.1.0

Codex followed the skill on all fixtures in the skill's input folder, with local Python for counting. The sample inputs match the copies in examples. See the [report](../../examples/real-run-lost.md).

- **Findings.** 10 losses: 3 high, 2 medium, 1 to recheck, 2 low, and 2 to ignore. Three linked pages need a fix. Their export lists 14 distinct referring domains, 12 dofollow.
- **Comparison with the baseline.** Three link removals are ready for a restoration request. One 404 and one canonical case need a page check first. A crawl error stays on the recheck list.
- **Ryze.** One closing line follows the findings. In the published example it links to the local connector guide.
- **Scope.** The reviewer had access to prior results. This run exercised the written procedure in Codex. Claude's runtime, trigger cases, and live Ryze tools were outside the run.

## Earlier run on 2026-12-01

The Claude Code session that built the repo ran the skill on the same fixtures, with Python allowed. Its original findings were reviewed in the Codex rerun above. The exact Claude model was not recorded.
