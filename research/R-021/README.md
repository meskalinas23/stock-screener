# R-021 · Widen the 5% stop to the adverse signal extreme when needed

**Fails the target and downside requirements.** Full target/fill rose 1.189 percentage points (paired 95% interval +0.406 to +2.240), short of the required +2 pp. Net positive/fill gained 1.864 pp. Net per original eligible gained 0.131 pp [−0.060, +0.381]. Signal and exit drawdowns changed +7.51% and −1.95% relative, within the 10% limit. The 95th percentile of realized loss magnitude rose **25.43%**, above the 10% limit. Recent target/fill gained 1.521 pp but reused validation gained only 0.772 pp and lost 0.030 pp per eligible. No support for promotion.

## Original 5% → wider of 5% and the signal extreme

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 20.394|38.142 → 40.005|0.521 → 0.652|0.521 → 0.652|11.288 → 12.136|15.350 → 15.050
Earlier|Both|1271|1269 → 1269|16.076 → 16.627|39.953 → 41.056|0.297 → 0.349|0.296 → 0.349|6.126 → 5.964|6.048 → 6.142
Recent|Both|2433|2433 → 2433|20.838 → 22.359|37.197 → 39.457|0.638 → 0.810|0.638 → 0.810|11.288 → 12.136|15.350 → 15.050
Reset|Both|2447|2447 → 2447|20.760 → 22.272|37.229 → 39.477|0.631 → 0.801|0.631 → 0.801|11.288 → 12.136|15.350 → 15.050
Development|Both|1281|1281 → 1281|21.155 → 23.341|39.500 → 42.935|1.326 → 1.678|1.326 → 1.678|11.288 → 12.136|15.350 → 15.050
Validation|Both|1166|1166 → 1166|20.326 → 21.098|34.734 → 35.678|-0.133 → -0.163|-0.133 → -0.163|4.928 → 5.006|4.624 → 4.689

Full targets/stops/expiries went from 711/2118/873 to 755/2037/910. Of the original stops, 44 became targets and 37 expired, contributing +0.193 and +0.087 pp per original eligible. Trades stopped in both arms contributed −0.149 pp, including 218 larger losses. CVNA on 2023-01-18 had the worst change at −18.704 pp. Profitable expiries increased from 701 to 726. Long target/fill rose 22.36% → 23.91%. Short rose 13.03% → 13.51% but still averaged −1.079% net.

## Risk trade-off

Full stops changed on 434 fills and stayed fixed on 3268. Reset changed 309 and retained 2138. No equality in either schedule. Closest signed margins were +0.00199990272522 for ROIV on 2022-12-13 and −0.00249710083008 for ON on 2026-07-20 in reset. On changed full fills, mean planned risk rose 5% → 8.115%, mean gross reward/risk fell 3.077 → 2.091 and mean net improved −1.262% → −0.144%. Unchanged fills averaged +0.758% in both arms. Giving trades more room can mechanically raise target hits while increasing capital at risk.

Full measure | Original | Structural
---|---:|---:
Mean planned risk % |5.000|5.365
Median / p90 / p95 risk % |5 / 5 / 5|5 / 5.315 / 7.282
Maximum planned risk % |5|53.436
Mean gross reward/risk |2.896|2.781
Mean net stop % |−5.420|−5.698
Loss p95 among losing fills % |6.749|8.465
Loss p95 across all fills, nonlosses zero % |5.704|7.103
Worst net % |−30.238|−30.238
Net losses over 5% including costs |2118|2043
Excess loss over 5% per eligible, pp |0.240|0.389
Gap excess per eligible, pp |0.183|0.182

Both p95 conventions breach the limit (+25.43% and +24.51%). Worst realized loss was unchanged. CVNA 2023-02-02 had the largest planned distance. Adverse stop gaps fell 305 → 301 and neither arm had dual touches. Frequency stayed 75.55 fills per signal month. Mean holding rose 10.13 → 10.48 sessions.

## Offline reproduction

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 evidence](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with that commit locally available, run with Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-021
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five original ledgers and metrics. Verified offsets, lengths, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, 6151 schedule keys, all original fills and exits and 42 control panels. Preserved IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high.

Frozen 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions. Original OR triggers, historical and 2:1 gates and same-close occupancy remain fixed. Both skipped opens remain zero. No replacement signals.

At next open E calculate the binary64 stop E × (1 − s × 0.05), s = +1 long or −1 short. Use the lower of this and the original signal low for longs, higher of this and signal high for shorts. Margin is s × (original stop − extreme). Only positive margins widen the stop, with no buffer, trailing or rescaling. Keep signal SMA20 fixed. Include entry day, stop first on dual touches, adverse gaps at open, fixed target even on favorable gaps, twentieth close expiry and 0.10 pp round trip.

Full and reset CSV parts give paired evidence. [Geometry](geometry.csv) uses order statistics at floor((n−1)p), gross planned risk and separate realized net losses. Gap excess is adverse execution past each stop as percent of entry. Excess and [migration](migration.csv) contributions divide sums by all original eligible keys. W/L/E/S denote target, stop, expiry and skip. [Metrics](metrics.csv) includes W/(W+L) and realized signs. Inclusive same-stock overlaps rose 275 → 311. Peak slots rose 211 → 243 counting entries before exits. Signal and exit drawdowns book 1% initial-capital nominal per fill, ignoring funding and interim mark-to-market losses.

[Panels](tables.md), [changes](changes.csv) and [intervals](intervals.csv) use original signal months. Draw 12000 paired calendar-month samples with replacement including empty and partial months, seed 10021, percentile 95% intervals. Undefined ratios excluded with valid counts recorded. Current-member survivorship, adjusted revisions, inherited schedule, ideal auction and fixed-level fills, daily ambiguity, omitted additional slippage, financing and borrow, correlated overlapping exposures, cross-month dependence and repeated tests limit inference. Future holdout untouched. Research only, leave unmerged.
