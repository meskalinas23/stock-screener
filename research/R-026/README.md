# R-026 · SMA5 and SMA20 alignment at signal close

**Fails the predeclared screen.** Target/fill rose 1.429 percentage points (95% paired interval −9.679 to +10.080), missing the +2 pp requirement. Net-positive/fill fell 3.221 pp and net per original opportunity fell 0.529 pp [−1.967, +0.701]. Both booked drawdowns stayed within the 10% deterioration limit, but only 63 of 3702 fills remained. There were no retained fills in 25 of 49 months. The recent target gain of 5.248 pp contrasts with a 10.193 pp earlier decline. Reused validation had just 18 fills. Evidence is insufficient for promotion.

## Original next open → alignment required

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 63|19.206 → 20.635|38.142 → 34.921|0.521 → -0.452|0.521 → -0.008|11.288 → 0.531|15.350 → 0.573
Earlier|Both|1271|1269 → 17|16.076 → 5.882|39.953 → 23.529|0.297 → -2.650|0.296 → -0.035|6.126 → 0.450|6.048 → 0.450
Recent|Both|2433|2433 → 46|20.838 → 26.087|37.197 → 39.130|0.638 → 0.360|0.638 → 0.007|11.288 → 0.264|15.350 → 0.306
Reset|Both|2447|2447 → 46|20.760 → 26.087|37.229 → 39.130|0.631 → 0.360|0.631 → 0.007|11.288 → 0.264|15.350 → 0.306
Development|Both|1281|1281 → 28|21.155 → 21.429|39.500 → 39.286|1.326 → 0.031|1.326 → 0.001|11.288 → 0.264|15.350 → 0.306
Validation|Both|1166|1166 → 18|20.326 → 33.333|34.734 → 38.889|-0.133 → 0.873|-0.133 → 0.013|4.928 → 0.153|4.624 → 0.156

Full targets/stops/expiries went from 711/2118/873 to 13/38/12. Target per eligible fell 19.20% → 0.35%. Profitable expiries fell 701 → 9. The 3639 excluded fills included 698 targets and 692 profitable expiries, contributing +0.529 pp per original eligible. Monthly fills fell 75.55 → 1.29 and inclusive holding fell 10.13 → 7.84 sessions. Long target/fill fell 22.36% → 20.00% on 45 retained fills. Short rose 13.03% → 22.22% on 18. Both sides averaged negative net returns.

Among losing fills the 95th and 99th percentile magnitudes fell from 6.749% to 5.598% and 12.522% to 5.819%. Worst net improved from −30.24% to −5.90%. These estimates come from only 41 retained losses. Percentiles use floor((n−1)p) on sorted magnitudes.

## Eligibility and precision

Compare four times the last five adjusted closes' sum to the last twenty closes' sum, converting each stored binary64 price to an exact rational. Both windows end at signal close. Require a strictly positive difference for longs or negative for shorts. No opening or subsequent data enters eligibility. Reported means use math.fsum divided by period. The relation field gives the sign of SMA5 minus SMA20. The exact signed spread divides the sum difference by 20 and reverses sign for shorts. Percent spread uses SMA20 as denominator.

Full passed/failed 63/3641, reset 46/2401. Both original skipped opens failed and stayed skipped. No ties, missing or invalid inputs. Every computed SMA20 exactly matched the archived target, and floating comparisons agreed with all rational decisions. The nearest boundary in both schedules was GEHC on 2026-07-29 at −0.0040863037109375 adjusted price units. For each ticker, first_index through last_index reference the 20 inclusive zero-based frozen calendar positions in the decoded R-013 OHLC windows. The fourth binary64 value in each little-endian OHLC tuple is the close. Start5 marks the final five positions.

## Offline reproduction

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 evidence](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with that commit locally available, run with Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-026
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five ledgers and metrics. Verified offsets, lengths, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, 6151 keys, original fills and exits and 42 control panels. Preserved IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high.

Frozen 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions. Original OR triggers, historical and 2:1 gates and same-close occupancy remain fixed. No unlocked opportunities.

Retain next open, 5% actual-fill stop, fixed signal SMA20, adverse gaps at open, stop first on dual touches, target at fixed level even on favorable gaps, twentieth session close expiry and 0.10 pp round trip. Blocked and skipped opportunities contribute zero. Adverse stop gaps fell 305 → 5 with no dual touches.

Full and reset CSV parts record inputs, reasons and paired outcomes. [Counts](distribution.csv) separate failed masks from blocked fills. [Metrics](metrics.csv) includes blocked contributions and W/(W+L). W/L/E/S denote target, stop, expiry and skip. Inclusive same-stock overlaps fell 275 → 0. Peak slots fell 211 → 11 counting entries before exits. Signal and exit drawdowns book 1% initial-capital nominal per fill, ignoring funding and interim mark-to-market losses.

[Panels](tables.md), [changes](changes.csv) and [intervals](intervals.csv) use original signal months. Draw 12000 paired calendar-month samples with replacement including empty and partial months, seed 10026, percentile 95% intervals. Undefined ratios excluded with valid counts reported. Current-member survivorship, adjusted price revisions, inherited schedule, ideal auction and fixed-level liquidity, ambiguous daily paths, omitted incremental slippage, financing and borrow, correlated overlapping exposure, cross-month dependence and repeated testing limit inference. Future holdout untouched. Research only, leave unmerged.
