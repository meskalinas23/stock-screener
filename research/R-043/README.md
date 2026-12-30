# R-043 · Signal close beyond the previous session’s high or low

**The filter fails the promotion criteria.** It retained 131 of 3,702 fills (3.54%). Target rate fell by 0.885 percentage points against a required gain of 2. Net-positive rate fell by 3.790 points and both return measures turned negative. All four full-sample paired intervals include zero. The smaller drawdowns came with far less exposure.

Reused 2026 validation had 11 target hits in 50 fills. Its 1.674-point gain missed the hurdle, and development had only 3 hits in 31 fills. Across the full period, shorts had 8 hits in 31 fills, with a target-rate change of +12.777 points and a 95% interval of −10.860 to +29.243. This small subgroup cannot establish a repeatable advantage. No tuning, separate side selection or promotion.

## Original open → prior extreme filter

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 131|19.206 → 18.321|38.142 → 34.351|0.521 → -0.074|0.521 → -0.003|11.288 → 1.258|15.350 → 1.250
Full|LONG|2453|2451 → 100|22.358 → 16.000|41.820 → 33.000|1.345 → -0.483|1.344 → -0.020|12.111 → 1.285|16.337 → 1.226
Full|SHORT|1251|1251 → 31|13.030 → 25.806|30.935 → 38.710|-1.093 → 1.246|-1.093 → 0.031|14.404 → 0.464|14.822 → 0.464
Earlier|Both|1271|1269 → 51|16.076 → 19.608|39.953 → 41.176|0.297 → 0.766|0.296 → 0.031|6.126 → 0.374|6.048 → 0.357
Recent|Both|2433|2433 → 80|20.838 → 17.500|37.197 → 30.000|0.638 → -0.610|0.638 → -0.020|11.288 → 0.933|15.350 → 1.012
Reset|Both|2447|2447 → 81|20.760 → 17.284|37.229 → 29.630|0.631 → -0.666|0.631 → -0.022|11.288 → 0.935|15.350 → 1.014
Development|Both|1281|1281 → 31|21.155 → 9.677|39.500 → 19.355|1.326 → -2.657|1.326 → -0.064|11.288 → 0.915|15.350 → 0.994
Validation|Both|1166|1166 → 50|20.326 → 22.000|34.734 → 36.000|-0.133 → 0.569|-0.133 → 0.024|4.928 → 0.501|4.624 → 0.561

## prior extreme filter minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|-0.885 [-10.630, 10.514]|-3.790 [-15.449, 8.202]|-0.595 [-2.757, 1.643]|-0.524 [-1.949, 0.718]
Earlier|Both|25|3.532 [-10.060, 15.605]|1.224 [-15.462, 9.881]|0.470 [-1.823, 1.951]|-0.266 [-1.575, 0.949]
Recent|Both|25|-3.338 [-15.477, 14.511]|-7.197 [-20.971, 12.723]|-1.248 [-3.981, 2.482]|-0.658 [-2.660, 1.081]
Reset|Both|25|-3.476 [-15.479, 14.036]|-7.600 [-21.149, 11.841]|-1.296 [-4.008, 2.328]|-0.653 [-2.638, 1.076]
Development|Both|13|-11.478 [-22.784, 7.568]|-20.146 [-33.344, 4.477]|-3.982 [-6.623, 0.140]|-1.390 [-4.350, 1.796]
Validation|Both|12|1.674 [-13.848, 26.548]|1.266 [-13.242, 27.161]|0.702 [-1.884, 5.339]|0.157 [-0.457, 0.958]

## Coverage and opportunity cost

Full schedule | Fills | Target / stop / expiry | Positive / flat / negative | Target per eligible | Net per eligible | Gaps | Peak slots
---|---:|---:|---:|---:|---:|---:|---:
Original | 3,702 | 711 / 2,118 / 873 | 1,412 / 0 / 2,290 | 19.195% | 0.521% | 305 | 211
Retained | 131 | 24 / 85 / 22 | 45 / 0 / 86 | 0.648% | −0.003% | 6 | 11
Excluded fills | 3,571 | 687 / 2,033 / 851 | 1,367 / 0 / 2,204 | 18.548% | 0.524% | 299 | 210

- Of 3,704 original keys, 132 passed and 3,572 failed. The original CNC skip passed and the LLY skip failed. Neither traded. The reset sample retained 81 of 2,447 with no inherited skips. The excluded full-sample fills averaged +0.543% net, accounting for the decline in return per original eligible signal.
- Fills per calendar month fell from 75.55 to 2.67, mean duration from 10.13 to 8.01 sessions and inclusive same-stock overlaps from 275 to 1. There were no dual touches. Mean excess loss per adverse gap fell from 2.225 to 1.966 points. Loss p95/p99 fell from 6.749/12.522% to 5.187/9.877%. Worst loss fell from 30.238% to 10.044%.
- Of 40 panels with fills, 30 missed the target hurdle, 27 lost positive rate and 26 lost mean return per fill. Short panels for continuous 2022 and reset 2024 had zero filtered fills. Their per-fill ratios are undefined. Net per eligible declined in 26 of 42 panels. Neither drawdown proxy worsened by over 10% in any panel. See changes.csv for individual breaches.
- All four statistics had zero undefined draws for combined full, earlier, recent, reset and validation samples. Development had one undefined draw for each fill-based ratio, four for longs and 1,320 for shorts. Net per eligible remained defined. The intervals file records defined and undefined counts by statistic and panel.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-043/audit.py research/R-013
(cd research/R-043 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- The full-0 through full-3 and reset-0 through reset-2 CSVs give the prior trading date, high, low, signal close, signed threshold and margin, mask decision and paired outcomes. Require the completed close strictly above the prior high for longs or strictly below the prior low for shorts. No rounding, tolerance, signal-day extreme, opening quote or later observation enters the mask.
- With s = +1 for longs and −1 for shorts, independently subtract max(s × prior high, s × prior low) from s × signal close using exact fractions of the binary64 inputs. Every sign agreed. The signed_pct field scales the margin by 100 divided by the unsigned boundary. The sole equality was UAL short on 2024-09-19 and failed. Nearest nonzero price margins were +0.00100040436 for BE on 2024-04-05 in full and −0.01854225994 for BEN on 2025-05-13 in reset. No missing or invalid required inputs.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at the actual regular open without extended-hours execution, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to filtered expectancy.
- [Metrics](metrics.csv), [mask counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10043, omitting undefined ratios. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, daily-bar sequencing and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
