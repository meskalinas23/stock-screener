# R-055 · Signal-candle stop bounded at 5% to 7.5%

**The hypothesis fails.** Target hits rose 0.675 percentage points overall and 0.343 points in reused 2026 validation. Both fell short of the required one point. Profitable rates rose, but validation net per fill and per original opportunity declined by 0.048 points. Both full and validation net intervals span zero. The 95th percentile loss exceeded the allowed deterioration in both periods. No reliable case for changing the original stop.

## Original 5% stop → bounded stop

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 19.881|38.142 → 39.276|0.521 → 0.567|0.521 → 0.567|11.288 → 11.908|15.350 → 15.309
Full|LONG|2453|2451 → 2451|22.358 → 23.256|41.820 → 43.329|1.345 → 1.423|1.344 → 1.421|12.111 → 12.590|16.337 → 16.135
Full|SHORT|1251|1251 → 1251|13.030 → 13.269|30.935 → 31.335|-1.093 → -1.108|-1.093 → -1.108|14.404 → 14.687|14.822 → 15.118
Earlier|Both|1271|1269 → 1269|16.076 → 16.391|39.953 → 40.662|0.297 → 0.309|0.296 → 0.308|6.126 → 6.028|6.048 → 6.491
Recent|Both|2433|2433 → 2433|20.838 → 21.702|37.197 → 38.553|0.638 → 0.702|0.638 → 0.702|11.288 → 11.908|15.350 → 15.309
Reset|Both|2447|2447 → 2447|20.760 → 21.618|37.229 → 38.578|0.631 → 0.694|0.631 → 0.694|11.288 → 11.908|15.350 → 15.309
Development|Both|1281|1281 → 1281|21.155 → 22.482|39.500 → 41.608|1.326 → 1.490|1.326 → 1.490|11.288 → 11.908|15.350 → 15.309
Validation|Both|1166|1166 → 1166|20.326 → 20.669|34.734 → 35.249|-0.133 → -0.181|-0.133 → -0.181|4.928 → 4.787|4.624 → 4.549

## bounded stop minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|0.675 [0.174, 1.293]|1.135 [0.394, 2.082]|0.046 [-0.057, 0.165]|0.046 [-0.057, 0.165]
Earlier|Both|25|0.315 [0.073, 0.626]|0.709 [0.284, 1.165]|0.012 [-0.063, 0.092]|0.012 [-0.063, 0.092]
Recent|Both|25|0.863 [0.118, 1.692]|1.356 [0.274, 2.662]|0.064 [-0.085, 0.228]|0.064 [-0.085, 0.228]
Reset|Both|25|0.858 [0.117, 1.682]|1.349 [0.272, 2.650]|0.063 [-0.086, 0.226]|0.063 [-0.086, 0.226]
Development|Both|13|1.327 [0.000, 2.532]|2.108 [0.168, 4.000]|0.164 [-0.092, 0.401]|0.164 [-0.092, 0.401]
Validation|Both|12|0.343 [0.000, 0.883]|0.515 [0.000, 1.024]|-0.048 [-0.149, 0.022]|-0.048 [-0.149, 0.022]

## Stops and realized outcomes

Period | At 5% | Between bounds | At 7.5% | Stop to target | Stop to expiry | Test gaps beyond planned stop | Gross loss above 7.5%, original → test
---|---:|---:|---:|---:|---:|---:|---:
Full | 3268 | 260 | 174 | 25 | 24 | 304 | 72 → 86
Reset | 2138 | 182 | 127 | 21 | 15 | 187 | 44 → 54
Validation | 1019 | 89 | 58 | 4 | 4 | 92 | 29 → 35

- Mean planned distance rose to 5.189% overall. All original targets and expiries retained their outcomes. Full target/stop/expiry counts changed from 711/2,118/873 to 736/2,069/897. Stops that became targets added 406.46 summed return points and those that expired added 184.92. Trades stopped in both arms lost an additional 419.93 points. In validation that additional loss was 143.35 points against only 87.00 recovered. Sums are unweighted across fills.
- Full and validation net loss p95 rose from 6.749% and 6.683% to 7.600%, relative increases of 12.61% and 13.72%. Loss p99 rose 1.50% overall and was unchanged in validation. Neither booked drawdown worsened more than 10%. Full signal DD rose 5.49% relative, exit DD fell 0.26%, and both declined in validation.
- Full stop gaps went from 305 to 304. Mean test gap return was −7.51%. Twelve capped trades gapped through the stop. Worst net losses remained 30.24% overall and 19.48% in validation. The cap limits planned risk only. No simultaneous stop and target touches in either arm of the full or validation panels. Rare extremes and correlated gaps make tail estimates uncertain.
- [Monthly evidence](monthly.csv) shows April 2025 alone contributed 13 of 25 extra full targets and 205.48 of 171.46 summed incremental return points. Frequency stayed at 75.55 fills per calendar month including two empty months. Average holding rose from 10.13 to 10.35 sessions, inclusive same-stock overlaps from 275 to 288 and peak slots from 211 to 235.

## Offline reproduction

Use original baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-055 directory. Copy the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` to research/R-013. From the repository root under Python 3.12.16, standard library only, run

```sh
python3 research/R-055/audit.py research/R-013
(cd research/R-055 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, coverage of 503 frozen current names, 88,512 distinct bars for 454 represented stocks and all 6,151 schedule keys. Preserved archived closes one binary64 step above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled original entries, outcomes, exits, prices, net and 42 control panels. Independently checked first crossings and stop bounds. Two runs matched [output hashes](outputs.sha256).

## Timing, bias and limitations

- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18. Recent and separately reset 504-session histories start 2024-12-16. Earlier ends before that date. Reset development ends December 2025. Validation reuses 2026. Preserve original gates, 25-session split/end purges, two full skips and all fills. No replacement, new eligibility gate, resizing, tuning, regime or holdout use.
- At next regular open E compute D as (E − completed signal low)/E long or (completed signal high − E)/E short. Clamp to [0.05, 0.075]. Freeze E times one minus that distance long or one plus it short, reusing the exact original stop at 5%. Use unrounded binary64 arithmetic. Keep fixed signal SMA20, stop priority on dual touches, adverse gaps at regular open, target without price improvement, expiry at session 20 close and 0.10 percentage point total cost. Daily bars obscure sequencing. Instant protection at auction and ideal level fills may be infeasible. Added slippage, financing and borrow costs are absent.
- Full-0 through full-2 and reset-0 through reset-1 CSVs pair original keys. [Tables](tables.md), [metrics](metrics.csv), [bands and migrations](distribution.csv), [guard checks](changes.csv) and [intervals](intervals.csv) include sides and period splits. W/L/E mean target/stop/expiry. Positive means net above zero. Loss magnitudes use floor(p × (n−1)) among negative returns. Overlaps include prior same-stock exits across the schedule. Peak panel exposure counts both endpoints. Drawdowns book 1% of initial nominal per trade on signal or exit date without cash constraints, compounding or marking positions. Peak exposure exceeds capital.
- Paired percentile intervals use 12,000 common signal-month resamples including empty months per multi-month panel, seed 10055. All reported statistics retained all draws. Blank ratios are undefined. Single-month panels have no interval. Blocks preserve within-month clustering but miss cross-month dependence. Repeated names, overlapping samples, survivorship, adjusted-price revisions and repeated historical testing limit inference. Future holdout untouched.
