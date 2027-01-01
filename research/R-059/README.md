# R-059 · Admission order at 100 inclusive slots

**The historical sensitivity hypothesis passes.** All 12,000 full paths had both a lower target rate and lower net per original opportunity than uncapped. Each marginal and the joint fraction were 100%, above the 95% joint threshold. Alphabetical priority performed relatively well among the simulated orders. Changing priority did not remove the observed cost of limited capacity.

**The entire difference came from March and April 2025.** The cap never rejected a candidate in the earlier period or reused 2026 validation. Those ties offer no evidence of improvement. All four full-period paired month intervals include zero. The ordering result cannot establish a persistent cost in other histories.

## Full-period comparisons

Rates and net returns are percentages. Changes use percentage points. Alpha percentile ranks the alphabetical value among simulated orders, giving half credit for ties.

Period|Side|Measure|Uncapped|Alphabetical|Random mean|95% ordering range|Alpha percentile|Mean Δ|95% month Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|target_fill|19.2058|18.3785|18.3227|18.1005 to 18.5388|68.92|-0.8831|-2.4728 to 0.3415
Full|Both|positive_pct|38.1415|37.4495|37.3836|37.2362 to 37.5289|81.88|-0.7580|-2.7240 to 1.0408
Full|Both|mean_fill|0.5212|0.2976|0.2785|0.2422 to 0.3141|85.29|-0.2426|-0.7125 to 0.1526
Full|Both|mean_eligible|0.5209|0.2785|0.2604|0.2263 to 0.2936|85.62|-0.2605|-0.8639 to 0.1751

Measure | Uncapped | Alphabetical | Random mean
---|---:|---:|---:
Fills | 3702 | 3466 | 3462.53
Fills per month | 75.55 | 70.73 | 70.66
Targets / stops / expiries | 711 / 2118 / 873 | 637 / 1997 / 832 | 634.43 / 1997.56 / 830.54
Mean positive / negative net % | 9.700 / −5.138 | 9.379 / −5.139 | 9.345 / −5.134
Adverse gaps | 305 | 297 | 292.83
Loss p95 / p99 % | 6.749 / 12.522 | 6.815 / 12.710 | 6.778 / 12.710
Same-stock overlaps | 275 | 212 | 208.32
Peak slots | 211 | 100 | 100
Signal / exit booked DD % | 11.288 / 15.350 | 9.071 / 10.158 | 8.984 / 10.278

## Where capacity mattered

- Sixteen full auction dates saw overflow in at least one path. The alphabetical schedule blocked on ten. March 2025 signal cohorts gained 230.41 summed net return points on average versus uncapped as the cap removed losses. April lost 1,195.36 points as it removed winners. These are unweighted trade sums. [Monthly contributions](monthly.csv) include empty months.
- Full longs fell below uncapped on both criteria in every path. Full shorts experienced exclusions in only 330 paths and both measures declined in 100. The recent, reset and development aggregate joint fractions were each 100%, reflecting the same crowded episode. The schedules overlap and must remain separate. See [joint and marginal fractions](hypothesis.csv), [all panels by side](tables.md) and [complete metrics](metrics.csv).
- Uncapped peak exposure at 1% initial nominal per slot exceeded available capital. Lower booked drawdowns under the cap reflect lower exposure. Neither signal nor exit booking marks open positions, compounds returns or models cash, margin or financing.

## Offline reproduction

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` and this PR's research/R-059 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` and [R-050 comparator](https://github.com/meskalinas23/stock-screener/tree/9fd9c71b7c7fc13d182d73e592147e2e1281eb0b/research/R-050) at `9fd9c71b7c7fc13d182d73e592147e2e1281eb0b` in sibling directories. From repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
OPENBLAS_NUM_THREADS=1 python3 research/R-059/audit.py research/R-013 research/R-050
(cd research/R-059 && sha256sum -c outputs.sha256)
```

Both runs matched [output hashes](outputs.sha256). Verified all R-013 inputs, 503 frozen current names, 88,512 bars for 454 represented stocks, 6,151 original keys and 42 control panels. SHA-256 frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified R-050 code and manifest before execution, all regenerated hashes and per-key alphabetical decisions. Reset reproduced 2,211 of 2,447 fills.

## Protocol and uncertainty

- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18. Recent and separately reset 504-session schedules begin 2024-12-16. Earlier ends before that date. Reset development ends in 2025. Validation reuses 2026. Preserve original gates, 25-session purges and two full skips. Fixed signal SMA20, next regular open, 5% stop, adverse gaps at open, stop-first, no favorable gap improvement, expiry at session 20 close and 0.10 pp round trip. Rejected and skipped keys contribute zero per original eligible.
- NumPy default_rng seed 10059, continuous then reset, stable auction/ticker/side/signal order. Independently permute each valid batch without replacement per path. Fill vacant slots, discard overflow permanently and release exits after the day's auction. Only previously admitted positions determine occupancy. Outcomes never rank candidates. Audited capacity at every auction and independently reconstructed active lists every 101st path. [Full keys](full.csv), [reset keys](reset.csv) and [auction diagnostics](auctions.csv) report probabilities and binding dates. Side panels slice shared paths. Overlap counts inclusive prior same-stock positions within each schedule. Loss magnitude quantiles use floor(p × (n−1)).
- Central 95% ordering ranges condition on these trades. [Paired historical intervals](bootstrap.csv) use 12,000 shared signal-month resamples per panel, seed 10059, including empty months. Within each resample average path ratios before subtracting uncapped. Grouping identical monthly fill-count vectors preserves the path denominators. Keep realized admissions fixed. Exclude zero-denominator draws per measure and report counts. This resampling cannot capture new occupancy sequences, dependence across months or rare shocks outside the sample.
- Current-member survivorship, adjusted price revisions, overlapping exposures and repeated historical testing limit inference. Daily bars obscure sequencing. Conditioning on valid opening fills and instantaneous execution ignores liquidity, slippage beyond modeled cost and borrow constraints. No new data, additional filters or holdout access.
