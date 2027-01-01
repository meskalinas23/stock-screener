# R-017 · Does the planned 5% stop cover one ATR?

**Fails the predeclared screen.** Full target/fill fell 1.295 percentage points (paired 95% interval −2.333 to −0.104), missing the required +2 pp. Net positive/fill rose 2.194 pp [0.691, 3.712], but net per original eligible fell 0.292 pp [−0.917, +0.265]. Both full booked drawdowns stayed within the 10% deterioration limit. Target/fill also declined in earlier, recent, reset and reused validation periods. No support for promotion.

## Original next open → ATR eligibility

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 2680|19.206 → 17.910|38.142 → 40.336|0.521 → 0.317|0.521 → 0.229|11.288 → 6.932|15.350 → 9.030
Earlier|Both|1271|1269 → 1023|16.076 → 15.347|39.953 → 41.251|0.297 → 0.090|0.296 → 0.073|6.126 → 4.903|6.048 → 4.944
Recent|Both|2433|2433 → 1657|20.838 → 19.493|37.197 → 39.771|0.638 → 0.456|0.638 → 0.311|11.288 → 6.932|15.350 → 9.030
Reset|Both|2447|2447 → 1668|20.760 → 19.365|37.229 → 39.808|0.631 → 0.448|0.631 → 0.305|11.288 → 6.932|15.350 → 9.030
Development|Both|1281|1281 → 892|21.155 → 19.283|39.500 → 41.592|1.326 → 1.033|1.326 → 0.720|11.288 → 6.932|15.350 → 9.030
Validation|Both|1166|1166 → 776|20.326 → 19.459|34.734 → 37.758|-0.133 → -0.225|-0.133 → -0.150|4.928 → 2.481|4.624 → 3.436

Full targets/stops/expiries went from 711/2118/873 to 480/1442/758. Target per original eligible fell 19.20% → 12.96%. Profitable expiries fell 701 → 601. Excluded fills had 231 targets and 100 profitable expiries. They contributed +0.292 pp per original opportunity despite only 32.39% finishing positive. Average net on a positive trade fell from 9.70% to 8.26% after filtering. Long target/fill fell 22.36% → 21.56%, short 13.03% → 12.61%. Retained shorts averaged −1.121% per fill.

## Signal and execution checks

On each of 14 consecutive sessions through signal close use the maximum of high minus low and absolute high/low differences from previous close. Compute arithmetic ATR14 with math.fsum divided by 14. Require ATR14 ≤ 0.05 × signal close. No rounding. Margin is threshold minus ATR14. All 6151 ATRs exactly matched R-013. Exact rational comparisons of the stored binary prices with a 1/20 threshold confirmed every decision. No ties, missing or invalid values. Smallest absolute margin was 0.00040447 adjusted price units.

Full passed/failed 2682/1022. Both original skipped opens passed the volatility check and stayed skipped. Reset passed/failed 1668/779. Median ATR as a percentage of signal close was 3.483% among full retained fills and 6.394% among blocked fills. The actual stop stays 5% from the opening fill. Its absolute distance averaged 0.00142 price units less than planned, with median coverage 1.431 ATR. In 21 full and 15 reset fills, that distance fell below one ATR. All stayed in the sample. Opening prices never determine the volatility mask.

The fixed original OR triggers, historical gate, 2:1 gate and same-close occupancy are inherited. No unlocked opportunities. Retained trades preserve next open, signal SMA20 target, adverse stop gaps, stop first on dual touches, fixed target execution, twentieth session expiry and 0.10 pp round trip. Rejections and skips contribute zero per original eligible. Adverse gaps fell 305 → 220 with no dual touches. Fills per signal month fell 75.55 → 54.69 and inclusive mean holding rose 10.13 → 11.37 sessions.

## Offline reproduction

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 evidence](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with the evidence commit locally available, use Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-017
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five ledgers and metrics. Checked lengths, offsets, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, all original fills and exits and 42 control panels. Preserved IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high.

Frozen 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions.

Join each full or reset CSV row to bars-0 through bars-6 by ticker and inclusive first_index to last_index. These 38083 distinct input records preserve dates, OHLC, previous close and true range. [Distributions](distribution.csv) show order statistics at floor((n−1)p). [Metrics](metrics.csv) includes blocked contributions and W/(W+L). W/L/E/S denote target, stop, expiry and skip. Inclusive same-stock overlaps fell 275 → 135. Peak slots fell 211 → 149 counting entries before exits. Signal and exit drawdowns book 1% initial-capital nominal per fill. These proxies ignore funding and interim mark-to-market losses.

[Panels](tables.md), [changes](changes.csv) and [intervals](intervals.csv) group by original signal months. Draw 11500 paired calendar-month samples with replacement including empty and partial months, seed 10017, percentile 95% intervals. Undefined ratios excluded with valid counts reported. Current-member survivorship, adjusted revisions, inherited gates and schedule, ideal auction liquidity, daily sequencing ambiguity, omitted additional slippage, financing and borrow, correlated overlapping exposure, cross-month dependence and repeated comparisons limit inference. Future holdout untouched. Research only, leave unmerged.
