# R-030 · Fixed linearly weighted 20-session target

**More targets were hit, but net return per original opportunity declined.** With 3,702 identical fills, target probability rose 6.591 percentage points and the profitable fraction rose 2.107 points. Both exceeded their thresholds. Net per opportunity fell 0.054 points (95% paired interval −0.245 to +0.187). The estimate fails the no-decline requirement, though the interval includes zero. No promotion supported.

The gain in hits persisted across earlier, recent, reset and reused 2026 cohorts. Net returns weakened in each, including a decline from −0.133% to −0.275% in reused validation. The matched sample supports a descriptive comparison. Overlap and just 12 validation months limit inference. Both full drawdowns improved. The only relative drawdown breach was signal booking in the partial 2024 reset long panel, up 27.64% from 0.125% to 0.160% across 71 fills.

## Archived SMA20 → fixed WMA20 with fallback

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 25.797|38.142 → 40.249|0.521 → 0.468|0.521 → 0.467|11.288 → 8.132|15.350 → 12.237
Full|LONG|2453|2451 → 2451|22.358 → 29.498|41.820 → 43.778|1.345 → 1.227|1.344 → 1.226|12.111 → 9.135|16.337 → 13.348
Full|SHORT|1251|1251 → 1251|13.030 → 18.545|30.935 → 33.333|-1.093 → -1.021|-1.093 → -1.021|14.404 → 13.427|14.822 → 13.964
Earlier|Both|1271|1269 → 1269|16.076 → 23.247|39.953 → 41.686|0.297 → 0.249|0.296 → 0.249|6.126 → 5.718|6.048 → 6.050
Recent|Both|2433|2433 → 2433|20.838 → 27.127|37.197 → 39.499|0.638 → 0.581|0.638 → 0.581|11.288 → 8.132|15.350 → 12.237
Reset|Both|2447|2447 → 2447|20.760 → 27.135|37.229 → 39.518|0.631 → 0.579|0.631 → 0.579|11.288 → 8.132|15.350 → 12.237
Development|Both|1281|1281 → 1281|21.155 → 27.947|39.500 → 42.077|1.326 → 1.356|1.326 → 1.356|11.288 → 8.132|15.350 → 12.237
Validation|Both|1166|1166 → 1166|20.326 → 26.244|34.734 → 36.707|-0.133 → -0.275|-0.133 → -0.275|4.928 → 4.734|4.624 → 4.666

## fixed WMA20 with fallback minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|6.591 [5.462, 7.811]|2.107 [1.141, 3.382]|-0.054 [-0.245, 0.187]|-0.054 [-0.245, 0.187]
Earlier|Both|25|7.171 [5.099, 9.320]|1.734 [0.984, 2.562]|-0.047 [-0.196, 0.095]|-0.047 [-0.196, 0.095]
Recent|Both|25|6.289 [4.965, 7.730]|2.302 [0.909, 4.204]|-0.057 [-0.328, 0.303]|-0.057 [-0.328, 0.303]
Reset|Both|25|6.375 [5.019, 7.839]|2.289 [0.906, 4.180]|-0.052 [-0.322, 0.306]|-0.052 [-0.322, 0.306]
Development|Both|13|6.792 [4.642, 9.192]|2.576 [0.286, 5.905]|0.031 [-0.412, 0.652]|0.031 [-0.412, 0.652]
Validation|Both|12|5.918 [4.496, 7.450]|1.973 [1.091, 2.915]|-0.143 [-0.334, 0.065]|-0.143 [-0.334, 0.065]

## Why the payout fell

Full schedule | Archived | Weighted
---|---:|---:
Targets / stops / expirations |711 / 2118 / 873|955 / 2051 / 696
Profitable expirations |701|535
Average gross target distance |14.481%|11.846%
Mean net on target |13.367%|10.744%
Mean sessions held |10.13|9.27
Adverse gaps / dual touches |305 / 0|290 / 3
Same-stock overlaps / peak slots |275 / 211|276 / 209
95th / 99th percentile loss magnitude among losses |6.749% / 12.522%|6.652% / 11.787%
Worst expiry / worst trade |−4.594% / −30.238%|−4.594% / −30.238%

The target moved nearer on 3,509 fills and farther on 186. Seven adverse weighted prices kept the original target. Reset counts were 2,307 nearer, 136 farther and four unchanged fallbacks. No ties, rounding fallbacks, exact versus floating classification differences or nonpositive target exits occurred. The closest signed favorable margins to entry were CVNA on 2023-01-24 (+0.06185709 full) and INTC on 2025-10-13 (+0.49400017 reset). The archived SMA matched math.fsum divided by 20 exactly. Maximum absolute deviation from the rational mean was 1.82 × 10⁻¹³.

Across 957 changed payouts, 256 changed exit type. Of 711 original targets, 705 remained targets, four became stops and two expired. Those 711 gave up 1,839.70 summed percentage points before offsetting improvements, or 1,809.43 net. The 250 new hits (71 former stops and 179 expirations) added 1,610.78 points over their original outcomes. The difference of −198.65 divided by 3,704 eligible keys gives the net decline above. These sums compare equal-sized trades and do not represent portfolio returns.

## Offline reproduction

Start at frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` with the R-030 evidence directory from this PR. Use the unmodified research/R-013 directory from [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` as the input. From the repository root with that directory copied to ./research/R-013, run under Python 3.12.16, standard library only.

```sh
python3 research/R-030/audit.py research/R-013
(cd research/R-030 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled. Independent first-crossing checks reproduced test exits. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- In full-*.csv and reset-*.csv, indices are zero-based into frozen sessions, start through signal inclusive. Weight the 20 adjusted closes from oldest to newest by 1 through 20 and divide the sum by 210 using exact rationals of stored binary64 inputs. Independently sum the 20 trailing sums, where close j appears j times. Record exact_wma as a reduced fraction and round once to nearest binary64. Require both prices strictly favorable relative to the actual next open or retain the archived mean. signed_gap and comparison signs are side-adjusted, positive favorable. No entry retest. Use the fixed target and 5% fill-based stop from entry day through session 20. Stop wins simultaneous touches including favorable opening gaps, adverse stop gaps pay the open, target fills receive no improvement, remaining positions exit at day 20 close. Deduct 0.10 percentage points per round trip.
- [All panels](tables.md), [metrics](metrics.csv), [migrations](distribution.csv), [changes](changes.csv) and [paired intervals](intervals.csv). W/L/E mean target/stop/expiry, decided equals W/(W+L), positive means net above zero. Loss quantiles use floor(p × (n−1)). Overlap counts entries through the previous same-stock exit inclusive across the schedule. Peak slots include both endpoints within each panel. Drawdowns book net on signal or exit date at 1% fixed initial nominal per fill, without compounding or marking open positions. Peak exposure exceeds initial capital. These are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10030. Monthly blocks preserve within-month clustering but miss cross-month dependence. Schedules overlap. Repeated historical comparisons, current-member survivorship, adjusted-data revisions and inherited gates limit inference. Ideal auction execution and immediate protective orders may be unattainable. Daily bars obscure sequencing, fixed-level fills ignore liquidity, and incremental slippage, borrow and financing are omitted. Future holdout untouched.
