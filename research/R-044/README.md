# R-044 · Fixed 20-session range midpoint

**The midpoint produced more target hits but failed both return safeguards.** Across 3,702 unchanged fills, target rate rose 8.212 percentage points and net-positive rate rose 1.729 points. Mean net fell 0.146 points per fill and per eligible signal. Both return intervals include zero. The estimated loss of expectancy precludes promotion under the assigned criteria.

Reused 2026 validation gained 6.175 points in target rate. Its 0.060-point improvement in net per fill was uncertain and the result remained negative at −0.072%. Long validation signal-booked drawdown worsened 10.35% relative to control. The development sample lost 0.512 points per fill. No tuning or cohort selection.

## Archived SMA20 → fixed midpoint with fallback

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 27.418|38.142 → 39.870|0.521 → 0.375|0.521 → 0.375|11.288 → 10.471|15.350 → 13.859
Full|LONG|2453|2451 → 2451|22.358 → 30.641|41.820 → 43.207|1.345 → 1.057|1.344 → 1.056|12.111 → 11.213|16.337 → 14.618
Full|SHORT|1251|1251 → 1251|13.030 → 21.103|30.935 → 33.333|-1.093 → -0.960|-1.093 → -0.960|14.404 → 12.690|14.822 → 12.967
Earlier|Both|1271|1269 → 1269|16.076 → 25.926|39.953 → 42.002|0.297 → 0.336|0.296 → 0.336|6.126 → 5.395|6.048 → 5.740
Recent|Both|2433|2433 → 2433|20.838 → 28.196|37.197 → 38.759|0.638 → 0.396|0.638 → 0.396|11.288 → 10.471|15.350 → 13.859
Reset|Both|2447|2447 → 2447|20.760 → 28.116|37.229 → 38.782|0.631 → 0.391|0.631 → 0.391|11.288 → 10.471|15.350 → 13.859
Development|Both|1281|1281 → 1281|21.155 → 29.586|39.500 → 40.906|1.326 → 0.814|1.326 → 0.814|11.288 → 10.471|15.350 → 13.859
Validation|Both|1166|1166 → 1166|20.326 → 26.501|34.734 → 36.449|-0.133 → -0.072|-0.133 → -0.072|4.928 → 5.073|4.624 → 4.442

## fixed midpoint with fallback minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|8.212 [6.492, 10.012]|1.729 [1.185, 2.328]|-0.146 [-0.510, 0.129]|-0.146 [-0.509, 0.129]
Earlier|Both|25|9.850 [7.787, 12.093]|2.049 [1.329, 2.794]|0.039 [-0.109, 0.196]|0.039 [-0.109, 0.196]
Recent|Both|25|7.357 [5.004, 9.790]|1.562 [0.860, 2.354]|-0.243 [-0.740, 0.156]|-0.243 [-0.740, 0.156]
Reset|Both|25|7.356 [5.016, 9.778]|1.553 [0.855, 2.345]|-0.239 [-0.735, 0.156]|-0.239 [-0.735, 0.156]
Development|Both|13|8.431 [4.640, 11.804]|1.405 [0.306, 2.726]|-0.512 [-1.208, 0.182]|-0.512 [-1.208, 0.182]
Validation|Both|12|6.175 [4.247, 8.445]|1.715 [0.945, 2.559]|0.060 [-0.125, 0.258]|0.060 [-0.125, 0.258]

## Why more hits earned less

Distance versus original | Fills | Mean change in distance (pp of entry) | Change in hits | Net change per original eligible (pp)
---|---:|---:|---:|---:
Nearer | 3,254 | −3.561 | +328 | −0.104
Farther | 445 | +2.005 | −24 | −0.042
Unchanged (fallback) | 3 | 0 | 0 | 0

- Of 328 new target hits, 267 replaced expiries and 61 replaced stops. Of 24 lost hits, 14 became expiries and 10 became stops. On 687 trades that reached both targets, the payout reduction totaled 1,707.02 percentage points across trades. Gains on new hits totaled 1,462.33 points and lost hits cost 295.70 points. These unweighted sums explain the net change, with no portfolio interpretation.
- Mean target distance fell from 14.481% to 11.592% of entry, mean reward/risk from 2.896 to 2.318 and mean net target payout from 13.367% to 10.414%. Every target exit remained net positive. Only 64 additional fills were profitable despite 304 more hits.
- Of 42 overlapping panels, only the 2022 continuous short slice missed the target hurdle. Positive rate fell in reset 2024 combined and long. Both return measures fell in 24 panels each. Drawdown breached the relative 10% limit in six panels covering continuous 2022 combined and long, reset 2024 long and the same 2026 longs in validation and both annual schedules. See changes.csv for each comparison.

Full schedule | SMA20 | Midpoint with fallback
---|---:|---:
Targets / stops / expiries | 711 / 2,118 / 873 | 1,015 / 2,067 / 620
Positive / flat / negative | 1,412 / 0 / 2,290 | 1,476 / 0 / 2,226
Hits per eligible | 19.195% | 27.403%
Loss p95 / p99 / worst | 6.749% / 12.522% / 30.238% | 6.683% / 11.787% / 30.238%
Gap stops / mean gap net | 305 / −7.325% | 289 / −7.298%
Dual touches | 0 | 6
Fills per month / mean sessions held | 75.55 / 10.13 | 75.55 / 8.97
Inclusive overlaps / peak slots | 275 / 211 | 275 / 204

## Offline reproduction

Start at frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` with the R-044 evidence directory from this PR. Use the unmodified research/R-013 directory from [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` as the input. From the repository root with that directory copied to ./research/R-013, run under Python 3.12.16, standard library only.

```sh
python3 research/R-044/audit.py research/R-013
(cd research/R-044 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled. Independent first-crossing checks reproduced test exits. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- The full-0 through full-4 and reset-0 through reset-2 CSVs record zero-based session indices, dates and paired outcomes. At the completed signal, use the highest high and lowest low over t−19 through t, earliest date on ties. Freeze their arithmetic midpoint. At the original next regular open use that midpoint only above a long fill or below a short fill. Otherwise retain the signal SMA20. Three full-sample midpoints were adverse and none equal to entry. Reset had 2,106 nearer and 341 farther targets with no fallbacks. The original 2:1 gate remains frozen without applying it again to new distances. No cap or breakeven rule.
- Using exact fractions of archived binary64 inputs, verify (high + low)/2 independently as low + (high − low)/2. The floating result matched the nearest binary64 value. Rounding affected 1,318 continuous and 881 reset values by at most 1.14 × 10⁻¹³ price units. No entry-side decision or operative midpoint touch changed. Signed differences use +1 long and −1 short. No imputation or tick rounding.
- Use the fixed target and 5% fill-based stop from entry day through session 20. Stop wins simultaneous touches including favorable opening gaps, all six continuous dual touches lost 5.10% each, adverse stop gaps pay the regular open without extended-hours execution, target fills receive no improvement, remaining positions exit at day 20 close. Deduct 0.10 percentage points per round trip.
- [All panels](tables.md), [metrics](metrics.csv), [migrations](distribution.csv), [changes](changes.csv) and [paired intervals](intervals.csv). W/L/E mean target/stop/expiry, decided equals W/(W+L), positive means net above zero. Loss quantiles use floor(p × (n−1)). Overlap counts entries through the previous same-stock exit inclusive across the schedule. Peak slots include both endpoints within each panel. Drawdowns book net on signal or exit date at 1% fixed initial nominal per fill, without compounding or marking open positions. Peak exposure exceeds initial capital. These are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10044. Monthly blocks preserve within-month clustering but miss cross-month dependence. Schedules overlap. Repeated historical comparisons, current-member survivorship, adjusted-data revisions and inherited gates limit inference. Ideal auction execution and immediate protective orders may be unattainable. Daily bars obscure sequencing, fixed-level fills ignore liquidity, and incremental slippage, borrow and financing are omitted. Future holdout untouched.
