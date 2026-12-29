# R-025 · Higher signal low for longs, lower signal high for shorts

**Fails the profitability and opportunity-return criteria.** Full target/fill gained 2.519 percentage points, clearing the +2 pp hurdle on the point estimate. The paired 95% interval spans −3.761 to +9.045 pp. Net-positive/fill fell 0.921 pp and net per original eligible fell 0.390 pp [−1.357, +0.528]. Both booked drawdowns stayed within the 10% deterioration limit as fills declined 83%. Recent continuous gained 4.558 pp in target/fill, but earlier lost 3.103 pp and reused validation lost 0.326 pp with just 220 fills. No support for promotion.

## Original next open → signal extreme filter

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 626|19.206 → 21.725|38.142 → 37.220|0.521 → 0.777|0.521 → 0.131|11.288 → 3.183|15.350 → 3.192
Earlier|Both|1271|1269 → 185|16.076 → 12.973|39.953 → 35.676|0.297 → -0.353|0.296 → -0.051|6.126 → 1.768|6.048 → 1.921
Recent|Both|2433|2433 → 441|20.838 → 25.397|37.197 → 37.868|0.638 → 1.251|0.638 → 0.227|11.288 → 2.996|15.350 → 2.984
Reset|Both|2447|2447 → 446|20.760 → 25.336|37.229 → 37.892|0.631 → 1.280|0.631 → 0.233|11.288 → 2.996|15.350 → 2.984
Development|Both|1281|1281 → 226|21.155 → 30.531|39.500 → 44.690|1.326 → 2.838|1.326 → 0.501|11.288 → 2.996|15.350 → 2.984
Validation|Both|1166|1166 → 220|20.326 → 20.000|34.734 → 30.909|-0.133 → -0.321|-0.133 → -0.061|4.928 → 2.470|4.624 → 2.019

Full targets/stops/expiries moved from 711/2118/873 to 136/373/117. Target per eligible fell 19.20% → 3.67%. Profitable expiries fell 701 → 97. The 3076 blocked fills included 575 targets and 604 profitable expiries, contributing +0.390 pp per original eligible. Monthly fills fell 75.55 → 12.78 and mean holding fell 10.13 → 9.03 sessions. Long target/fill rose 22.36% → 24.46%, short 13.03% → 14.02%. Retained shorts still averaged −1.224% net. Both sides had lower profitable fractions.

Among losing fills the 95th percentile magnitude rose 6.749% → 6.762% and the 99th stayed 12.522%. Worst net improved from −30.24% to −17.41% in a smaller sample. Percentiles use floor((n−1)p) on sorted loss magnitudes.

## Eligibility and timing

At signal close compare only the two completed sessions. Require a strictly higher low for a long or strictly lower high for a short using unrounded binary64 values. Signed difference is current low minus prior low for longs and prior high minus current high for shorts. Divide by the relevant prior extreme and multiply by 100 for signed percentage. No close direction, opening price or later data enters the decision.

Full passed/failed 627/3077 including three ties that failed. CNC passed and LLY failed, but both original skipped opens remained skipped. Reset passed/failed 446/2001 with one tie. No missing or invalid inputs. Closest nonzero difference was GEN on 2026-11-05 at +0.0000003377234172 in adjusted price units. No tolerance applied. Price revisions could reverse such small differences.

## Offline reproduction

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 evidence](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with that commit locally available, run with Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-025
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five ledgers and metrics. Verified offsets, lengths, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, 6151 keys, original fills and exits and 42 control panels. Preserved IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high.

Frozen 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions. Original OR triggers, historical and 2:1 gates and same-close occupancy remain fixed. No unlocked opportunities.

Retain next open, 5% actual-fill stop, fixed signal SMA20, adverse gaps at open, stop first on dual touches, target at fixed level even on favorable gaps, twentieth session close expiry and 0.10 pp round trip. Blocked and skipped opportunities contribute zero. Adverse stop gaps fell 305 → 62 with no dual touches.

Full and reset CSV parts record inputs, reasons and paired outcomes. [Counts](distribution.csv) separate failed masks from blocked fills. [Metrics](metrics.csv) includes blocked contributions and W/(W+L). W/L/E/S denote target, stop, expiry and skip. Inclusive same-stock overlaps fell 275 → 22. Peak slots fell 211 → 66 counting entries before exits. Signal and exit drawdowns book 1% initial-capital nominal per fill, ignoring funding and interim mark-to-market losses.

[Panels](tables.md), [changes](changes.csv) and [intervals](intervals.csv) use original signal months. Draw 12000 paired calendar-month samples with replacement including empty and partial months, seed 10025, percentile 95% intervals. Undefined ratios excluded with valid counts reported. Current-member survivorship, adjusted price revisions, inherited schedule, ideal auction and fixed-level liquidity, ambiguous daily paths, omitted incremental slippage, financing and borrow, correlated overlapping exposure, cross-month dependence and repeated testing limit inference. Future holdout untouched. Research only, leave unmerged.
