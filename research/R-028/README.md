# R-028 · Prior true-range contraction

**The filter missed the required 2 percentage point improvement.** Across 3,704 original opportunities it retained 1,201 of 3,702 fills. Target hits per fill fell 0.638 points, the profitable fraction fell 1.339 points and net per opportunity fell 0.441 points. The full-period intervals include zero. Both booked drawdowns improved, alongside a 67.6% reduction in frequency. No reported panel breached the 10% relative drawdown limit.

Reused 2026 validation improved by 3.054 points on target hits, with 432 fills. The target interval still includes zero, and development lost 3.776 points. The broader recent and reset windows both declined. The sample supports a descriptive comparison, but correlated exposures and only 12 validation months limit precision. The 2026 result does not establish a consistent gain. No promotion supported.

## Original open → prior range contraction

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 1201|19.206 → 18.568|38.142 → 36.803|0.521 → 0.245|0.521 → 0.080|11.288 → 3.922|15.350 → 3.403
Full|LONG|2453|2451 → 785|22.358 → 22.293|41.820 → 40.382|1.345 → 1.014|1.344 → 0.324|12.111 → 2.105|16.337 → 1.969
Full|SHORT|1251|1251 → 416|13.030 → 11.538|30.935 → 30.048|-1.093 → -1.205|-1.093 → -0.401|14.404 → 5.902|14.822 → 5.837
Earlier|Both|1271|1269 → 403|16.076 → 14.640|39.953 → 37.469|0.297 → 0.150|0.296 → 0.047|6.126 → 2.896|6.048 → 2.499
Recent|Both|2433|2433 → 798|20.838 → 20.551|37.197 → 36.466|0.638 → 0.294|0.638 → 0.096|11.288 → 3.922|15.350 → 3.403
Reset|Both|2447|2447 → 806|20.760 → 20.596|37.229 → 36.476|0.631 → 0.283|0.631 → 0.093|11.288 → 3.922|15.350 → 3.403
Development|Both|1281|1281 → 374|21.155 → 17.380|39.500 → 35.027|1.326 → -0.159|1.326 → -0.046|11.288 → 3.922|15.350 → 3.403
Validation|Both|1166|1166 → 432|20.326 → 23.380|34.734 → 37.731|-0.133 → 0.666|-0.133 → 0.247|4.928 → 1.903|4.624 → 1.908

## prior range contraction minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|-0.638 [-4.954, 3.052]|-1.339 [-6.548, 3.452]|-0.276 [-1.614, 0.797]|-0.441 [-1.805, 0.664]
Earlier|Both|25|-1.435 [-5.039, 2.451]|-2.484 [-7.645, 2.727]|-0.147 [-1.182, 1.041]|-0.249 [-1.376, 0.731]
Recent|Both|25|-0.287 [-5.906, 4.742]|-0.731 [-7.940, 5.907]|-0.345 [-2.172, 1.108]|-0.542 [-2.472, 1.027]
Reset|Both|25|-0.165 [-5.794, 4.845]|-0.753 [-7.920, 5.808]|-0.347 [-2.166, 1.092]|-0.537 [-2.457, 1.023]
Development|Both|13|-3.776 [-12.268, 5.478]|-4.474 [-14.696, 7.231]|-1.484 [-4.008, 1.189]|-1.372 [-4.214, 1.554]
Validation|Both|12|3.054 [-0.048, 6.367]|2.997 [-0.929, 7.529]|0.799 [0.170, 1.423]|0.379 [-0.050, 0.799]

## Full schedule

Measure | Original | Retained | Blocked original fills
---|---:|---:|---:
Target / stop / expiry |711 / 2118 / 873|223 / 692 / 286|488 / 1426 / 587
Profitable expirations |701|219|482
Net per original eligible (%) |0.52090|0.07953|0.44137
Fills per calendar month |75.55|24.51|51.04
Mean sessions held |10.13|10.25|10.08
Adverse gaps / dual touches |305 / 0|98 / 0|207 / 0
Same-stock overlaps / peak slots |275 / 211|33 / 54|170 / 208
95th / 99th percentile loss (%) |6.749 / 12.522|6.697 / 9.948|6.749 / 12.961
Worst net (%) |−30.238|−18.298|−30.238

The blocked subset contributed most of the original net return. Both skipped opens also failed the mask, giving 2,503 failures but only 2,501 blocked fills. Reset had 806 passes and 1,641 blocked fills. No ties, missing inputs, invalid bars or classification disagreements with floating means. In both schedules the closest boundary was ON short on 2025-05-13. A5 was 2.348000335693359 versus A14 of 2.347857883998326, an exact difference of +1307/9175040, so it failed.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-028/audit.py research/R-013
(cd research/R-028 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- In full-*.csv and reset-*.csv, prior_index and end_index are zero-based frozen session indices t−15 and t−1. Each true range from t−14 to t−1 is the maximum of high minus low and both absolute distances to the previous close. Exclude the signal bar. Require 14 times the last five ranges' sum strictly below five times the full 14 sum, both sides. Exact rational arithmetic uses stored binary64 prices. Independently verified via the span of high, low and previous close and the equivalent comparison against the preceding nine. Floating means use math.fsum. Relation and spread use A5 minus A14, ratio is A5/A14.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at open, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to filtered expectancy.
- [Metrics](metrics.csv), [mask counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10028, omitting undefined ratios. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, daily-bar sequencing and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
