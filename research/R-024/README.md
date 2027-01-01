# R-024 · Adverse overnight gap followed by an intraday reversal

**Fails the predeclared screen.** Full target/fill fell 4.592 percentage points (paired 95% interval −9.921 to +1.487), missing the required +2 pp. Net-positive/fill fell 8.288 pp. Net per original opportunity fell 0.605 pp [−2.040, +0.554]. Both booked drawdowns stayed within the 10% deterioration limit as fills fell 87%. The earlier target gain of 3.567 pp reversed to −8.941 pp in recent continuous data. Reused validation lost 4.066 pp with only 123 fills. No support for promotion.

## Original next open → reversal required

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 479|19.206 → 14.614|38.142 → 29.854|0.521 → -0.653|0.521 → -0.084|11.288 → 6.112|15.350 → 5.814
Earlier|Both|1271|1269 → 168|16.076 → 19.643|39.953 → 41.071|0.297 → 1.381|0.296 → 0.183|6.126 → 1.079|6.048 → 0.976
Recent|Both|2433|2433 → 311|20.838 → 11.897|37.197 → 23.794|0.638 → -1.752|0.638 → -0.224|11.288 → 6.112|15.350 → 5.814
Reset|Both|2447|2447 → 315|20.760 → 11.746|37.229 → 23.492|0.631 → -1.783|0.631 → -0.230|11.288 → 6.112|15.350 → 5.814
Development|Both|1281|1281 → 192|21.155 → 8.854|39.500 → 20.833|1.326 → -2.246|1.326 → -0.337|11.288 → 4.774|15.350 → 4.999
Validation|Both|1166|1166 → 123|20.326 → 16.260|34.734 → 27.642|-0.133 → -1.061|-0.133 → -0.112|4.928 → 1.449|4.624 → 1.377

Full targets/stops/expiries went from 711/2118/873 to 70/313/96. Target per original eligible fell 19.20% → 1.89%. Profitable expiries fell 701 → 73. The 3223 blocked fills included 641 targets and 628 profitable expiries, contributing +0.605 pp per original eligible. Monthly fills fell 75.55 → 9.78 and inclusive holding fell 10.13 → 8.59 sessions. Long target/fill fell 22.36% → 14.94%. Shorts rose 13.03% → 13.74% but only 131 remained and averaged −0.982% net.

Among losing fills the 95th and 99th percentile magnitudes rose from 6.749% to 6.763% and 12.522% to 13.717% respectively. Worst net improved from −30.24% to −16.64% in a smaller sample. Percentiles use floor((n−1)p) on sorted magnitudes.

## Signal and timing

For longs require the signal open strictly below both prior close and signal close. For shorts require it strictly above both. No full gap recovery required. Compare stored binary64 prices directly. Overnight and intraday returns are decimal fractions, with signed versions positive in the intended trade direction. The decision uses only information available by signal close. A separate check against the minimum or maximum of the two closes confirmed every exported decision.

Full passed/failed 479/3225. Failure counts in priority order were 15 flat gaps, 3 flat sessions, 1057 gaps in the wrong direction and 2150 adverse continuations. Both original skipped opens stayed skipped. Reset passed/failed 315/2132 with failure counts 8, 1, 729 and 1394 respectively. No missing or invalid inputs. The smallest nonzero absolute gap return was about 6.94 × 10⁻⁹ for LEN on 2024-12-18. No tolerance or magnitude threshold applied. Adjusted price revisions and corporate actions could create or erase apparent gaps.

## Offline reproduction

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 evidence](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with that commit locally available, run with Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-024
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five ledgers and metrics. Verified offsets, lengths, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, 6151 keys, original fills and exits and 42 control panels. Preserved IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high.

Frozen 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions. Original OR triggers, historical and 2:1 gates and same-close occupancy remain fixed. No unlocked opportunities.

Retain next open, 5% actual-fill stop, fixed signal SMA20, adverse gaps at open, stop first on dual touches, target at fixed level even on favorable gaps, twentieth session close expiry and 0.10 pp round trip. Blocked and skipped opportunities contribute zero. Adverse stop gaps fell 305 → 34 with no dual touches.

Full and reset CSV parts record inputs, reasons and paired outcomes. [Counts](distribution.csv) separate failed masks from blocked fills. [Metrics](metrics.csv) includes blocked contributions and W/(W+L). W/L/E/S denote target, stop, expiry and skip. Inclusive same-stock overlaps fell 275 → 8. Peak slots fell 211 → 62 counting entries before exits. Signal and exit drawdowns book 1% initial-capital nominal per fill, ignoring funding and interim mark-to-market losses.

[Panels](tables.md), [changes](changes.csv) and [intervals](intervals.csv) use original signal months. Draw 12000 paired calendar-month samples with replacement including empty and partial months, seed 10024, percentile 95% intervals. Undefined ratios excluded with valid counts reported. Current-member survivorship, inherited schedule, ideal auction and fixed-level liquidity, ambiguous daily paths, omitted incremental slippage, financing and borrow, correlated overlapping exposure, cross-month dependence and repeated testing limit inference. Future holdout untouched. Research only, leave unmerged.
