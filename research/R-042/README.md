# R-042 · Enter at the second regular open

**The one-session delay fails the promotion criteria.** Target hits per fill fell 1.201 percentage points. The upper end of the paired 95% interval was +0.497, below the required +2. Net-positive rate, mean net per fill and net per eligible all declined. Signal and exit drawdowns increased 13.52% and 21.84% relative to control, both over the 10% limit.

In reused 2026 validation, 1,157 delayed fills lost 0.352% on average. Target rate fell 0.447 points and exit drawdown rose 12.59% relative to control. All four full and validation intervals span zero, so the historical declines do not establish a reliably negative effect either. No promotion or alternative timing search.

## Next open → second open

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3688|19.206 → 18.004|38.142 → 37.012|0.521 → 0.004|0.521 → 0.004|11.288 → 12.814|15.350 → 18.703
Full|LONG|2453|2451 → 2438|22.358 → 20.468|41.820 → 39.746|1.345 → 0.577|1.344 → 0.573|12.111 → 13.546|16.337 → 19.795
Full|SHORT|1251|1251 → 1250|13.030 → 13.200|30.935 → 31.680|-1.093 → -1.115|-1.093 → -1.114|14.404 → 14.384|14.822 → 14.973
Earlier|Both|1271|1269 → 1266|16.076 → 15.877|39.953 → 39.889|0.297 → 0.087|0.296 → 0.086|6.126 → 6.711|6.048 → 6.476
Recent|Both|2433|2433 → 2422|20.838 → 19.116|37.197 → 35.508|0.638 → -0.040|0.638 → -0.040|11.288 → 12.814|15.350 → 18.703
Reset|Both|2447|2447 → 2435|20.760 → 19.055|37.229 → 35.606|0.631 → -0.031|0.631 → -0.031|11.288 → 12.814|15.350 → 18.703
Development|Both|1281|1281 → 1278|21.155 → 18.310|39.500 → 36.463|1.326 → 0.259|1.326 → 0.259|11.288 → 12.814|15.350 → 18.703
Validation|Both|1166|1166 → 1157|20.326 → 19.879|34.734 → 34.659|-0.133 → -0.352|-0.133 → -0.350|4.928 → 5.362|4.624 → 5.206

## second open minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|-1.201 [-3.327, 0.497]|-1.130 [-4.396, 1.711]|-0.518 [-1.213, 0.009]|-0.517 [-1.214, 0.010]
Earlier|Both|25|-0.199 [-1.255, 1.098]|-0.063 [-2.557, 2.367]|-0.210 [-0.599, 0.196]|-0.210 [-0.599, 0.195]
Recent|Both|25|-1.722 [-4.629, 0.717]|-1.689 [-6.105, 2.349]|-0.678 [-1.632, 0.057]|-0.678 [-1.636, 0.058]
Reset|Both|25|-1.705 [-4.602, 0.714]|-1.624 [-6.064, 2.390]|-0.662 [-1.617, 0.073]|-0.662 [-1.622, 0.074]
Development|Both|13|-2.845 [-7.002, 1.705]|-3.037 [-9.484, 4.755]|-1.066 [-2.427, 0.359]|-1.067 [-2.434, 0.357]
Validation|Both|12|-0.447 [-1.658, 0.885]|-0.076 [-2.342, 2.144]|-0.220 [-0.469, 0.051]|-0.217 [-0.464, 0.052]

## What changed on the continuous schedule

Measure | Original | Delayed
---|---:|---:
Inherited skips / additional cancellations | 2 / 0 | 2 / 14
Target / stop / expiry | 711 / 2,118 / 873 | 664 / 2,141 / 883
Positive / flat / negative | 1,412 / 0 / 2,290 | 1,365 / 0 / 2,323
Target per original eligible | 19.195% | 17.927%
Mean target / stop net | 13.367% / −5.420% | 11.639% / −5.404%
Mean positive / negative net | 9.700% / −5.138% | 8.718% / −5.117%
Adverse gaps / dual touches | 305 / 0 | 281 / 2
Loss p95 / p99 / worst | 6.749% / 12.522% / 30.238% | 6.523% / 12.645% / 33.562%
Fills per month / sessions held | 75.55 / 10.13 | 75.27 / 9.61
Same-stock overlaps / peak slots | 275 / 211 | 463 / 183

- Of 3,688 matched fills, 1,721 improved in price, 2 were identical and 1,965 worsened. Direction-adjusted entry price improvement averaged −0.276% of the original open. Matched outcomes cost 0.482 points per original eligible signal. Among them, 151 targets became stops and 118 stops became targets.
- All 14 additional cancellations had passed the target at the second open, with no exact equalities. All were original target hits. Forgone net was 0.035 points per original eligible. The reset schedule had 12 additional cancellations and no inherited skips.
- First-session control bars touched 16 targets and 369 stops. Delayed trades still entered on 14 of those target keys and all 369 stop keys. The other two target keys failed the second-open price check. No first-day touch determined selection.
- Across 42 overlapping panels, 38 missed the target hurdle, 22 had lower positive rates, 33 had lower net per fill and 33 had lower net per eligible. At least one drawdown proxy breached the limit in 23 panels. The changes file records every panel and relative drawdown change. The largest adverse gap cost an additional 28.462 points beyond the delayed stop versus 25.138 for control.

## Reproduction

Start at frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` with the R-042 evidence directory from this PR. Use the unmodified research/R-013 directory from [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` as the input. From the repository root with that directory copied to ./research/R-013, run under Python 3.12.16, standard library only.

```sh
python3 research/R-042/audit.py research/R-013
(cd research/R-042 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled on all shared fields. Independent first-crossing checks verified delayed exit events and prices. Recomputed net returns, holding periods and expiry dates agreed with both ledgers. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- In full-0 through full-4 and reset-0 through reset-3 CSVs, S denotes an inherited skip at the original first open. Preserving these skips limits interpretation to the original schedule. For every original fill, wait until the second regular open after the completed signal. Buy if that open is strictly below the original signal SMA20, sell short if strictly above. Otherwise cancel (U). Both S and U contribute zero per eligible. Quote and second_open show intended prices, fill fields give actual dates and entry fields give executed prices. [Execution details](distribution.csv) summarize the ledgers.
- Stop 5% from actual fill, unchanged nominal size, fixed original signal SMA20 target and 0.10 percentage points round trip. The delayed arm starts evaluating at t+2, with no position on t+1. Stop first on dual touches. Adverse stop gaps execute at the regular open, targets at the exact level with no favorable improvement. No extended-hours executions or breakeven adjustment. Remaining trades exit at the original t+20 close, so the delay allows at most 19 sessions inclusive.
- [All panels](tables.md), [metrics](metrics.csv), [migrations](migrations.csv), [changes](changes.csv) and [paired intervals](intervals.csv). W/L/E mean target/stop/expiry, decided equals W/(W+L), positive means net above zero. Loss quantiles use floor(p × (n−1)). Overlap counts entries through the previous same-stock exit inclusive across the schedule. Peak slots include both endpoints within each panel. Drawdowns book net on signal or exit date at 1% fixed initial nominal per fill, without compounding or marking open positions. Peak exposure exceeds initial capital. These are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10042. Monthly blocks preserve within-month clustering but miss cross-month dependence. Schedules overlap. Repeated historical comparisons, current-member survivorship, adjusted-data revisions and inherited gates limit inference. Ideal auction execution and immediate protective orders may be unattainable. Daily bars obscure sequencing, fixed-level fills ignore liquidity, and incremental slippage, borrow and financing are omitted. Future holdout untouched.
