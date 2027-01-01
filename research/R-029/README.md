# R-029 · Raw 14-session stochastic extremes

**The filter missed the +2 percentage point target.** The full hit rate fell 0.671 points and net per original opportunity fell 0.059 points. The profitable fraction gained 0.174 points. All three paired intervals include zero, and the upper bound for target improvement is only +0.248 points. The recent continuous, reset and reused validation periods also lost hit rate. No evidence for promotion.

The rule kept 3,372 of 3,702 fills, enough for a matched comparison, but only 330 trades distinguish the arms. Those excluded trades reached their targets 26.061% of the time and contributed 0.05887% per original opportunity. Both aggregate booked drawdowns improved. For 2026 shorts, signal-booked drawdown rose from 2.842% to 3.144% (+10.60% relative), breaching the 10% guard. The same trades appear in the annual and validation panels.

## Original open → raw stochastic extremes

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3372|19.206 → 18.535|38.142 → 38.316|0.521 → 0.508|0.521 → 0.462|11.288 → 10.357|15.350 → 13.195
Full|LONG|2453|2451 → 2217|22.358 → 21.606|41.820 → 41.994|1.345 → 1.343|1.344 → 1.214|12.111 → 11.126|16.337 → 14.332
Full|SHORT|1251|1251 → 1155|13.030 → 12.641|30.935 → 31.255|-1.093 → -1.097|-1.093 → -1.013|14.404 → 13.451|14.822 → 13.765
Earlier|Both|1271|1269 → 1159|16.076 → 16.135|39.953 → 40.638|0.297 → 0.380|0.296 → 0.347|6.126 → 5.406|6.048 → 5.637
Recent|Both|2433|2433 → 2213|20.838 → 19.792|37.197 → 37.099|0.638 → 0.574|0.638 → 0.522|11.288 → 10.357|15.350 → 13.195
Reset|Both|2447|2447 → 2226|20.760 → 19.721|37.229 → 37.152|0.631 → 0.569|0.631 → 0.517|11.288 → 10.357|15.350 → 13.195
Development|Both|1281|1281 → 1146|21.155 → 19.895|39.500 → 39.616|1.326 → 1.278|1.326 → 1.143|11.288 → 10.357|15.350 → 13.195
Validation|Both|1166|1166 → 1080|20.326 → 19.537|34.734 → 34.537|-0.133 → -0.184|-0.133 → -0.170|4.928 → 4.779|4.624 → 4.634

## raw stochastic extremes minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|-0.671 [-1.581, 0.248]|0.174 [-0.263, 0.750]|-0.014 [-0.093, 0.099]|-0.059 [-0.271, 0.118]
Earlier|Both|25|0.059 [-0.924, 0.986]|0.686 [-0.054, 1.456]|0.084 [-0.030, 0.197]|0.051 [-0.130, 0.211]
Recent|Both|25|-1.046 [-2.122, 0.132]|-0.098 [-0.595, 0.669]|-0.064 [-0.153, 0.092]|-0.116 [-0.405, 0.120]
Reset|Both|25|-1.039 [-2.117, 0.139]|-0.077 [-0.588, 0.697]|-0.062 [-0.151, 0.094]|-0.113 [-0.402, 0.122]
Development|Both|13|-1.260 [-2.592, 0.859]|0.116 [-0.527, 1.550]|-0.047 [-0.142, 0.226]|-0.182 [-0.618, 0.243]
Validation|Both|12|-0.789 [-1.417, -0.150]|-0.197 [-0.865, 0.544]|-0.051 [-0.159, 0.062]|-0.038 [-0.138, 0.064]

## Full schedule

Measure | Original | Retained | Blocked original fills
---|---:|---:|---:
Target / stop / expiry |711 / 2118 / 873|625 / 1919 / 828|86 / 199 / 45
Profitable expirations |701|667|34
Net per original eligible (%) |0.52090|0.46203|0.05887
Fills per month |75.55|68.82|6.73
Mean sessions held |10.13|10.41|7.32
Adverse gaps / dual touches |305 / 0|285 / 0|20 / 0
Same-stock overlaps / peak slots |275 / 211|191 / 191|14 / 36
95th / 99th percentile loss (%) |6.749 / 12.522|6.796 / 12.513|6.284 / 11.761
Worst net (%) |−30.238|−30.238|−14.685

Both original skips passed the filter and remained unfilled. Full had 3,374 passes and reset had 2,226 passes with 221 blocked. Neither schedule had any ties, zero widths, out-of-range values, floating classification discrepancies, missing inputs or invalid bars. Closest in stochastic points on both schedules was KKR long on 2025-03-05 at 19.98370713. Closest by absolute cross-product difference was ECHO short on 2023-12-15 at −10487/1048576 in full and KKR at −695722689167/35184372088832 in reset.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-029/audit.py research/R-013
(cd research/R-029 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- In the full and reset CSV ledgers, window and extrema indices are zero-based frozen sessions. Use t−13 through completed signal close t inclusive, taking earliest tied highs H and lows L. Raw %K is 100(C−L)/(H−L), without smoothing or clipping. Require %K below 20 long or above 80 short. Ties and zero widths fail. Exact spread uses stored binary64 rationals for five times the distance to the adverse extreme minus range width. Negative passes for positive width. signed_pct expresses this margin in stochastic points. Independently checked every mask against C below (4L+H)/5 or above (L+4H)/5 respectively. No future prices enter the mask.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at open, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to filtered expectancy.
- [Metrics](metrics.csv), [mask counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10029, omitting undefined ratios. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, daily-bar sequencing and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
