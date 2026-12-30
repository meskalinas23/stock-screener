# R-048 · Prior intraday excursion imbalance

**The filter fails the return-per-eligible and consistency requirements.** The target rate rose 8.168 percentage points on 537 retained trades, but mean net per original eligible signal fell from 0.521% to 0.386%. All four full-sample paired intervals include zero. The target gain was 16.845 points in development and effectively zero in reused 2026 validation. Validation had 25 hits in 123 fills, with mean net falling to −0.254% per fill. No promotion or tuning.

**April 2025 dominates the result.** Signals from 14 trading days that month accounted for 172 of 537 retained fills and 83 of 147 target exits. Their net returns summed to 1,423.88 percentage points out of 1,429.68 across all retained fills. These are unweighted trade sums, with correlated exposure and no portfolio interpretation. The [monthly breakdown](monthly.csv) covers every month with eligible signals. No months were excluded from the test.

## Original open → prior excursion imbalance filter

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 537|19.206 → 27.374|38.142 → 46.741|0.521 → 2.662|0.521 → 0.386|11.288 → 1.527|15.350 → 2.442
Full|LONG|2453|2451 → 400|22.358 → 32.000|41.820 → 52.000|1.345 → 4.119|1.344 → 0.672|12.111 → 0.900|16.337 → 2.657
Full|SHORT|1251|1251 → 137|13.030 → 13.869|30.935 → 31.387|-1.093 → -1.589|-1.093 → -0.174|14.404 → 2.329|14.822 → 2.395
Earlier|Both|1271|1269 → 164|16.076 → 16.463|39.953 → 40.244|0.297 → 0.569|0.296 → 0.073|6.126 → 1.527|6.048 → 1.559
Recent|Both|2433|2433 → 373|20.838 → 32.172|37.197 → 49.598|0.638 → 3.583|0.638 → 0.549|11.288 → 0.965|15.350 → 2.442
Reset|Both|2447|2447 → 373|20.760 → 32.172|37.229 → 49.598|0.631 → 3.583|0.631 → 0.546|11.288 → 0.965|15.350 → 2.442
Development|Both|1281|1281 → 250|21.155 → 38.000|39.500 → 56.400|1.326 → 5.470|1.326 → 1.068|11.288 → 0.816|15.350 → 2.442
Validation|Both|1166|1166 → 123|20.326 → 20.325|34.734 → 35.772|-0.133 → -0.254|-0.133 → -0.027|4.928 → 0.965|4.624 → 1.094

## prior excursion imbalance filter minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|8.168 [-2.776, 14.590]|8.600 [-2.681, 15.102]|2.141 [-0.623, 3.673]|-0.135 [-0.953, 0.731]
Earlier|Both|25|0.388 [-6.959, 8.307]|0.291 [-7.217, 8.033]|0.272 [-1.373, 2.396]|-0.223 [-1.491, 0.900]
Recent|Both|25|11.333 [-3.296, 16.856]|12.401 [-4.062, 18.953]|2.944 [-0.908, 4.356]|-0.089 [-1.163, 1.053]
Reset|Both|25|11.411 [-3.200, 16.930]|12.369 [-4.129, 18.944]|2.952 [-0.905, 4.365]|-0.085 [-1.147, 1.050]
Development|Both|13|16.845 [-4.667, 21.890]|16.900 [-10.217, 25.064]|4.145 [-1.499, 5.657]|-0.258 [-1.998, 1.817]
Validation|Both|12|-0.001 [-6.248, 6.198]|1.038 [-5.866, 6.633]|-0.121 [-1.512, 1.157]|0.106 [-0.458, 0.790]

## Coverage and opportunity cost

Full schedule | Fills | Target / stop / expiry | Positive / flat / negative | Target per eligible | Net per eligible | Gap stops | Peak slots
---|---:|---:|---:|---:|---:|---:|---:
Original | 3,702 | 711 / 2,118 / 873 | 1,412 / 0 / 2,290 | 19.195% | 0.521% | 305 | 211
Retained | 537 | 147 / 269 / 121 | 251 / 0 / 286 | 3.969% | 0.386% | 41 | 102
Excluded fills | 3,165 | 564 / 1,849 / 752 | 1,161 / 0 / 2,004 | 15.227% | 0.135% | 264 | 139

- Of 3,704 original keys, 537 passed and 3,167 failed including both original skipped opens. Reset retained 373 of 2,447 with no inherited skips. The filter retained 14.5% of continuous fills. Excluded fills averaged +0.158% net. Their removal cost 0.135 points per eligible. Full-period longs earned more per fill while shorts lost more.
- Gap stops per fill fell from 8.239% to 7.635%. Mean excess loss per gap fell from 2.225 to 1.961 points. Loss p95/p99 fell from 6.749/12.522% to 6.385/11.607%. Worst loss fell from 30.238% to 14.685%. No dual touches occurred. In validation 15 of 123 retained trades gapped through their stop.
- Monthly fills fell from 75.55 to 10.96, mean holding time fell from 10.13 to 9.84 sessions and inclusive same-stock overlaps fell from 275 to 40. Smaller drawdowns coincided with much lower exposure.
- Across 42 overlapping panels, 19 missed the target hurdle, eight had lower positive rates, 17 lost net per fill and 26 lost net per eligible. Neither drawdown proxy worsened by over 10% in any panel. The changes file flags each breach. All requested combined intervals had 12,000 defined draws. Continuous 2023 shorts had one undefined draw for each fill-based statistic. Undefined ratios are blank.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-048/audit.py research/R-013
(cd research/R-048 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- The full-0 through full-10 and reset-0 through reset-6 CSVs list 14 chronological prior sessions, opens, highs, lows, exact totals, directional margin, reasons and paired outcomes. Over t−14 through t−1, U sums (high − open)/open and D sums (open − low)/open. Require U > D for longs and D > U for shorts. Ties fail. The signal day and later observations never enter the mask. These historical extrema describe movement without implying order or simultaneous tradability.
- Convert archived binary64 inputs to exact fractions. With s = +1 long or −1 short, independently verify s × (U − D) using s times the sum of (high + low − 2 × open)/open. All 6,151 checks agreed, including reconstruction from exported prices. The signed_pct column multiplies the signed margin by 100. No ties, invalid required prices or floating-point classification disagreements. Maximum absolute floating margin error was below 2.52 × 10⁻¹⁶. TPR on 2026-08-13 was closest in both schedules at +0.0000563917061.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at the actual regular open without extended-hours execution, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to filtered expectancy.
- [Metrics](metrics.csv), [mask counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10048, omitting undefined ratios. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, daily-bar sequencing and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
