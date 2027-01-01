# R-049 · Adverse signal-day close move of at least 5%

**The filter fails the target-rate and return-per-eligible requirements.** Among 1,364 retained fills, the target rate fell 1.977 percentage points. Even the upper end of the paired 95% interval (+0.342) missed the required +2. Mean net rose 0.444 points per fill but declined 0.165 points per eligible signal. All four full-period intervals include zero.

Reused 2026 validation produced 85 target exits in 439 fills. Target rate declined 0.964 points, net-positive rate fell 2.160 points and average net per fill fell to −0.218%. Earlier history also showed a lower target rate. The evidence does not support promotion. No tuning or subgroup selection.

**Returns were concentrated in April 2025.** Signals from nine trading days that month supplied 163 retained fills and 67 target hits. The sum of their net returns was 1,484.56 percentage points against 1,316.56 for the entire filtered schedule. The control was also concentrated, with 2,497.09 points that month against 1,929.41 overall. These are unweighted sums of correlated trades. The [monthly table](monthly.csv) includes all 49 continuous and 25 reset calendar months, including empty months. No months were excluded.

## Original open → 5% adverse close filter

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 1364|19.206 → 17.229|38.142 → 39.516|0.521 → 0.965|0.521 → 0.355|11.288 → 2.868|15.350 → 3.661
Full|LONG|2453|2451 → 875|22.358 → 20.686|41.820 → 44.343|1.345 → 2.206|1.344 → 0.787|12.111 → 3.176|16.337 → 4.023
Full|SHORT|1251|1251 → 489|13.030 → 11.043|30.935 → 30.879|-1.093 → -1.255|-1.093 → -0.491|14.404 → 6.830|14.822 → 6.864
Earlier|Both|1271|1269 → 464|16.076 → 9.914|39.953 → 41.379|0.297 → 0.241|0.296 → 0.088|6.126 → 2.068|6.048 → 2.131
Recent|Both|2433|2433 → 900|20.838 → 21.000|37.197 → 38.556|0.638 → 1.339|0.638 → 0.495|11.288 → 2.868|15.350 → 3.661
Reset|Both|2447|2447 → 903|20.760 → 21.152|37.229 → 38.649|0.631 → 1.349|0.631 → 0.498|11.288 → 2.868|15.350 → 3.661
Development|Both|1281|1281 → 464|21.155 → 22.845|39.500 → 44.397|1.326 → 2.832|1.326 → 1.026|11.288 → 2.868|15.350 → 3.661
Validation|Both|1166|1166 → 439|20.326 → 19.362|34.734 → 32.574|-0.133 → -0.218|-0.133 → -0.082|4.928 → 1.745|4.624 → 2.347

## 5% adverse close filter minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|-1.977 [-4.758, 0.342]|1.375 [-1.881, 4.258]|0.444 [-0.270, 1.170]|-0.165 [-0.875, 0.561]
Earlier|Both|25|-6.162 [-9.429, -3.111]|1.427 [-2.478, 5.059]|-0.056 [-0.522, 0.364]|-0.208 [-1.151, 0.666]
Recent|Both|25|0.162 [-3.005, 2.512]|1.359 [-3.329, 5.071]|0.700 [-0.334, 1.651]|-0.143 [-1.089, 0.821]
Reset|Both|25|0.392 [-2.694, 2.734]|1.420 [-3.187, 5.096]|0.719 [-0.305, 1.667]|-0.133 [-1.067, 0.824]
Development|Both|13|1.689 [-3.063, 4.263]|4.896 [-2.965, 8.831]|1.507 [-0.320, 2.508]|-0.300 [-1.819, 1.479]
Validation|Both|12|-0.964 [-4.281, 2.359]|-2.160 [-5.987, 1.352]|-0.085 [-0.719, 0.495]|0.051 [-0.406, 0.571]

## Coverage and opportunity cost

Full schedule | Fills | Target / stop / expiry | Positive / flat / negative | Target per eligible | Net per eligible | Gap stops | Peak slots
---|---:|---:|---:|---:|---:|---:|---:
Original | 3,702 | 711 / 2,118 / 873 | 1,412 / 0 / 2,290 | 19.195% | 0.521% | 305 | 211
Retained | 1,364 | 235 / 763 / 366 | 539 / 0 / 825 | 6.344% | 0.355% | 107 | 106
Excluded fills | 2,338 | 476 / 1,355 / 507 | 873 / 0 / 1,465 | 12.851% | 0.165% | 198 | 114

- Of 3,704 keys, 1,364 passed and 2,340 failed including both original skips. Reset retained 903 of 2,447 with no inherited skips. Excluded fills averaged +0.262% net, explaining the loss per original eligible. Full-period longs earned more per fill while shorts lost more.
- Gap stops per fill fell from 8.239% to 7.845%. Mean extra loss per gap rose from 2.225 to 2.370 points. Loss p95/p99 moved from 6.749/12.522% to 6.763/11.376%. Worst loss fell from 30.238% to 28.121%. No dual touches occurred.
- Fills per calendar month fell from 75.55 to 27.84, mean holding time rose from 10.13 to 10.30 sessions and inclusive same-stock overlaps fell from 275 to 18. Smaller drawdowns coincided with much lower exposure.
- Across 42 overlapping panels, 34 missed the target hurdle, 18 had lower positive rates, 16 lost net per fill and 27 lost net per eligible. Neither drawdown proxy worsened by over 10% in any panel. The changes file flags each breach. All bootstrap draws had defined ratios. Undefined statistics such as dual-touch severity are blank.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-049/audit.py research/R-013
(cd research/R-049 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- The full-0 through full-3 and reset-0 through reset-2 CSVs give consecutive session dates and closes, exact returns, directional adverse moves, margins, decisions and paired outcomes. Compute r = (current close − previous close) / previous close at the completed signal. Adverse movement is −r for longs and r for shorts. Require adverse movement ≥ 1/20. No future observation enters eligibility. News and earnings effects were unmeasured. A large move may reflect persistent repricing.
- Convert archived binary64 prices to exact fractions. Independently verify that 20 times the signal close is at most 19 times the previous close for longs or at least 21 times the previous close for shorts. All 6,151 checks agreed, including reconstruction from exported prices. The signed margin is adverse movement minus 1/20 and signed_pct is 100 times the margin. Equality passes. No ties, invalid closes or floating-point classification discrepancies occurred. The largest floating adverse-move error was below 2.71 × 10⁻¹⁷. RCL on 2026-10-06 was nearest in both schedules at 0.000546913 percentage points below the cutoff.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at the actual regular open without extended-hours execution, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to filtered expectancy.
- [Metrics](metrics.csv), [mask counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10049, omitting undefined ratios. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, daily-bar sequencing and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
