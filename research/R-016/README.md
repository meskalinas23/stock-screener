# R-016 · Next-open entry after a higher low or lower high

**Fails the predeclared screen.** Full target/fill gained 1.787 percentage points (paired 95% interval −0.029 to +3.783), below the required +2. Net positive/fill gained 2.036 pp, but net per original eligible fell 0.233 pp [−0.581, +0.082]. Full booked drawdowns improved. Recent continuous target/fill gained 2.152 pp while net per eligible fell 0.178 pp. Reused 2026 validation gained just 0.337 pp on targets, lost 1.303 pp on positive/fill and saw signal and exit drawdowns increase 62.1% and 73.6% relative, well above the 10% limit. No support for promotion.

## Original next open → confirmed next open

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3263|19.206 → 20.993|38.142 → 40.178|0.521 → 0.327|0.521 → 0.288|11.288 → 10.298|15.350 → 10.827
Earlier|Both|1271|1269 → 1123|16.076 → 17.186|39.953 → 41.051|0.297 → -0.049|0.296 → -0.043|6.126 → 5.403|6.048 → 5.256
Recent|Both|2433|2433 → 2140|20.838 → 22.991|37.197 → 39.720|0.638 → 0.524|0.638 → 0.461|11.288 → 10.298|15.350 → 10.827
Reset|Both|2447|2447 → 2150|20.760 → 22.977|37.229 → 39.721|0.631 → 0.535|0.631 → 0.470|11.288 → 10.298|15.350 → 10.827
Development|Both|1281|1281 → 1124|21.155 → 25.089|39.500 → 45.463|1.326 → 1.681|1.326 → 1.475|11.288 → 10.298|15.350 → 10.827
Validation|Both|1166|1166 → 1026|20.326 → 20.663|34.734 → 33.431|-0.133 → -0.720|-0.133 → -0.634|4.928 → 7.987|4.624 → 8.027

Full targets/stops/expiries went from 711/2118/873 to 685/1774/804. Target per eligible fell 19.20% → 18.49%. Profitable expiries fell 701 → 627. Long target/fill rose 22.36% → 24.22%, but mean net per fill fell 1.345% → 1.018%. Shorts rose 13.03% → 14.54% and still averaged −1.058% net.

## Timing and missed trades

For each original filled opportunity inspect days 1–3 in order at close. Compare each long low strictly above its preceding low or short high strictly below its preceding high. Ties fail. Only after the first confirmation inspect the following open. Skip if the original fixed signal SMA20 is no longer strictly favorable, without retry. No pre-entry touches cancel a pending observation. Preserve original first-open skips. No new signals or rescheduling.

Of 3704 full keys, two retained original skips, 423 lacked confirmation and 16 crossed the target at the proposed open. The latter two groups originally contributed −0.417 and +0.046 pp per eligible respectively. Avoiding them gained 0.371 pp, outweighed by −0.604 pp from changed results on shared fills. Reset had 281 without confirmation and 16 target-cross skips.

Full entries on days 2/3/4 numbered 1656/1117/490. Mean delay versus control was 1.643 sessions. Only 1205 of 3263 fills improved in price. Signed improvement averaged −0.909% of original entry, consistent with some recovery already occurring before entry. Mean target gain fell 13.37% → 10.86%. Fills per signal month fell 75.55 → 66.59 and inclusive holding time fell 10.13 → 9.69 sessions.

Each fill sets a fixed 5% stop. Replay includes entry day, adverse gaps at open, stop first on dual touches, fixed target price even on favorable gaps and expiry at the original twentieth post-signal close. Deduct 0.10 pp round trip. Full adverse stop gaps fell 305 → 261, dual touches rose 0 → 2 and worst net fell −30.24% → −33.56%.

## Reproduce offline

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 evidence](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with that commit locally available, run with Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-016
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five ledgers and metrics. Checked lengths, offsets, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, 6151 keys, all original fills and exits and 42 control panels. Preserved IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high.

Frozen 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions. Original OR triggers, historical gate, 2:1 test and same-close occupancy remain inherited.

Full and reset CSV parts record each inspected date, previous and current extreme, opening quote, raw price change and outcomes. W/L/E/S denote target, stop, expiry and skip. [Migration](migration.csv) distinguishes no confirmation N and crossed target X. [Execution](execution.csv) gives delay, improvement and skipped original contributions. [Metrics](metrics.csv) includes W/(W+L), realized signs and nominal risk proxies. Skips contribute zero per eligible. Inclusive same-stock overlaps by actual entry rose 275 → 446. Peak simultaneous slots rose 211 → 261 counting entries before exits. Signal and exit drawdowns book 1% initial-capital nominal per fill. These proxies ignore funding and interim mark-to-market losses.

[Panels](tables.md), [changes](changes.csv) and [intervals](intervals.csv) use original signal months. Draw 12000 paired calendar-month samples with replacement including empty and partial months, seed 10016, percentile 95% intervals. Undefined ratios excluded with valid counts reported. Current-member survivorship, adjusted revisions, inherited scheduling, correlated overlapping exposure, cross-month dependence and repeated comparisons limit inference. Exact auction fills conditional on the opening price may be unavailable given order deadlines, price increments and liquidity. Daily paths are ambiguous. Additional slippage, borrow and financing are omitted. Future holdout untouched. Research only, leave unmerged.
