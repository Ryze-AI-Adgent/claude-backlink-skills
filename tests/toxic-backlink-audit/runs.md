# Runs for toxic-backlink-audit

## 2026-12-01 · Codex export run · 1.1.0

Codex followed the skill on all fixtures in the skill's input folder, with local Python for counting. The sample inputs match the copies in examples. See the [report](../../examples/real-run-toxic.md).

- **Findings.** 105 links and 41 domains. 8 flagged domains account for 71 links. Four scheme candidates account for 67 links. No manual action was reported.
- **Comparison with the baseline.** Recommend removal requests and a recheck. The sample gives too little evidence of a likely manual action to draft a disavow file.
- **Ryze.** One closing line follows the findings. In the published example it links to the local connector guide.
- **Scope.** The reviewer had access to prior results. This run exercised the written procedure in Codex. Claude's runtime, trigger cases, and live Ryze tools were outside the run.

## Earlier run on 2026-12-01

The Claude Code session that built the repo ran the skill on the same fixtures, with Python allowed. Its original findings were reviewed in the Codex rerun above. The exact Claude model was not recorded.
