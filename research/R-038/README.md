# R-038 · Prior adverse overnight gaps

**The filter missed the two-point hit-rate requirement and reduced expectancy.** Target hits increased 0.127 percentage points (95% paired interval −1.452 to +1.654). The profitable share gained 0.787 points, but its interval includes zero. Net per fill fell 0.115 points and net per original opportunity fell 0.228 points. No promotion supported.

The filter excluded 1,033 trades averaging +0.817% net. Among 2,669 retained fills, the chance of an opening gap through the stop remained near 8.24%. The average additional loss on those gaps declined slightly. The 99th percentile loss improved, but the worst loss remained 30.238%. Fewer trades and lower drawdowns do not establish protection from the next gap.

## Original open → prior adverse gap filter

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 2669|19.206 → 19.333|38.142 → 38.928|0.521 → 0.407|0.521 → 0.293|11.288 → 8.923|15.350 → 10.967
Full|LONG|2453|2451 → 1770|22.358 → 22.090|41.820 → 42.203|1.345 → 1.099|1.344 → 0.793|12.111 → 9.421|16.337 → 11.639
Full|SHORT|1251|1251 → 899|13.030 → 13.904|30.935 → 32.481|-1.093 → -0.957|-1.093 → -0.688|14.404 → 9.166|14.822 → 9.488
Earlier|Both|1271|1269 → 962|16.076 → 17.464|39.953 → 41.476|0.297 → 0.353|0.296 → 0.267|6.126 → 4.986|6.048 → 5.294
Recent|Both|2433|2433 → 1707|20.838 → 20.387|37.197 → 37.493|0.638 → 0.437|0.638 → 0.307|11.288 → 8.923|15.350 → 10.967
Reset|Both|2447|2447 → 1717|20.760 → 20.326|37.229 → 37.624|0.631 → 0.444|0.631 → 0.312|11.288 → 8.923|15.350 → 10.967
Development|Both|1281|1281 → 875|21.155 → 19.771|39.500 → 38.743|1.326 → 0.935|1.326 → 0.639|11.288 → 8.923|15.350 → 10.967
Validation|Both|1166|1166 → 842|20.326 → 20.903|34.734 → 36.461|-0.133 → -0.065|-0.133 → -0.047|4.928 → 2.309|4.624 → 4.177

## prior adverse gap filter minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|0.127 [-1.452, 1.654]|0.787 [-0.761, 2.547]|-0.115 [-0.500, 0.259]|-0.228 [-0.908, 0.296]
Earlier|Both|25|1.388 [0.319, 2.766]|1.523 [-0.314, 3.836]|0.056 [-0.259, 0.427]|-0.029 [-0.477, 0.410]
Recent|Both|25|-0.452 [-2.380, 1.574]|0.296 [-1.606, 2.626]|-0.201 [-0.676, 0.307]|-0.332 [-1.276, 0.399]
Reset|Both|25|-0.434 [-2.365, 1.582]|0.395 [-1.568, 2.814]|-0.186 [-0.668, 0.331]|-0.319 [-1.263, 0.409]
Development|Both|13|-1.384 [-3.699, 2.293]|-0.758 [-2.979, 3.787]|-0.391 [-0.952, 0.630]|-0.687 [-2.029, 0.623]
Validation|Both|12|0.577 [-0.706, 2.107]|1.727 [-0.391, 3.658]|0.067 [-0.244, 0.354]|0.085 [-0.229, 0.453]

## Full schedule

Measure | Original | Retained | Blocked original fills
---|---:|---:|---:
Targets / stops / expirations |711 / 2118 / 873|516 / 1501 / 652|195 / 617 / 221
Positive / flat / negative |1412 / 0 / 2290|1039 / 0 / 1630|373 / 0 / 660
Target per original eligible (%) |19.195|13.931|5.265
Net per original eligible (%) |0.52090|0.29301|0.22789
Fills per month |75.55|54.47|21.08
Mean sessions held |10.13|10.53|9.12
Same-stock overlaps / peak slots |275 / 211|126 / 133|89 / 81
Stop gaps / dual touches |305 / 0|220 / 0|85 / 0
Stop gaps per fill (%) |8.239|8.243|8.228
Mean net on gap exits (%) |−7.325|−7.260|−7.496
Extra loss per gap beyond stop (pp) |2.225|2.160|2.396
Extra loss per fill (pp) |0.183|0.178|0.197
95th / 99th percentile loss (%) |6.749 / 12.522|6.697 / 11.171|6.796 / 13.702
Worst net (%) |−30.238|−30.238|−18.298

The retained sample supports a descriptive comparison. Earlier target gains reversed in recent continuous and reset history. Reused 2026 validation retained 842 fills across only 12 months and remained net negative. Across 42 overlapping panels, 34 missed the target uplift, 10 had a lower profitable share, 18 had lower net per fill and 19 had lower net per original eligible. None breached the 10% relative drawdown limit. The changes file flags every panel separately.

## Eligibility checks

The full schedule had 2,669 passes and 1,035 failures including both original skipped opens. Reset had 1,717 passes and 730 failures. No missing or invalid inputs, exact ties, individual floating comparison differences or mask disagreements occurred across 86,114 key-gap observations. These include reused inputs. In both schedules the closest boundary was the KLAC long signal on 2026-09-01. Its 2026-08-18 gap of −5.00097288291222% missed the cutoff by 0.00097288291222 points.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-038/audit.py research/R-013
(cd research/R-038 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- For each signal t, take the 14 openings from t−14 through t−1 and each preceding close, starting at t−15. Exclude the signal bar and later prices. For side s (+1 long, −1 short), require every signed gap s(O−C)/C strictly above −0.05. Use rational binary64 inputs and require 20s(O−C)+C positive. Independently check O/C above 19/20 long or below 21/20 short. Full and reset CSV ledgers give zero-based indices, dates and signed percentages. worst_exact is a fraction of previous close, exact_margin is the cross-multiplied expression for the worst gap, and nearest_margin_pp measures the closest individual gap relative to the cutoff. Earliest dates break equal minima.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at the actual regular open without extended-hours execution, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to filtered expectancy.
- [Metrics](metrics.csv), [mask counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10038, omitting undefined ratios. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, daily-bar sequencing and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
