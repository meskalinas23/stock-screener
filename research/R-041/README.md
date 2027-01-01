# R-041 · Prior directional semivariance

**The evidence fails the promotion criteria.** The filter retained 6.8% of original fills and target hits fell by 0.952 percentage points against a required gain of 2. The positive rate improved by 1.144 points, but both return measures declined. All four full-sample paired intervals include zero. The smaller drawdowns coincided with a 93.2% reduction in trading frequency.

In reused 2026 validation, just 13 of 63 fills reached target. The +0.309 point change missed the hurdle, the positive rate fell and mean net per fill dropped to −0.964%. Avoiding losses on excluded trades improved net per eligible by 0.081 points, leaving it negative. Short trades cleared the target hurdle in the full period but still lost 0.626% per fill on average. Samples are sparse and historical comparisons are exploratory. No tuning or strategy change.

## Original open → prior directional semivariance filter

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 252|19.206 → 18.254|38.142 → 39.286|0.521 → 0.385|0.521 → 0.026|11.288 → 1.028|15.350 → 0.905
Full|LONG|2453|2451 → 186|22.358 → 19.355|41.820 → 39.247|1.345 → 0.744|1.344 → 0.056|12.111 → 0.977|16.337 → 1.101
Full|SHORT|1251|1251 → 66|13.030 → 15.152|30.935 → 39.394|-1.093 → -0.626|-1.093 → -0.033|14.404 → 0.649|14.822 → 0.650
Earlier|Both|1271|1269 → 84|16.076 → 14.286|39.953 → 41.667|0.297 → 0.175|0.296 → 0.012|6.126 → 0.426|6.048 → 0.528
Recent|Both|2433|2433 → 168|20.838 → 20.238|37.197 → 38.095|0.638 → 0.490|0.638 → 0.034|11.288 → 1.028|15.350 → 0.905
Reset|Both|2447|2447 → 169|20.760 → 20.710|37.229 → 38.462|0.631 → 0.547|0.631 → 0.038|11.288 → 1.028|15.350 → 0.905
Development|Both|1281|1281 → 106|21.155 → 20.755|39.500 → 41.509|1.326 → 1.445|1.326 → 0.120|11.288 → 0.461|15.350 → 0.818
Validation|Both|1166|1166 → 63|20.326 → 20.635|34.734 → 33.333|-0.133 → -0.964|-0.133 → -0.052|4.928 → 0.940|4.624 → 0.894

## prior directional semivariance filter minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|-0.952 [-5.666, 3.568]|1.144 [-4.921, 7.579]|-0.136 [-1.180, 0.863]|-0.495 [-1.864, 0.716]
Earlier|Both|25|-1.790 [-11.182, 6.535]|1.714 [-11.185, 13.447]|-0.122 [-2.485, 1.753]|-0.285 [-1.699, 0.948]
Recent|Both|25|-0.600 [-5.955, 4.814]|0.898 [-5.551, 7.488]|-0.148 [-1.222, 0.870]|-0.604 [-2.472, 1.080]
Reset|Both|25|-0.050 [-5.727, 5.828]|1.232 [-5.306, 7.964]|-0.084 [-1.171, 0.963]|-0.593 [-2.445, 1.081]
Development|Both|13|-0.401 [-8.473, 8.106]|2.009 [-8.982, 13.755]|0.119 [-1.714, 1.902]|-1.206 [-4.075, 1.848]
Validation|Both|12|0.309 [-6.968, 10.359]|-1.401 [-8.939, 6.195]|-0.831 [-2.084, 0.619]|0.081 [-0.561, 0.866]

## Opportunity and execution checks

Full schedule | Fills | Target / stop / expiry | Positive / flat / negative | Target per eligible | Net per eligible | Gaps | Peak slots
---|---:|---:|---:|---:|---:|---:|---:
Original | 3,702 | 711 / 2,118 / 873 | 1,412 / 0 / 2,290 | 19.195% | 0.521% | 305 | 211
Retained | 252 | 46 / 141 / 65 | 99 / 0 / 153 | 1.242% | 0.026% | 18 | 17
Excluded fills | 3,450 | 665 / 1,977 / 808 | 1,313 / 0 / 2,137 | 17.954% | 0.495% | 287 | 205

- Both original skipped opens also failed the mask. The full schedule had 3,452 failures including those skips. Reset had 169 passes, 2,278 failures and zero original skips. The per-eligible denominator always includes every original key in the panel.
- Fills per month fell from 75.55 to 5.14, mean holding time from 10.13 to 9.53 sessions and inclusive same-stock overlaps from 275 to 2. No full-schedule dual touches occurred. Average excess loss per adverse gap rose from 2.225 to 2.497 points. Loss p95/p99 fell from 6.749/12.522% to 6.269/11.376%, and worst loss from 30.238% to 14.475%.
- Of 38 panels with filtered fills, 24 missed the target hurdle, 18 lost positive rate and 22 lost mean return per fill. Four panels had no filtered fills and undefined per-fill measures. Net per eligible fell in 26 of 42 panels. Neither drawdown proxy worsened by over 10% in any panel. See the change flags below for every period and side. These panels share observations.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-041/audit.py research/R-013
(cd research/R-041 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- The full-0 through full-12 and reset-0 through reset-8 CSVs contain each key, chronological dates and closes from t−15 through t−1, 14 simple returns in decimal units, exact fractions and paired outcomes. Signal and future prices are excluded from the filter. For each return r = (new − old)/old and side s (+1 long, −1 short), F sums r² when sr > 0 and A sums r² when sr < 0. Only F > A passes. Zero returns contribute nothing and ties fail. The signed_diff column approximates F − A, and signed_pct scales it by 10,000 to squared percentage points.
- Convert each binary64 close to an exact fraction before arithmetic. An independent signed sum using price order and (new/old − 1)² matched every exact margin. Rechecking the exported closes via the sum of sr × |sr| also matched. No missing inputs, mask disagreements with floating point, ties or flat paths. There were 146 zero returns in full and 69 in reset, counting repeated windows. RTX on 2025-04-04 was closest in both schedules at +0.000002335779883. No search over boundaries or periods.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at the actual regular open without extended-hours execution, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to filtered expectancy.
- [Metrics](metrics.csv), [mask counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10041, omitting undefined ratios. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, daily-bar sequencing and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
