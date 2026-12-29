# R-032 · Moving SMA20 with a next-session breakeven stop

**The tighter stop reduced the share of losses but lowered net return and increased both full-period drawdowns.** Across 3,702 matched fills, net per original opportunity fell 0.290 percentage points (paired 95% interval −0.632 to −0.014). Target hits fell 9.265 points. No promotion supported.

The rule turned 240 losses flat but also turned 305 profitable trades flat and 38 into losses. The mean negative return improved from −5.286% to −5.090%. The sample includes 1,466 activations, enough for a descriptive comparison. Target rate and net per opportunity fell across the main chronological cohorts, though the reused validation return interval spans zero. There were only 12 validation months.

## Moving target → next-session breakeven

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|47.110 → 37.844|46.515 → 37.250|0.518 → 0.228|0.518 → 0.228|5.547 → 6.575|7.272 → 7.601
Full|LONG|2453|2451 → 2451|50.143 → 39.657|49.776 → 39.331|1.207 → 0.731|1.206 → 0.730|5.445 → 5.953|7.943 → 8.297
Full|SHORT|1251|1251 → 1251|41.167 → 34.293|40.128 → 33.173|-0.831 → -0.756|-0.831 → -0.756|11.640 → 10.933|11.889 → 11.134
Earlier|Both|1271|1269 → 1269|47.833 → 40.110|47.203 → 39.480|0.187 → -0.048|0.187 → -0.048|5.547 → 6.575|6.020 → 6.471
Recent|Both|2433|2433 → 2433|46.732 → 36.663|46.157 → 36.087|0.691 → 0.373|0.691 → 0.373|5.196 → 5.771|7.272 → 7.601
Reset|Both|2447|2447 → 2447|46.710 → 36.698|46.138 → 36.126|0.689 → 0.372|0.689 → 0.372|5.196 → 5.771|7.272 → 7.601
Development|Both|1281|1281 → 1281|50.585 → 39.891|50.273 → 39.578|1.502 → 0.923|1.502 → 0.923|5.196 → 5.771|7.272 → 7.601
Validation|Both|1166|1166 → 1166|42.453 → 33.190|41.595 → 32.333|-0.205 → -0.234|-0.205 → -0.234|3.311 → 3.355|4.499 → 4.378

## next-session breakeven minus moving control, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Flat Δ|Negative Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---|---|---
Full|Both|49|-9.265 [-11.964, -6.968]|-9.265 [-11.914, -6.980]|14.722 [12.031, 17.382]|-5.457 [-6.811, -4.193]|-0.290 [-0.632, -0.014]|-0.290 [-0.632, -0.014]
Earlier|Both|25|-7.723 [-9.667, -5.851]|-7.723 [-9.663, -5.887]|10.717 [8.591, 12.940]|-2.994 [-4.302, -1.616]|-0.236 [-0.412, -0.054]|-0.235 [-0.411, -0.053]
Recent|Both|25|-10.070 [-13.671, -6.851]|-10.070 [-13.593, -6.841]|16.811 [13.358, 19.977]|-6.741 [-8.767, -5.172]|-0.319 [-0.794, 0.093]|-0.319 [-0.794, 0.093]
Reset|Both|25|-10.012 [-13.629, -6.769]|-10.012 [-13.541, -6.773]|16.714 [13.215, 19.910]|-6.702 [-8.736, -5.126]|-0.317 [-0.792, 0.092]|-0.317 [-0.792, 0.092]
Development|Both|13|-10.695 [-16.322, -4.174]|-10.695 [-16.193, -4.235]|16.003 [9.992, 21.290]|-5.308 [-7.329, -4.311]|-0.579 [-1.237, 0.194]|-0.579 [-1.237, 0.194]
Validation|Both|12|-9.262 [-10.151, -8.093]|-9.262 [-10.328, -7.865]|17.496 [14.574, 20.037]|-8.233 [-10.907, -5.300]|-0.028 [-0.188, 0.160]|-0.028 [-0.188, 0.160]

## Full schedule

Measure | Moving control | With adjusted stop
---|---:|---:
Targets / initial stops / adjusted stops / expirations |1744 / 1913 / 0 / 45|1401 / 1615 / 658 / 28
Positive / flat / negative |1722 / 0 / 1980|1379 / 545 / 1778
Negative share |53.485%|48.028%
Negative / flat target exits |28 / 0|24 / 0
95th / 99th percentile loss among losses |6.807% / 12.798%|6.796% / 12.798%
Worst net |−30.238%|−30.238%
Initial / adjusted stop gaps |265 / 0|211 / 113
Dual touches |2|5
Mean sessions held |7.52|6.71
Same-stock overlaps / peak slots |274 / 210|218 / 194

Exit replaced by adjusted stop | Full count | Full Δ per eligible (pp) | Recent count | Recent Δ per eligible (pp)
---|---:|---:|---:|---:
Initial stop |298|+0.38211|227|+0.45503
Target |343|−0.67873|245|−0.77874
Expiry |17|+0.00661|10|+0.00511

Foregone targets outweighed the savings on stops. No additional target occurred. In [R-031](https://github.com/meskalinas23/stock-screener/pull/32) at `898f105314be34ffed9e82139999bb9836be12f8`, the same stop with fixed target reduced expectancy by 0.258 points and improved full drawdowns. Here exit drawdown rose 4.52% relatively. This context uses published figures only.

**All relative drawdown breaches above 10%.** Signal booking rose 18.53% in full and earlier, 11.06% in recent, reset, development and both 2025 panels, 10.78% in validation shorts and both 2026 short panels, and 18.44% in continuous 2024 shorts. The latter also breached exit booking (+14.79%). These panels overlap.

## Timing and execution

First trigger session | All touches | Survived to activate
---|---:|---:
Total |1757|1466
Range reached proposed stop |534|497
Close adverse to proposed stop |27|21
Open strictly beyond trigger |263|171
Initial stop also touched |12|0
Target also touched |279|0
Both existing levels touched |0|0

Flags overlap. Daily bars cannot establish whether the proposed stop was crossed after the trigger. Even the 21 adverse closes among survivors receive no same-day stop. Next-session activation is a proxy with no guaranteed conservative bound. Of 658 adjusted stops, 545 were flat and 113 gapped through the stop, losing 2.457% on average at the regular open. No extended-hours fills are assumed.

[Crossed or equal levels](collisions.csv) affected zero trades and contributed zero in full, recent and reset. Across 25,047 distinct active candidate trade sessions the smallest signed separation was 0.158818 price units. Both levels can still be touched inside one bar. The mechanical stop-first convention would apply even to inverted orders, whose execution as an ordinary bracket could not be assumed.

## Offline reproduction

The assigned branch baseline is the [R-023 moving arm](https://github.com/meskalinas23/stock-screener/tree/a9fe02bae99f1f2f66401f3604f975a5018d4336/research/R-023) at `a9fe02bae99f1f2f66401f3604f975a5018d4336`. Its research directory is inherited unchanged and may appear in the comparison against main. Only research/R-032 was added. Underlying fixed baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this branch checked out, supply research/R-013 from `a5fb9f818bfdde91d6137008bd3b856b6383fc91` and run from the repository root under Python 3.12.16, standard library only.

```sh
python3 research/R-032/audit.py research/R-013 research/R-023
(cd research/R-032 && sha256sum -c outputs.sha256)
```

[Moving input hashes](moving.sha256) cover seven ledgers, five path parts and metrics. Both fixed and moving controls reconciled before evaluation, including 42 panels each and all 28,023 distinct moving path rows. Daily CSVs share identical ticker, signal, side and day keys between schedules. Blank candidate stops indicate an earlier exit.

[R-013 input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled. Independent first-crossing checks reproduced test exits. Two runs matched [output hashes](outputs.sha256).

## Rules and limitations

- Day one uses the original signal SMA20. Before each subsequent session recompute math.fsum of the 20 completed closes through the preceding session divided by 20. Take the greater of entry and mean for longs, the lesser for shorts. Hold fixed intraday. A target at entry loses the round-trip cost. The ledger target column is day one, arm-specific targets are exit levels.

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- At next open E with sign s (+1 long, −1 short), initial stop is E × (1 − 0.05s). The entry session counts as day one. Compare the favorable high or low to exact E × (1 + 0.05s) using rational binary64 inputs. Independently check gross return against 1/20. No floating classification differences. Ledger boundary is the signed margin on first touch or best margin through exit if untouched. Only a surviving first touch permanently changes the stop to E × (1 + 0.001s) from the next session.
- Check active stop first, including dual touches and favorable opening gaps, then the current moving target at its level, then day 20 close. Deduct 0.10 percentage points round trip. No re-entry. Check candidate exits independently against the first adjusted-stop crossing through the moving control exit. [Ledgers and tables](tables.md) summarize both arms. The full and reset CSV ledgers contain session dates, prices, flags and outcomes.
- [Metrics](metrics.csv), [changes](changes.csv), [trigger counts](distribution.csv), [first-touch days](timing.csv), [migrations](migrations.csv) and [paired intervals](intervals.csv). W/L/E denote target, any stop and expiry. Detail separates initial L from adjusted B. P/F/N denote net above +1e−9 pp, within ±1e−9 pp or below −1e−9 pp. Migration pairs read moving control then test. S denotes a skipped open. The three migration classifications describe the same trades. Loss quantiles index sorted magnitudes at floor(p × (n−1)). Overlaps include entries on an earlier same-stock exit day within each schedule. Peak slots include both endpoints. Booked drawdown records net on signal or exit at fixed 1% initial nominal per fill without compounding or marking open positions. Peak exposure exceeds capital, so these are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10032. Correlation across months, overlapping schedules, repeated comparisons on reused history, current-member survivorship, adjusted revisions and inherited gates limit inference. Ideal auction and immediate stop placement, fixed-level liquidity, unavailable intraday and extended-hours paths and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
