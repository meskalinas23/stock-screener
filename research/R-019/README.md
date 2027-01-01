# R-019 · Signal range above the previous 14-session average

**Fails the predeclared screen.** Target/fill rose 0.120 percentage points (paired 95% interval −1.423 to +1.307), below the required +2 pp. Net positive/fill gained 1.521 pp [−0.370, +2.969]. Net per original opportunity fell 0.006 pp [−0.268, +0.253]. Both full drawdowns improved within the 10% deterioration limit. Recent continuous gained 0.459 pp on targets, while reused validation lost 0.938 pp and 0.096 pp per original opportunity. Evidence is insufficient for promotion.

## Original next open → range expansion

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 2670|19.206 → 19.326|38.142 → 39.663|0.521 → 0.714|0.521 → 0.515|11.288 → 8.059|15.350 → 12.000
Earlier|Both|1271|1269 → 928|16.076 → 15.625|39.953 → 40.841|0.297 → 0.256|0.296 → 0.187|6.126 → 4.767|6.048 → 5.303
Recent|Both|2433|2433 → 1742|20.838 → 21.297|37.197 → 39.036|0.638 → 0.958|0.638 → 0.686|11.288 → 8.059|15.350 → 12.000
Reset|Both|2447|2447 → 1754|20.760 → 21.209|37.229 → 39.111|0.631 → 0.953|0.631 → 0.683|11.288 → 8.059|15.350 → 12.000
Development|Both|1281|1281 → 970|21.155 → 22.680|39.500 → 42.577|1.326 → 1.998|1.326 → 1.513|11.288 → 8.059|15.350 → 12.000
Validation|Both|1166|1166 → 784|20.326 → 19.388|34.734 → 34.821|-0.133 → -0.340|-0.133 → -0.229|4.928 → 3.115|4.624 → 3.964

Full targets/stops/expiries changed from 711/2118/873 to 516/1485/669. Target per original eligible fell 19.20% → 13.93%. Profitable expiries fell 701 → 543. The 1032 excluded fills included 195 targets and 158 profitable expiries. Their net contribution was +0.0061 pp per original opportunity. Mean net per retained fill improved 0.193 pp [−0.250, +0.569] as fills per month fell 75.55 → 54.49. Long target/fill rose 22.36% → 23.04%, short fell 13.03% → 12.71%. Retained shorts averaged −1.065% net.

## Signal and execution checks

For each day compute the largest of high minus low, absolute high minus previous close and absolute low minus previous close. Use the close at t−15 to initialize. Sum the 14 true ranges from t−14 through t−1 with math.fsum and divide by 14. Both directions require signal true range strictly greater than that prior average. The eligibility function ends at signal close. No opening or forward bar enters the decision.

Margin equals signal true range minus prior ATR. Exact rational comparisons of the stored binary prices confirmed every unrounded decision. No ties, missing or invalid inputs. Closest absolute full margin was −0.0009047783 in signed terms for T on 2023-04-26. The closest ratio to one in both schedules was NFLX on 2025-03-10 at 0.999552595, also the nearest reset margin (−0.001638685). Both failed. Median ratio was 1.926 for retained full fills and 0.745 for blocked fills.

Full passed/failed 2671/1033. CNC passed and LLY failed, both remained original skipped opens. Reset passed/failed 1754/693. Original OR triggers, historical and 2:1 gates and same-close scheduling remain fixed. No unlocked opportunities. Retain next-open fills, fixed signal SMA20, 5% actual-fill stop, adverse gaps at open, stop first on dual touches, fixed target even across favorable gaps, twentieth session close expiry and 0.10 pp round trip. Blocked and skipped opportunities contribute zero. Adverse gaps fell 305 → 221 with no dual touches. Mean holding rose 10.13 → 10.26 sessions.

## Reproduce offline

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 evidence](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with the evidence commit locally available, use Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-019
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five ledgers and metrics. Verified offsets, lengths, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, 6151 schedule keys, all original fills and exits and 42 control panels. Preserved IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high.

Frozen 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions.

Join each full or reset CSV row to bars-0 through bars-7 by ticker and inclusive first_index to last_index. The 40299 distinct input rows give dates, OHLC, previous close and true range. [Distributions](distribution.csv) show order statistics at floor((n−1)p). [Metrics](metrics.csv) includes blocked contributions and W/(W+L). W/L/E/S denote target, stop, expiry and skip. Inclusive same-stock overlaps fell 275 → 113. Peak slots fell 211 → 210 counting entries before exits. Signal and exit drawdowns book 1% initial-capital nominal per fill, ignoring funding and interim mark-to-market losses.

[Panels](tables.md), [changes](changes.csv) and [intervals](intervals.csv) use original signal months. Draw 12000 paired calendar-month samples with replacement including empty and partial months, seed 10019, percentile 95% intervals. Undefined ratios excluded with valid counts reported. Current-member survivorship, adjusted revisions, inherited schedule, ideal auction and fixed-level liquidity, ambiguous daily paths, omitted additional slippage, borrow and financing, correlated overlapping exposure, cross-month dependence and repeated testing limit inference. Future holdout untouched. Research only, leave unmerged.
