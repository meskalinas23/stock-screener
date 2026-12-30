# R-045 · Prior five-session change in SMA10

**The filter fails the full-sample promotion criteria.** It retained 297 of 3,702 fills (8.02%). The target rate gained 0.996 percentage points against a required 2. Net-positive rate gained 0.579 points, but mean net dropped by 0.419 points per fill and 0.513 points per original eligible signal. All four full-sample intervals include zero. The smaller drawdowns came with much less exposure.

Reused 2026 validation looks stronger, with 25 target hits in 82 fills and +0.741% mean net per fill. The target-rate gain of 10.162 points has a wide interval from −1.351 to +22.813. Development lost 0.980 points of target rate and 0.731 points per fill. The limited retained sample and inconsistent results leave no reliable evidence for promotion. No tuning or cohort selection.

## Original open → prior SMA10 slope filter

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 297|19.206 → 20.202|38.142 → 38.721|0.521 → 0.103|0.521 → 0.008|11.288 → 0.956|15.350 → 1.210
Full|LONG|2453|2451 → 212|22.358 → 22.170|41.820 → 41.509|1.345 → 0.613|1.344 → 0.053|12.111 → 0.722|16.337 → 0.879
Full|SHORT|1251|1251 → 85|13.030 → 15.294|30.935 → 31.765|-1.093 → -1.171|-1.093 → -0.080|14.404 → 1.279|14.822 → 1.211
Earlier|Both|1271|1269 → 102|16.076 → 12.745|39.953 → 36.275|0.297 → -0.862|0.296 → -0.069|6.126 → 0.911|6.048 → 0.928
Recent|Both|2433|2433 → 195|20.838 → 24.103|37.197 → 40.000|0.638 → 0.607|0.638 → 0.049|11.288 → 0.702|15.350 → 0.794
Reset|Both|2447|2447 → 196|20.760 → 24.490|37.229 → 40.306|0.631 → 0.656|0.631 → 0.053|11.288 → 0.702|15.350 → 0.794
Development|Both|1281|1281 → 114|21.155 → 20.175|39.500 → 39.474|1.326 → 0.594|1.326 → 0.053|11.288 → 0.599|15.350 → 0.746
Validation|Both|1166|1166 → 82|20.326 → 30.488|34.734 → 41.463|-0.133 → 0.741|-0.133 → 0.052|4.928 → 0.702|4.624 → 0.794

## prior SMA10 slope filter minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|0.996 [-4.950, 7.325]|0.579 [-6.215, 7.244]|-0.419 [-1.607, 0.762]|-0.513 [-1.924, 0.713]
Earlier|Both|25|-3.331 [-10.453, 3.714]|-3.678 [-15.562, 8.159]|-1.159 [-2.918, 0.466]|-0.366 [-1.731, 0.855]
Recent|Both|25|3.264 [-4.887, 12.461]|2.803 [-5.307, 10.929]|-0.031 [-1.589, 1.541]|-0.590 [-2.479, 1.100]
Reset|Both|25|3.730 [-4.613, 13.141]|3.077 [-5.122, 11.216]|0.025 [-1.550, 1.611]|-0.578 [-2.454, 1.102]
Development|Both|13|-0.980 [-10.900, 11.938]|-0.027 [-11.466, 12.036]|-0.731 [-2.879, 1.762]|-1.273 [-4.134, 1.827]
Validation|Both|12|10.162 [-1.351, 22.813]|6.729 [-5.377, 18.322]|0.873 [-1.008, 2.813]|0.185 [-0.472, 0.948]

## Coverage and opportunity cost

Full schedule | Fills | Target / stop / expiry | Positive / flat / negative | Target per eligible | Net per eligible | Gaps | Peak slots
---|---:|---:|---:|---:|---:|---:|---:
Original | 3,702 | 711 / 2,118 / 873 | 1,412 / 0 / 2,290 | 19.195% | 0.521% | 305 | 211
Retained | 297 | 60 / 171 / 66 | 115 / 0 / 182 | 1.620% | 0.008% | 18 | 20
Excluded fills | 3,405 | 651 / 1,947 / 807 | 1,297 / 0 / 2,108 | 17.576% | 0.513% | 287 | 196

- Of 3,704 original keys, 297 passed and 3,407 failed including both original skips. Reset retained 196 of 2,447 with no skips inherited. The excluded continuous fills averaged +0.558% net and account for the decline in net per eligible.
- Fills per calendar month fell from 75.55 to 6.06, mean holding time from 10.13 to 9.40 sessions and inclusive same-stock overlaps from 275 to 1. There were no dual touches. Mean excess loss per adverse gap fell from 2.225 to 1.676 points. Loss p95/p99 fell from 6.749/12.522% to 5.598/8.395%. Worst loss fell from 30.238% to 14.475%.
- Of 38 panels with fills, 19 missed the target hurdle, 12 lost positive rate and 21 lost mean return per fill. All continuous 2022 panels and reset 2024 shorts had zero filtered fills and undefined per-fill ratios. Net per eligible fell in 23 of 42 panels. Neither drawdown proxy worsened by over 10% in any panel. The changes file includes every period and side.
- All requested combined bootstrap panels had 12,000 defined draws per statistic. Only continuous 2023 shorts had undefined draws, four each for target rate, positive rate and net per fill. Net per eligible remained defined.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-045/audit.py research/R-013
(cd research/R-045 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- The full-0 through full-4 and reset-0 through reset-3 CSVs give 15 prior trading dates and closes in chronological order, both means, direction, exact margin, mask, reasons and paired outcomes. A averages t−10 through t−1 and B averages t−15 through t−6. Require A > B for longs and A < B for shorts. Compute from exact fractions of archived binary64 closes. No tolerance, signal-day price, opening quote or future observation enters the mask.
- With s = +1 long or −1 short, the signed margin is s × (A − B), and signed_pct divides it by B and multiplies by 100. Independently verified ten times the margin against the signed difference between the five incoming and five outgoing closes, also from exported ledgers. No ties, missing inputs or floating-point classification disagreements. Maximum absolute margin error using math.fsum and floating division was 2.73 × 10⁻¹³.
- Closest full boundary was GRMN on 2024-05-01 at +0.00574646 (+0.00421869% of B). Reset minimum absolute difference was CF on 2025-04-08 at +0.00866928. The closest relative reset margin was AIZ on 2025-08-06 at +0.00858241%.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at the actual regular open without extended-hours execution, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to filtered expectancy.
- [Metrics](metrics.csv), [mask counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10045, omitting undefined ratios. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, daily-bar sequencing and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
