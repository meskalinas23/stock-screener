# R-036 · Signal candle wick longer than body

**The filter missed the required two percentage point gain.** The target hit rate rose 0.546 points (95% paired interval −1.121 to +2.066), the profitable fraction fell 2.024 points and net per original opportunity fell 0.398 points. Both booked drawdowns decreased with much less exposure. No reported panel breached the 10% relative drawdown limit. No promotion supported.

Of 3,702 fills, 886 remained. The excluded trades averaged +0.523% net, slightly above the retained +0.515%. Keeping the original schedule and counting blocked trades as zero reduced net per opportunity from 0.521% to 0.123%. The sample supports a descriptive comparison, but the apparent hit-rate gain was concentrated in earlier history. In recent continuous history the gain was only 0.010 points. Reused 2026 validation retained 246 fills, with a lower target rate and a mean loss of 0.489% per fill.

## Original open → directional wick longer than body

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 886|19.206 → 19.752|38.142 → 36.117|0.521 → 0.515|0.521 → 0.123|11.288 → 2.724|15.350 → 4.100
Full|LONG|2453|2451 → 595|22.358 → 23.025|41.820 → 40.168|1.345 → 1.422|1.344 → 0.345|12.111 → 2.927|16.337 → 4.496
Full|SHORT|1251|1251 → 291|13.030 → 13.058|30.935 → 27.835|-1.093 → -1.338|-1.093 → -0.311|14.404 → 4.063|14.822 → 4.118
Earlier|Both|1271|1269 → 320|16.076 → 17.812|39.953 → 40.938|0.297 → 0.593|0.296 → 0.149|6.126 → 1.493|6.048 → 1.442
Recent|Both|2433|2433 → 566|20.838 → 20.848|37.197 → 33.392|0.638 → 0.471|0.638 → 0.110|11.288 → 2.724|15.350 → 4.100
Reset|Both|2447|2447 → 567|20.760 → 20.811|37.229 → 33.157|0.631 → 0.437|0.631 → 0.101|11.288 → 2.724|15.350 → 4.100
Development|Both|1281|1281 → 321|21.155 → 21.495|39.500 → 34.891|1.326 → 1.147|1.326 → 0.287|11.288 → 2.724|15.350 → 4.100
Validation|Both|1166|1166 → 246|20.326 → 19.919|34.734 → 30.894|-0.133 → -0.489|-0.133 → -0.103|4.928 → 2.220|4.624 → 2.016

## directional wick longer than body minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|0.546 [-1.121, 2.066]|-2.024 [-4.177, 0.493]|-0.006 [-0.353, 0.376]|-0.398 [-1.453, 0.528]
Earlier|Both|25|1.737 [-1.448, 4.498]|0.985 [-3.459, 5.027]|0.296 [-0.330, 0.910]|-0.147 [-1.090, 0.742]
Recent|Both|25|0.010 [-2.047, 1.898]|-3.805 [-5.819, -1.354]|-0.167 [-0.601, 0.319]|-0.529 [-2.012, 0.782]
Reset|Both|25|0.051 [-2.015, 1.981]|-4.072 [-6.182, -1.657]|-0.194 [-0.635, 0.288]|-0.529 [-2.001, 0.775]
Development|Both|13|0.340 [-2.103, 3.006]|-4.609 [-6.941, -0.450]|-0.179 [-0.604, 0.584]|-1.038 [-3.263, 1.378]
Validation|Both|12|-0.407 [-3.700, 2.217]|-3.840 [-7.639, -0.967]|-0.357 [-1.146, 0.274]|0.029 [-0.496, 0.599]

## Full schedule

Measure | Original | Retained | Blocked original fills
---|---:|---:|---:
Target / stop / expiry |711 / 2118 / 873|175 / 520 / 191|536 / 1598 / 682
Positive / flat / negative |1412 / 0 / 2290|320 / 0 / 566|1092 / 0 / 1724
Profitable expirations |701|145|556
Target per original eligible (%) |19.195|4.725|14.471
Net per original eligible (%) |0.52090|0.12321|0.39769
Fills per month |75.55|18.08|57.47
Mean sessions held |10.13|9.85|10.22
Adverse gaps / dual touches |305 / 0|66 / 0|239 / 0
Same-stock overlaps / peak slots |275 / 211|22 / 67|153 / 174
95th / 99th percentile loss (%) |6.749 / 12.522|6.652 / 10.892|6.729 / 12.522
Worst net (%) |−30.238|−28.121|−30.238

## Boundary and data checks

Full had 888 passes including both original skipped opens, and 2,816 failures. All three dojis passed. Five exact ties failed (FTNT, WSM, TEL, GIS and EFX). Reset had 567 passes, 1,880 failures, one passing doji and four ties. Neither schedule had a zero range, missing or invalid signal input, negative signal wick or floating mask discrepancy.

In both schedules the closest nonzero price margin was ROL long on 2026-06-03, +1/140737488355328, a pass. Relative to closing price the closest was AMAT on 2025-10-02, −1.28011 × 10⁻¹⁴%, a failure. Rounding could change these classifications. Two archived closes exceeded their highs by one binary64 step, producing negative upper wicks outside the signal bars. The ledgers flag the IP 2023-01-31 short whose SMA window includes 2023-01-20 and the DOC 2023-10-03 long whose post-signal window includes 2023-10-04. Neither anomaly enters the eligibility rule.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-036/audit.py research/R-013
(cd research/R-036 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- At the completed signal close, body B = |C − O|. Compare min(O,C) − L for longs or H − max(O,C) for shorts against B. Require positive range and strictly positive wick minus body, regardless of candle color. A doji therefore needs a positive selected wick. The full and reset ledgers include zero-based session indices, original OHLC, exact rational binary64 lengths, signed price margin (exact_spread) and margin as percent of close (signed_pct). Independently verify twice the margin using integer-scaled O + C − 2L − 3B for longs and 2H − O − C − 3B for shorts. No subsequent prices enter the filter.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at open, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to filtered expectancy.
- [Metrics](metrics.csv), [mask counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10036, omitting undefined ratios. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, and unknown intraday and extended-hours price sequences limit realism. Incremental slippage, borrow and financing are omitted. Future holdout untouched.
