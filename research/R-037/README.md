# R-037 · Fixed initial stop at 7.5% of entry

**The wider stop recovered 119 targets but breached both drawdown limits.** Target hits rose 3.214 percentage points (95% paired interval +2.264 to +4.187), clearing the two-point requirement. The profitable fraction rose 8.968 points. Net per original opportunity improved 0.147 points, with an interval spanning zero (−0.282 to +0.549). Signal and exit drawdown rose 40.47% and 26.15% relatively against a 10% limit. Loss severity also increased. No promotion supported.

The matched 3,702 fills support a descriptive comparison. Target gains exceeded two points in each main combined cohort, but earlier net per trade fell from 0.297% to 0.220%. Full longs improved while shorts lost more. Reused 2026 validation turned slightly positive but both drawdowns increased by over 20%. Its 12 months provide limited evidence.

## 5% stop → 7.5% stop

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 22.420|38.142 → 47.110|0.521 → 0.668|0.521 → 0.668|11.288 → 15.857|15.350 → 19.364
Full|LONG|2453|2451 → 2451|22.358 → 25.867|41.820 → 51.408|1.345 → 1.645|1.344 → 1.644|12.111 → 16.685|16.337 → 20.340
Full|SHORT|1251|1251 → 1251|13.030 → 15.667|30.935 → 38.689|-1.093 → -1.247|-1.093 → -1.247|14.404 → 16.883|14.822 → 17.198
Earlier|Both|1271|1269 → 1269|16.076 → 18.125|39.953 → 47.281|0.297 → 0.220|0.296 → 0.220|6.126 → 6.749|6.048 → 6.648
Recent|Both|2433|2433 → 2433|20.838 → 24.661|37.197 → 47.020|0.638 → 0.902|0.638 → 0.902|11.288 → 15.857|15.350 → 19.364
Reset|Both|2447|2447 → 2447|20.760 → 24.602|37.229 → 47.037|0.631 → 0.891|0.631 → 0.891|11.288 → 15.857|15.350 → 19.364
Development|Both|1281|1281 → 1281|21.155 → 24.980|39.500 → 48.868|1.326 → 1.592|1.326 → 1.592|11.288 → 15.857|15.350 → 19.364
Validation|Both|1166|1166 → 1166|20.326 → 24.185|34.734 → 45.026|-0.133 → 0.121|-0.133 → 0.121|4.928 → 5.988|4.624 → 5.594

## 7.5% stop minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|3.214 [2.264, 4.187]|8.968 [7.078, 10.764]|0.147 [-0.282, 0.550]|0.147 [-0.282, 0.549]
Earlier|Both|25|2.049 [1.230, 2.947]|7.329 [4.788, 10.610]|-0.077 [-0.510, 0.335]|-0.077 [-0.510, 0.334]
Recent|Both|25|3.822 [2.520, 5.035]|9.823 [7.503, 11.863]|0.263 [-0.346, 0.810]|0.263 [-0.346, 0.810]
Reset|Both|25|3.841 [2.554, 5.046]|9.808 [7.502, 11.828]|0.260 [-0.346, 0.802]|0.260 [-0.346, 0.802]
Development|Both|13|3.825 [1.614, 5.846]|9.368 [5.318, 12.889]|0.266 [-0.809, 1.171]|0.266 [-0.809, 1.171]
Validation|Both|12|3.859 [2.828, 4.766]|10.292 [8.435, 12.014]|0.254 [-0.234, 0.659]|0.254 [-0.234, 0.659]

## Full-schedule risk and exposure

Measure | 5% | 7.5%
---|---:|---:
Targets / stops / expirations |711 / 2118 / 873|830 / 1586 / 1286
Positive / flat / negative |1412 / 0 / 2290|1744 / 0 / 1958
Profitable expirations |701|914
Mean net stop |−5.420%|−8.020%
Mean negative return |−5.138%|−6.972%
95th / 99th percentile loss among losses |6.749% / 12.522%|9.803% / 14.475%
Worst net |−30.238%|−30.238%
Adverse gaps / dual touches |305 / 0|267 / 0
Mean sessions held |10.13|12.64
Same-stock overlaps / peak slots |275 / 211|688 / 266
Actual gross reward/risk 25th / median / 75th |2.140 / 2.501 / 3.240|1.426 / 1.668 / 2.160
Fills below 2× reward/risk |546|2546

The original planned 2-to-1 gate used the signal price and 5% stop. It was never reapplied at the opening fill or with the wider stop. Each fill retained the same nominal size and target. Raising initial distance by 50% reduced gross reward per unit of risk to two thirds. No capital reallocation or additional risk management was modeled.

## Where the return changed

Original stop became | Count | Additional holding sessions | Net change per original eligible (pp)
---|---:|---:|---:
Target |119|1087|+0.55258
Expiry |413|4724|+0.66694
Stop |1586|3461|−1.07285

All original targets and expirations kept the same outcome, date and return. No exit moved earlier. In total 1,489 exits moved later, adding 9,272 position-sessions. Net improved on 493 fills and worsened on 1,553. Of the 413 new expirations, 213 were profitable. The extra losses on trades stopped in both arms absorbed most of the gains.

Across 42 overlapping panels, six missed the target uplift and eight had lower net per fill and per eligible. None had a lower profitable share. At least one drawdown guard failed in 35. Average loss and the 95th percentile loss increased in all 42, the 99th increased in 41 and the worst loss deepened in 31. [All panel changes and breach flags](changes.csv) report the individual comparisons. Tail flags identify adverse direction without imposing an extra numerical cutoff.

## Reproduction

Start at frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` with the R-037 evidence directory from this PR. Use the unmodified research/R-013 directory from [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` as the input. From the repository root with that directory copied to ./research/R-013, run under Python 3.12.16, standard library only.

```sh
python3 research/R-037/audit.py research/R-013
(cd research/R-037 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled. Independent first-crossing checks reproduced test exits. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- The full and reset ledgers preserve actual opening fill E, side sign s (+1 long, −1 short), and fixed original signal SMA20. Set the stop once as E × (1 − s × distance), using binary64 for both 0.05 and 0.075. Stop takes priority on dual touches. An adverse gap fills at the actual regular open. No extended-hours stop execution or favorable gap target improvement. Otherwise close on day 20. Deduct 0.10 percentage points round trip. The first session is the entry session.
- Compared with exact rational decimal thresholds, the binary64 product differed from the nearest representable stop on 1,115 control and 1,098 wider fills in full (728 and 724 reset). Neither schedule had any open or adverse extreme exactly at the operative stop or any resulting hit or gap classification difference. Per-key round_error is operative minus exact. [Reward/risk and boundary counts](distribution.csv) use lower order statistics.
- [All panels](tables.md), [metrics](metrics.csv), [migrations](migrations.csv), [changes](changes.csv) and [paired intervals](intervals.csv). W/L/E mean target/stop/expiry, decided equals W/(W+L), positive means net above zero. Loss quantiles use floor(p × (n−1)). Overlap counts entries through the previous same-stock exit inclusive across the schedule. Peak slots include both endpoints within each panel. Drawdowns book net on signal or exit date at 1% fixed initial nominal per fill, without compounding or marking open positions. Peak exposure exceeds initial capital. These are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10037. Monthly blocks preserve within-month clustering but miss cross-month dependence. Schedules overlap. Repeated historical comparisons, current-member survivorship, adjusted-data revisions and inherited gates limit inference. Ideal auction execution and immediate protective orders may be unattainable. Daily bars obscure sequencing, fixed-level fills ignore liquidity, and incremental slippage, borrow and financing are omitted. Future holdout untouched.
