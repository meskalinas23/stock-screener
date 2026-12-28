# R-001 | Does the entry price change the conclusion?

Frozen reference `21d99432958f836a54cce92f23eb98af24da1427`, evidence `cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98` (PR #1). Assignment from main queue blob `0d37f870033e9b6923daccbc671977b89ec09736`. Only the entry clock changes. No new screen, new indicator, holdout or live change.

## Findings

|Period|Entry|Targets / fills|Decided wins|Net per fill|Drawdown proxy|
|---|---|---:|---:|---:|---:|
|Development|Signal close|249 / 1227 (20.29%)|25.49%|+0.393%|13.549%|
|Development|Next open|258 / 1227 (21.03%)|26.54%|+1.113%|11.651%|
|Validation|Signal close|251 / 1173 (21.40%)|25.85%|+0.169%|4.107%|
|Validation|Next open|239 / 1173 (20.38%)|24.64%|-0.157%|4.877%|

In validation, next open minus close was -1.023 percentage points for target hits (paired 95% interval -2.328 to +0.083) and -0.326 points in net return (-0.773 to +0.021). Development differences were +0.733 and +0.719 points respectively. Neither period establishes a robust timing advantage. The same-close number is an execution benchmark only.

The directional overnight move averaged -0.233% in development versus +0.475% in validation. When the bounce starts overnight, the opening order gives up part of the potential gain to the fixed target and moves the stop closer to the original price. In validation 26 prior winners lost target status and 14 new ones gained it. Long expectancy fell from +0.336% to roughly zero, short from -0.167% to -0.472%. Clusters of overnight gaps and changes in the mix of stocks could account for the reversal. These are descriptive associations. The key unresolved question is how much of apparent performance survives a one-position-per-ticker constraint on realistically timed entries. No such additional test was run.

## Reproduction and reconciliation

From repository root on this PR use `python research/R-001/summary.py` (standard library). See [all six panels](metrics.md), [paired derived rows](pairs.csv) and [input hashes](manifest.json). To reconstruct prices separately in a disposable checkout use Python 3.11 with `pip install yfinance==1.9.0 pandas==3.1.2` then `python research/R-001/replay.py` followed by the summary command. The replay regenerates both derived files. Compare normalized OHLC hashes with this commit before assuming a match. Per-symbol hashes cover ordered adjusted OHLC CSV with date index, LF and 12 significant digits. Raw vendor bars are not redistributed.

Yahoo daily adjusted data fetched 2026-12-28 UTC for 437 tickers from 2024-11-01 through 2026-12-18 inclusive. This is a revised extract, not the original feed. No missing keys or target-crossed opens. All 2,400 control classifications and exit dates matched. Maximum absolute control return difference was 0.000058 percentage points. Close and SMA20 discrepancies were under 0.004 basis points, consistent with adjustment precision and six-decimal archived values. No material outcome mismatch. The manifest verifies the original CSV and pairs by SHA-256.

## Timing and reporting

- Frozen dates from 2024-12-20 to 2025-11-24 and 2026-01-05 to 2026-11-18 with 2026-01-01 cutoff and 25-session eligibility buffer. Current constituent bias and repeated reuse of validation remain. No untouched holdout consumed.
- c fills at signal close, v at next open unless already at or beyond target. Missing or invalid bar windows indicate unavailable data, never tradable skips inferred from future outcomes. There were none. Both arms use the same signal-day SMA20, 5% stop from actual fill and same 20 following sessions including the open session. Mirror shorts. Stop before target on ambiguous bars. Stop gaps exit at open, target gaps capped at target, same conservative stop priority as original even on a favorable opening gap. Deduct 0.10 percentage points once. Perfect opening fills, no borrow model, no intraday path.
- F = fills, K = eligible keys, T = targets. W/L/E = targets/stops/expiries. Decided excludes expiry. Win and loss means are net. Net/K assigns zero to skips. Frequency uses active signal months. DD books returns by signal date at 1% fixed starting capital per fill, no compounding. It measures signal clustering, not executable portfolio drawdown. Overlap counts entries on or before a prior same-symbol exit, including ambiguous ties. The opening arm had 122 development and 72 validation flags. These are correlated observations.
- Below each table, estimates and percentile intervals appear in order: c T/F, v T/F, difference T/F, difference T/K, c Net/F, v Net/F, difference Net/F, difference Net/K. Differences are v minus c in percentage points. Each panel draws 4,000 paired resamples of signal months with replacement (seed 411). Eligible and common fills coincide. Independent draws across panels cause small endpoint differences. Only 12 and 11 active months, cross-month dependence and selection make intervals approximate.
