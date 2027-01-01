# R-047 · Prior intraday versus overnight movement

**The filter misses the target-rate requirement.** Across 3,258 retained fills, target rate rose 0.561 percentage points. The upper endpoint of the paired 95% interval was +1.363, below the required +2. Positive rate improved by 0.901 points, mean net by 0.094 points per fill and 0.021 per eligible signal. All four intervals include zero.

The target gain was 1.155 points in development and −0.023 points in reused 2026 validation. Validation retained 990 of 1,166 fills, with 201 target exits. Mean net remained negative at −0.101% per fill. The earlier period also lost 0.065 points per fill. The gains were inconsistent across periods and the evidence does not support promotion. No tuning or subgroup selection.

## Original open → prior intraday dominance filter

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3258|19.206 → 19.767|38.142 → 39.042|0.521 → 0.616|0.521 → 0.542|11.288 → 10.883|15.350 → 14.002
Full|LONG|2453|2451 → 2170|22.358 → 22.949|41.820 → 42.903|1.345 → 1.459|1.344 → 1.290|12.111 → 11.316|16.337 → 14.777
Full|SHORT|1251|1251 → 1088|13.030 → 13.419|30.935 → 31.342|-1.093 → -1.065|-1.093 → -0.927|14.404 → 12.043|14.822 → 12.409
Earlier|Both|1271|1269 → 1146|16.076 → 16.667|39.953 → 40.227|0.297 → 0.232|0.296 → 0.209|6.126 → 5.934|6.048 → 5.661
Recent|Both|2433|2433 → 2112|20.838 → 21.449|37.197 → 38.400|0.638 → 0.824|0.638 → 0.715|11.288 → 10.883|15.350 → 14.002
Reset|Both|2447|2447 → 2124|20.760 → 21.375|37.229 → 38.512|0.631 → 0.826|0.631 → 0.717|11.288 → 10.883|15.350 → 14.002
Development|Both|1281|1281 → 1134|21.155 → 22.310|39.500 → 41.182|1.326 → 1.634|1.326 → 1.447|11.288 → 10.883|15.350 → 14.002
Validation|Both|1166|1166 → 990|20.326 → 20.303|34.734 → 35.455|-0.133 → -0.101|-0.133 → -0.085|4.928 → 3.138|4.624 → 4.504

## prior intraday dominance filter minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|0.561 [-0.202, 1.363]|0.901 [-0.109, 1.992]|0.094 [-0.093, 0.293]|0.021 [-0.114, 0.174]
Earlier|Both|25|0.591 [-0.273, 1.602]|0.274 [-0.552, 1.202]|-0.065 [-0.265, 0.090]|-0.087 [-0.280, 0.060]
Recent|Both|25|0.610 [-0.499, 1.743]|1.203 [-0.288, 2.749]|0.186 [-0.090, 0.474]|0.077 [-0.106, 0.299]
Reset|Both|25|0.615 [-0.483, 1.740]|1.283 [-0.221, 2.839]|0.195 [-0.081, 0.483]|0.086 [-0.096, 0.308]
Development|Both|13|1.155 [-0.343, 2.958]|1.681 [-0.519, 4.762]|0.309 [-0.070, 0.824]|0.121 [-0.087, 0.514]
Validation|Both|12|-0.023 [-1.106, 1.140]|0.720 [-0.682, 1.973]|0.032 [-0.212, 0.258]|0.047 [-0.225, 0.336]

## Coverage, opportunity cost and gap risk

Full schedule | Fills | Target / stop / expiry | Positive / flat / negative | Target per eligible | Net per eligible | Gap stops | Peak slots
---|---:|---:|---:|---:|---:|---:|---:
Original | 3,702 | 711 / 2,118 / 873 | 1,412 / 0 / 2,290 | 19.195% | 0.521% | 305 | 211
Retained | 3,258 | 644 / 1,847 / 767 | 1,272 / 0 / 1,986 | 17.387% | 0.542% | 267 | 202
Excluded fills | 444 | 67 / 271 / 106 | 140 / 0 / 304 | 1.809% | −0.021% | 38 | 35

- Of 3,704 original keys, 3,258 passed and 446 failed including both original skipped opens. Reset retained 2,124 of 2,447 with no inherited skips. Excluded continuous fills averaged −0.172% net. Removing them raised return per eligible while sacrificing 67 target hits. Full-period longs earned less per eligible despite higher mean per fill, and shorts remained unprofitable.
- Gap stops per fill barely changed, from 8.239% to 8.195%. Mean excess loss per gap fell from 2.225 to 2.165 points. Loss p95/p99 fell from 6.749/12.522% to 6.697/11.761%. Worst loss remained 30.238%. Validation gap incidence fell from 8.062% to 7.475%. A lower count partly reflects fewer fills. No dual touches occurred.
- Monthly fills fell from 75.55 to 66.49, mean holding time rose from 10.13 to 10.25 sessions and inclusive same-stock overlaps fell from 275 to 221.
- Across 42 overlapping panels, 40 missed the target hurdle, three had lower positive rates, nine lost net per fill and ten lost net per eligible. Neither drawdown proxy worsened by over 10% in any panel. The changes file flags each breach. All bootstrap draws had defined ratios. Undefined statistics elsewhere, such as severity with no dual touches, are blank.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-047/audit.py research/R-013
(cd research/R-047 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- The full-0 through full-10 and reset-0 through reset-6 CSVs list 15 prior sessions, opens and closes in chronological order, exact totals, signed margin, comparison, reasons and paired outcomes. For k from t−14 through t−1, A sums |C[k]/O[k] − 1| and B sums |O[k]/C[k−1] − 1|. The oldest close supplies the first overnight denominator. Both sides require A > B. No signal or future price enters the filter.
- Compute exact fractions of archived binary64 prices. Independently sum absolute price differences divided by the open or previous close respectively. Both implementations agreed on all 6,151 keys. Recomputing from exported prices verified the decisions. The signed difference is A − B and signed_pct is 100 times this difference. There were no ties, invalid inputs or floating-point mask disagreements. Maximum absolute floating margin error was below 9.65 × 10⁻¹⁶. CAH on 2025-11-06 was closest in both schedules at +0.0000128925086.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at the actual regular open without extended-hours execution, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to filtered expectancy.
- [Metrics](metrics.csv), [mask counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10047, omitting undefined ratios. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, daily-bar sequencing and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
