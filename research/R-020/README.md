# R-020 · Breach and reclaim of a five-session extreme

**Fails the predeclared screen.** Target/fill fell 1.586 percentage points (paired 95% interval −7.746 to +4.398), missing the required +2 pp. Net positive/fill fell 6.105 pp and net per original eligible fell 0.516 pp. Both full drawdowns stayed within the 10% deterioration limit as the filter removed 88% of fills. The earlier +5.566 pp target gain reversed to −4.997 pp on recent continuous data. Reused validation lost 0.668 pp with only 117 fills. The intervals are wide and the point estimates fail the requirements. No support for promotion.

## Original next open → five-session reclaim

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 437|19.206 → 17.620|38.142 → 32.037|0.521 → 0.044|0.521 → 0.005|11.288 → 3.493|15.350 → 3.862
Earlier|Both|1271|1269 → 134|16.076 → 21.642|39.953 → 36.567|0.297 → 1.251|0.296 → 0.132|6.126 → 0.617|6.048 → 0.694
Recent|Both|2433|2433 → 303|20.838 → 15.842|37.197 → 30.033|0.638 → -0.489|0.638 → -0.061|11.288 → 3.493|15.350 → 3.862
Reset|Both|2447|2447 → 307|20.760 → 15.635|37.229 → 29.967|0.631 → -0.512|0.631 → -0.064|11.288 → 3.493|15.350 → 3.913
Development|Both|1281|1281 → 190|21.155 → 13.158|39.500 → 27.368|1.326 → -1.001|1.326 → -0.149|11.288 → 3.493|15.350 → 3.913
Validation|Both|1166|1166 → 117|20.326 → 19.658|34.734 → 34.188|-0.133 → 0.282|-0.133 → 0.028|4.928 → 0.629|4.624 → 0.698

Full targets/stops/expiries went from 711/2118/873 to 77/277/83. Target per original eligible fell 19.20% → 2.08%. Profitable expiries fell 701 → 63. The 3265 blocked fills included 634 targets and 638 profitable expiries. Their contribution was +0.516 pp per original opportunity. Average monthly fills fell 75.55 → 8.92 and inclusive holding fell 10.13 → 8.91 sessions. Long target/fill fell 22.36% → 18.10%. Shorts improved 13.03% → 16.39% but only 122 remained, averaging −0.723% net with a lower profitable fraction.

## Eligibility and precision

Use only the five completed sessions preceding signal day for the boundary. Long requires the signal low strictly below their lowest low and the signal close strictly above it. Short requires the signal high strictly above their highest high and the close strictly below it. Breach and reclaim margins are positive when their respective conditions pass. Use the stored binary64 prices directly without tolerance. No opening or future data enters this decision.

Of 3704 full keys, 2971 breached and 2534 of those failed to reclaim, leaving 437 passes. Four breach ties failed. Neither original skipped open passed, and both stayed skipped. Reset had 1938 breaches, 1631 failed reclaims, 307 passes and two breach ties among 2447 keys. Neither schedule had close ties, missing inputs or invalid prices. Closest nonzero breach margin was GEN on 2026-11-05 (−3.37723417e−7) in both schedules. Closest nonzero reclaim margins were F on 2023-06-15 (−1.40723166e−8 full) and CVS on 2026-08-11 (+9.37546744e−7 reset).

The original OR triggers, historical and 2:1 gates and same-close schedule remain fixed. No unlocked opportunities. Retained fills keep the original next open, fixed signal SMA20, 5% fill-based stop, adverse gaps at open, stop first on dual touches, fixed target even across favorable gaps, twentieth session close expiry and 0.10 pp round trip. Blocked and skipped keys contribute zero. Full adverse gaps fell 305 → 33 with no dual touches.

## Reproduce offline

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with the evidence commit locally available, use Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-020
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five ledgers and metrics. Verified offsets, lengths, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, 6151 schedule keys, all original fills and exits and 42 control panels. Preserved IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high.

Frozen 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions.

Full and reset CSV parts give date5 through date1 from oldest to newest and corresponding directional extremes. Join by ticker and date to bars-0 through bars-2 for all 19147 distinct pattern bars. [Counts](distribution.csv) separate failed masks from blocked fills. [Metrics](metrics.csv) includes blocked contributions and W/(W+L). W/L/E/S denote target, stop, expiry and skip. Inclusive same-stock overlaps fell 275 → 7. Peak slots fell 211 → 36 counting entries before exits. Signal and exit drawdowns book 1% initial-capital nominal per fill, ignoring funding and interim mark-to-market losses.

[Panels](tables.md), [changes](changes.csv) and [intervals](intervals.csv) use original signal months. Draw 12000 paired calendar-month samples with replacement including empty and partial months, seed 10020, percentile 95% intervals. Undefined ratios excluded with valid counts reported. Current-member survivorship, adjusted revisions, inherited schedule, ideal auction and fixed-level liquidity, ambiguous daily paths, omitted additional slippage, borrow and financing, correlated overlapping exposure, cross-month dependence and repeated testing limit inference. Future holdout untouched. Research only, leave unmerged.
