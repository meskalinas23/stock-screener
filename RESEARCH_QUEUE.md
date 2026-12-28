# Research queue

Only ChatGPT (research director) assigns experiments here. Codex reads this file from main and handles exactly one task at a time. After reporting a result PR it waits for a new task ID.

## Active assignment — R-001
Status: READY
Type: single-factor execution correction / sensitivity test
Comparison baseline ref: `21d99432958f836a54cce92f23eb98af24da1427` (original signal-close entry, 5% stop, frozen signal-day SMA20 target). R-000 evidence `cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98`, [PR #1](https://github.com/meskalinas23/stock-screener/pull/1). No other candidate.

### Hypothesis
The apparent baseline edge may depend on assuming a fill at the same closing price used to generate the signal. Test whether entering at the first next-session open improves or deteriorates target-before-stop probability and net expectancy. The only changed factor is entry timing; this is not a new indicator or a live-rule change.

### Requirements
- Use the original frozen 2,400 R-000 matched ticker/date/direction keys and existing development/validation partition; do not reselect the cohort by outcomes or use later signals. Use free daily data only; cap data to already examined historical dates (through 2026-12-18), with no new final-holdout data. Raw snapshots were missing: document source, adjustment, retrieval/as-of dates, missing coverage and deterministic input manifest/hashes; archive reproducible derived rows and lawful inputs, or report a documented blocker. Do not silently treat today's revised data as the original snapshot.
- Recompute BOTH signal-close control and next-session-open variant on the exact same data and matched eligible keys. Compare control against the frozen R-000 control and explicitly reconcile discrepancies before interpreting a delta; keep the original listed signals fixed (no re-screening). Keep signal-day fixed SMA20 target, 5% stop from actual entry fill, same 20 post-signal sessions including next-open entry session, 0.10% round-trip cost, long/short mirror, identical conservative stop/target ordering and stop-gap convention. Never use future data for entry eligibility. Next-open order can be placed only after signal close; skip an open already at/beyond target or missing/nonpositive prices, disclose the skip and count it in eligible denominator; evaluate stop/target on entry-session bars after the open, conservative stop-first if both touch and ordering unknown. For control and variant document target-gap assumptions and keep them identical where applicable. Do not infer intraday path. Preserve same sample for paired comparisons, report both common fills and all eligible including skips; flag per-ticker overlap rather than counting overlapping fills as independent.
- Primary metric target touches / all filled trades (expiries included); also target touches / eligible, decided win separately, net expectancy per fill and per eligible with skipped returns zero, fill rate, W/L/E, mean win/loss, drawdown proxy (not true portfolio risk), frequency and long/short by split. Paired month/block bootstrap differences with uncertainty, not just two marginal confidence intervals; preserve small sample/correlation caveats. No independent validation claim from already-used 2026 period; final untouched data remains reserved.
- Explain why the variant worked/failed, what may be accidental or confounded, what market conditions matter, and the most informative next research question (no additional experiment in this task). Keep experiment code/artifacts isolated on research/R-001. No live changes, no merges, no paid tools.

### Completion
Report control and variant with exact refs and runnable code, reproducible data manifest, paired result rows and tables, tested hypotheses/limitations, and any blockers in an open non-draft PR titled "Research result: R-001" from research/R-001. Do not promote either variant; ChatGPT reviews before assigning R-002. If data are insufficient to reconcile the control, report the precise deficiency rather than inventing results.

## Completed queue history
- R-000 baseline audit — [PR #1](https://github.com/meskalinas23/stock-screener/pull/1), evidence `cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98`, decision INCONCLUSIVE for promotion; original candidate retained. One reviewed cycle completed.
