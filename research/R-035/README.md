# R-035 · Prior ten-change path efficiency

**The filter improved the target hit rate but missed the return requirement.** Net per fill rose from 0.521% to 0.949%, yet the filter removed 2,098 of 3,702 fills. Those excluded trades averaged +0.194% net. With no replacement entries, net per original opportunity fell from 0.521% to 0.411% (paired change −0.110 percentage points, 95% interval −0.820 to +0.563). No promotion supported.

The target rate rose 3.612 points. Its interval excludes zero but includes improvements below the required two points. The profitable share rose 2.008 points with an interval spanning zero. No panel breached the 10% relative drawdown guard. Lower exposure accompanied the drawdown reduction, and the worst individual trade remained unchanged.

Target uplift exceeded two points in each main cohort by point estimate. The 1,604 retained fills support a descriptive comparison. Reused 2026 validation had 539 fills in just 12 months, with a slightly lower profitable fraction, negative net per fill and uncertain uplift. Shorts remained unprofitable overall. The result does not establish a repeatable gain.

## Original open → prior path efficiency below 0.5

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 1604|19.206 → 22.818|38.142 → 40.150|0.521 → 0.949|0.521 → 0.411|11.288 → 4.116|15.350 → 6.320
Full|LONG|2453|2451 → 1142|22.358 → 25.919|41.820 → 43.345|1.345 → 1.722|1.344 → 0.802|12.111 → 4.493|16.337 → 6.769
Full|SHORT|1251|1251 → 462|13.030 → 15.152|30.935 → 32.251|-1.093 → -0.964|-1.093 → -0.356|14.404 → 5.310|14.822 → 5.444
Earlier|Both|1271|1269 → 526|16.076 → 20.152|39.953 → 43.156|0.297 → 0.816|0.296 → 0.338|6.126 → 2.220|6.048 → 2.244
Recent|Both|2433|2433 → 1078|20.838 → 24.119|37.197 → 38.683|0.638 → 1.013|0.638 → 0.449|11.288 → 4.116|15.350 → 6.320
Reset|Both|2447|2447 → 1084|20.760 → 24.170|37.229 → 38.838|0.631 → 1.024|0.631 → 0.454|11.288 → 4.116|15.350 → 6.320
Development|Both|1281|1281 → 545|21.155 → 25.138|39.500 → 43.119|1.326 → 2.130|1.326 → 0.906|11.288 → 4.116|15.350 → 6.320
Validation|Both|1166|1166 → 539|20.326 → 23.191|34.734 → 34.508|-0.133 → -0.093|-0.133 → -0.043|4.928 → 3.509|4.624 → 3.874

## prior path efficiency below 0.5 minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|3.612 [1.311, 5.551]|2.008 [-0.686, 4.392]|0.427 [-0.098, 0.865]|-0.110 [-0.820, 0.563]
Earlier|Both|25|4.076 [0.619, 7.003]|3.203 [-0.841, 6.586]|0.519 [-0.252, 1.179]|0.041 [-0.608, 0.757]
Recent|Both|25|3.280 [0.201, 5.597]|1.486 [-2.097, 4.338]|0.375 [-0.293, 0.897]|-0.189 [-1.115, 0.793]
Reset|Both|25|3.410 [0.376, 5.716]|1.608 [-1.828, 4.411]|0.394 [-0.255, 0.909]|-0.177 [-1.095, 0.797]
Development|Both|13|3.982 [-2.326, 6.609]|3.619 [-2.541, 6.508]|0.804 [-0.422, 1.260]|-0.419 [-1.917, 1.330]
Validation|Both|12|2.865 [-0.494, 6.797]|-0.226 [-3.148, 3.573]|0.040 [-0.508, 0.722]|0.090 [-0.380, 0.625]

## Full schedule

Measure | Original | Retained | Blocked original fills
---|---:|---:|---:
Target / stop / expiry |711 / 2118 / 873|366 / 907 / 331|345 / 1211 / 542
Positive / flat / negative |1412 / 0 / 2290|644 / 0 / 960|768 / 0 / 1330
Profitable expirations |701|278|423
Target per original eligible (%) |19.195|9.881|9.314
Net per original eligible (%) |0.52090|0.41077|0.11012
Fills per month |75.55|32.73|42.82
Mean sessions held |10.13|9.48|10.63
Adverse gaps / dual touches |305 / 0|129 / 0|176 / 0
Same-stock overlaps / peak slots |275 / 211|44 / 123|119 / 108
95th / 99th percentile loss (%) |6.749 / 12.522|6.865 / 12.513|6.652 / 11.787
Worst net (%) |−30.238|−30.238|−28.121

## Boundary checks

Full had 1,605 passes and 2,099 failures. One original skipped open fell on each side, leaving 1,604 retained and 2,098 blocked fills. Reset had 1,084 passes and 1,363 failures. In both schedules ANET on 2025-03-10 and DXCM on 2026-08-04 tied exactly and failed. No zero paths, missing or invalid prices, or floating classification disagreements occurred.

Closest non-tied ratios were MGM on 2024-08-01 (0.4999997038277889 full) and PCG on 2025-02-03 (0.4999996265711087 reset). Closest nonzero absolute price boundary was 1/524288, positive for CCL on 2023-01-24 and negative for PCG. Only PCG appears in reset.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-035/audit.py research/R-013
(cd research/R-035 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- The full and reset CSV ledgers give zero-based session indices, dates and all 11 adjusted closes from t−11 through t−1. The signal session and later prices are excluded from the filter. D is absolute endpoint displacement and P is the sum of absolute changes. Both sides require P positive and 2D−P strictly negative. Zero paths and ties fail. exact_spread is 2D−P in price units and signed_pct is 100 × (D/P − 0.5). Exact rational binary64 arithmetic determines eligibility. Independently verify the ratio from integer-scaled upward and downward changes and compare with floating math.fsum.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at open, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to filtered expectancy.
- [Metrics](metrics.csv), [mask counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10035, omitting undefined ratios. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, daily-bar sequencing and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
