# R-046 · Fixed target at the prior five-session high or low

**The prior-week target fails the promotion criteria.** Across 3,702 unchanged fills, target hits fell by 34, a decline of 0.918 percentage points. Even the upper endpoint of the paired 95% interval (+0.798) missed the required +2. Mean net rose by 0.077 points per fill, but the interval spans zero. Net-positive rate rose by 0.405 points and both drawdown proxies increased within the full-sample limit.

Reused 2026 validation saw a 0.172-point decline in target rate and no change in positive rate. Mean net per fill remained negative at −0.140%. The historical return gain did not persist in validation. No promotion, tuning or cohort selection.

## Archived SMA20 → fixed prior five-session extreme with fallback

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 18.287|38.142 → 38.547|0.521 → 0.598|0.521 → 0.598|11.288 → 11.506|15.350 → 15.935
Full|LONG|2453|2451 → 2451|22.358 → 20.645|41.820 → 41.860|1.345 → 1.401|1.344 → 1.400|12.111 → 12.686|16.337 → 17.128
Full|SHORT|1251|1251 → 1251|13.030 → 13.669|30.935 → 32.054|-1.093 → -0.975|-1.093 → -0.975|14.404 → 13.078|14.822 → 13.570
Earlier|Both|1271|1269 → 1269|16.076 → 16.233|39.953 → 40.583|0.297 → 0.364|0.296 → 0.364|6.126 → 5.774|6.048 → 6.323
Recent|Both|2433|2433 → 2433|20.838 → 19.359|37.197 → 37.485|0.638 → 0.721|0.638 → 0.721|11.288 → 11.506|15.350 → 15.935
Reset|Both|2447|2447 → 2447|20.760 → 19.330|37.229 → 37.515|0.631 → 0.712|0.631 → 0.712|11.288 → 11.506|15.350 → 15.930
Development|Both|1281|1281 → 1281|21.155 → 18.579|39.500 → 40.047|1.326 → 1.489|1.326 → 1.489|11.288 → 11.506|15.350 → 15.930
Validation|Both|1166|1166 → 1166|20.326 → 20.154|34.734 → 34.734|-0.133 → -0.140|-0.133 → -0.140|4.928 → 4.634|4.624 → 4.947

## fixed prior five-session extreme with fallback minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|-0.918 [-2.931, 0.798]|0.405 [-0.061, 0.859]|0.077 [-0.054, 0.208]|0.077 [-0.054, 0.208]
Earlier|Both|25|0.158 [-1.093, 1.397]|0.630 [0.000, 1.284]|0.067 [-0.125, 0.221]|0.067 [-0.125, 0.221]
Recent|Both|25|-1.480 [-4.138, 1.026]|0.288 [-0.340, 0.868]|0.082 [-0.082, 0.254]|0.082 [-0.082, 0.254]
Reset|Both|25|-1.430 [-4.102, 1.117]|0.286 [-0.338, 0.862]|0.082 [-0.084, 0.252]|0.082 [-0.084, 0.252]
Development|Both|13|-2.576 [-6.477, 1.862]|0.546 [-0.445, 1.366]|0.163 [-0.145, 0.394]|0.163 [-0.145, 0.394]
Validation|Both|12|-0.172 [-2.187, 1.633]|0.000 [-0.735, 0.808]|-0.008 [-0.122, 0.128]|-0.008 [-0.122, 0.128]

## Where the return change came from

Distance versus original | Fills | Mean change in distance (pp of entry) | Change in hits | Net change per original eligible (pp)
---|---:|---:|---:|---:
Nearer | 1,439 | −3.310 | +122 | +0.006
Farther | 2,261 | +3.786 | −156 | +0.071
Unchanged (fallback) | 2 | 0 | 0 | 0

- Of 122 new hits, 79 replaced time exits and 43 replaced stops. Of 156 lost hits, 130 became time exits and 26 became stops. The 555 trades that reached both targets gained 164.32 percentage points in aggregate. New hits gained 805.13 and lost hits cost 683.64. These are unweighted sums across trades.
- Mean target distance rose from 14.481% to 15.506% of entry and mean reward/risk rose from 2.896 to 3.101. Mean target payout declined from 13.367% to 12.875%. Every target exit remained positive after costs. Profitable time exits increased from 701 to 750, leaving 15 more profitable trades overall.
- Across 42 overlapping panels, 36 missed the target hurdle, five lost positive rate and 11 each lost net per fill and per eligible. Only reset 2024 longs breached the relative drawdown limit, with signal-booked drawdown up 21.93%. See changes.csv for individual breaches.

Full schedule | SMA20 | Prior extreme with fallback
---|---:|---:
Targets / stops / expiries | 711 / 2,118 / 873 | 677 / 2,101 / 924
Positive / flat / negative | 1,412 / 0 / 2,290 | 1,427 / 0 / 2,275
Hits per eligible | 19.195% | 18.278%
Loss p95 / p99 / worst | 6.749% / 12.522% / 30.238% | 6.683% / 12.522% / 30.238%
Gap stops / mean gap net | 305 / −7.325% | 299 / −7.324%
Dual touches | 0 | 1
Fills per month / mean sessions held | 75.55 / 10.13 | 75.55 / 10.24
Inclusive overlaps / peak slots | 275 / 211 | 286 / 226

## Offline reproduction

Start at frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` with the R-046 evidence directory from this PR. Use the unmodified research/R-013 directory from [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` as the input. From the repository root with that directory copied to ./research/R-013, run under Python 3.12.16, standard library only.

```sh
python3 research/R-046/audit.py research/R-013
(cd research/R-046 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled. Independent first-crossing checks reproduced test exits. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- The full-0 through full-5 and reset-0 through reset-3 CSVs record zero-based session indices, all five prior dates and extrema, the selected source date, all ties and paired outcomes. Use the highest high for longs or lowest low for shorts over t−5 through t−1. Exclude the signal and all later bars from this calculation. Select the earliest occurrence. Four continuous and two reset keys had tied extremes.
- Use raw archived binary64 prices without rounding. An independent maximum of direction-adjusted exact fractions (+1 long, −1 short) verified every candidate and source date. At the original next regular open, use the candidate strictly above a long fill or below a short fill. Otherwise retain the original signal SMA20. Two continuous candidates and one reset candidate were adverse. None equaled the fill. Reset had 938 nearer, 1,508 farther and one unchanged target. The original 2:1 gate remains frozen without applying it again to new distances. No cap, size change or breakeven rule.
- Use the fixed target and 5% fill-based stop from entry day through session 20. Stop wins simultaneous touches including favorable opening gaps, the single continuous dual touch lost 5.10%, adverse stop gaps pay the regular open without extended-hours execution, target fills receive no improvement, remaining positions exit at day 20 close. Deduct 0.10 percentage points per round trip.
- [All panels](tables.md), [metrics](metrics.csv), [migrations](distribution.csv), [changes](changes.csv) and [paired intervals](intervals.csv). W/L/E mean target/stop/expiry, decided equals W/(W+L), positive means net above zero. Loss quantiles use floor(p × (n−1)). Overlap counts entries through the previous same-stock exit inclusive across the schedule. Peak slots include both endpoints within each panel. Drawdowns book net on signal or exit date at 1% fixed initial nominal per fill, without compounding or marking open positions. Peak exposure exceeds initial capital. These are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10046. Monthly blocks preserve within-month clustering but miss cross-month dependence. Schedules overlap. Repeated historical comparisons, current-member survivorship, adjusted-data revisions and inherited gates limit inference. Ideal auction execution and immediate protective orders may be unattainable. Daily bars obscure sequencing, fixed-level fills ignore liquidity, and incremental slippage, borrow and financing are omitted. Future holdout untouched.
