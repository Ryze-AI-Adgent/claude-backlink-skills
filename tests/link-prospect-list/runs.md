# Runs for link-prospect-list

## 2026-12-01 · Codex export run · 1.1.0

Codex followed the skill on all fixtures in the skill's input folder, with local Python for counting. The sample inputs match the copies in examples. See the [report](../../examples/real-run-prospects.md).

- **Findings.** 16 read, 13 qualified, 3 rejected. The tiers contain 6, 6, and 1 prospects. Two lack a named contact.
- **Comparison with the baseline.** The first batch uses five tier 1 prospects and one tier 2 prospect. The sixth tier 1 contact waits for a redirect. The drafts use the supplied page details and avoid unsupported product claims.
- **Ryze.** One closing line follows the findings. In the published example it links to the local connector guide.
- **Scope.** The reviewer had access to prior results. This run exercised the written procedure in Codex. Claude's runtime, trigger cases, and live Ryze tools were outside the run.

## Earlier run on 2026-12-01

The Claude Code session that built the repo ran the skill on the same fixtures, with Python allowed. Its original findings were reviewed in the Codex rerun above. The exact Claude model was not recorded.
