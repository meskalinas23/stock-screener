# R-039 · Fixed stop at the three-session adverse extreme

**Target hits fell 4.322 percentage points against a required gain of two points.** The profitable share fell 11.858 points. Net per original opportunity barely changed (+0.007 points, paired 95% interval −0.279 to +0.303). Smaller average losses and lower full-period drawdowns came with larger losses in the tail. No promotion supported.

The matched 3,702 fills support a descriptive comparison. The tighter and wider groups had opposite effects on returns. Target rates declined across all main cohorts. Net improved earlier but declined in recent and reset history. Reused 2026 validation deteriorated from −0.133% to −0.386% per fill, with only 12 months for estimating uncertainty.

## 5% stop → three-session stop

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 14.884|38.142 → 26.283|0.521 → 0.528|0.521 → 0.528|11.288 → 7.667|15.350 → 10.365
Full|LONG|2453|2451 → 2451|22.358 → 18.115|41.820 → 30.355|1.345 → 1.137|1.344 → 1.136|12.111 → 8.075|16.337 → 11.168
Full|SHORT|1251|1251 → 1251|13.030 → 8.553|30.935 → 18.305|-1.093 → -0.664|-1.093 → -0.664|14.404 → 8.660|14.822 → 8.870
Earlier|Both|1271|1269 → 1269|16.076 → 12.293|39.953 → 26.872|0.297 → 0.402|0.296 → 0.401|6.126 → 3.628|6.048 → 3.793
Recent|Both|2433|2433 → 2433|20.838 → 16.235|37.197 → 25.976|0.638 → 0.595|0.638 → 0.595|11.288 → 7.667|15.350 → 10.365
Reset|Both|2447|2447 → 2447|20.760 → 16.224|37.229 → 25.909|0.631 → 0.591|0.631 → 0.591|11.288 → 7.667|15.350 → 10.365
Development|Both|1281|1281 → 1281|21.155 → 18.657|39.500 → 30.367|1.326 → 1.479|1.326 → 1.479|11.288 → 7.667|15.350 → 10.365
Validation|Both|1166|1166 → 1166|20.326 → 13.551|34.734 → 21.012|-0.133 → -0.386|-0.133 → -0.386|4.928 → 5.151|4.624 → 5.739

## three-session stop minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|-4.322 [-5.964, -2.877]|-11.858 [-15.295, -8.872]|0.007 [-0.279, 0.303]|0.007 [-0.279, 0.303]
Earlier|Both|25|-3.783 [-6.131, -1.747]|-13.081 [-17.029, -9.677]|0.105 [-0.324, 0.540]|0.105 [-0.324, 0.539]
Recent|Both|25|-4.603 [-6.887, -2.671]|-11.221 [-16.149, -7.339]|-0.044 [-0.442, 0.349]|-0.044 [-0.442, 0.349]
Reset|Both|25|-4.536 [-6.720, -2.637]|-11.320 [-16.315, -7.371]|-0.040 [-0.427, 0.347]|-0.040 [-0.427, 0.347]
Development|Both|13|-2.498 [-5.572, -0.661]|-9.133 [-18.579, -4.153]|0.154 [-0.524, 0.778]|0.154 [-0.524, 0.778]
Validation|Both|12|-6.775 [-9.049, -5.045]|-13.722 [-17.940, -10.195]|-0.253 [-0.629, 0.149]|-0.253 [-0.629, 0.149]

## Full schedule

Measure | 5% | Three sessions
---|---:|---:
Targets / stops / expirations |711 / 2118 / 873|551 / 2649 / 502
Positive / flat / negative |1412 / 0 / 2290|973 / 0 / 2729
Profitable expirations |701|422
Mean negative return |−5.138%|−3.081%
95th / 99th percentile loss among losses |6.749% / 12.522%|7.897% / 13.811%
Worst net |−30.238%|−30.238%
Adverse gaps / dual touches |305 / 0|264 / 0
Total excess gap loss (summed pp) |678.75|550.19
Mean sessions held |10.13|6.66
Same-stock overlaps / peak slots |275 / 211|258 / 220
Actual gross reward/risk 25th / median / 75th |2.140 / 2.501 / 3.240|2.787 / 5.010 / 10.983
Fills below 2× reward/risk |546|372

## Stop selection and transitions

Group | Fills | Test targets / stops / expiries | Change in position-sessions | Net Δ per original eligible (pp)
---|---:|---:|---:|---:
Tighter |2433|242 / 1993 / 198|−14685|−0.16320
Wider |585|175 / 282 / 128|+1838|+0.17050
Valid and unchanged |0|0 / 0 / 0|0|0
Opened beyond level |681|134 / 372 / 175|0|0
Opened exactly at level |3|0 / 2 / 1|0|0

Tighter stops converted 219 targets and 426 expirations to stops. Wider stops recovered 59 targets and 55 expirations. No tighter stop created a target, no wider stop removed one and all fallbacks preserved outcomes. Four fills had tied extrema. Reset had 1,577 tighter, 415 wider, 453 gap fallbacks and two equality fallbacks. Full exits occurred earlier on 1,628 trades and later on 232.

The original planned 2-to-1 reward/risk gate used 5% risk. No re-gating, resizing or capital reallocation occurred. Actual test risk had a median of 2.762% and maximum of 53.436%. There were 58 stops closer than 0.1% and 138 farther than 10%. The smallest was CCL short on 2023-01-13, only 0.00000331% from entry. It stopped on day one. Such distances inflate mean reward/risk and may be smaller than a tradable tick. The exact-level rule uses no buffer.

## Safeguards

Across 42 overlapping panels, 41 missed the target hurdle, 41 had a lower profitable fraction and 19 had lower net per fill and per eligible. Average loss magnitude never increased, yet the 95th and 99th loss percentiles rose in 26 and 28 panels respectively. Worst losses deepened in 22. [All panel flags](changes.csv) identify adverse tail changes without adding an arbitrary cutoff.

Relative drawdown breaches above 10% occurred in eight panels. In 2026, combined exit drawdown rose 24.11%, and long signal and exit drawdown rose 24.92% and 24.03%. These panels repeat in continuous, reset and validation. In partial reset 2024, combined and long signal drawdowns rose 28.53% and their exit drawdowns rose 10.54% and 23.40% respectively.

## Reproduction

Start at frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` with the R-039 evidence directory from this PR. Use the unmodified research/R-013 directory from [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` as the input. From the repository root with that directory copied to ./research/R-013, run under Python 3.12.16, standard library only.

```sh
python3 research/R-039/audit.py research/R-013
(cd research/R-039 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled. Independent first-crossing checks reproduced test exits. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- Use the minimum low for longs or maximum high for shorts over signal day and the two preceding completed sessions. The full and reset ledgers include the three values, dates and all tied dates. After the original next regular open E, use this level only below E long or above E short. Otherwise retain the 5% stop. Compare archived binary64 prices directly. Keep that stop and original signal SMA20 fixed. No breakeven adjustment.
- Stop first on dual touches, adverse gap at actual regular open, target at its level without price improvement, otherwise expire at the 20th session close including entry day. Deduct 0.10 percentage points round trip. No extended-hours execution assumed. [Cohorts](cohorts.csv) include each transition and signed contributions. [Distributions](distribution.csv) give initial risk and reward/risk order statistics.
- [All panels](tables.md), [metrics](metrics.csv), [migrations](migrations.csv), [changes](changes.csv) and [paired intervals](intervals.csv). W/L/E mean target/stop/expiry, decided equals W/(W+L), positive means net above zero. Loss quantiles use floor(p × (n−1)). Overlap counts entries through the previous same-stock exit inclusive across the schedule. Peak slots include both endpoints within each panel. Drawdowns book net on signal or exit date at 1% fixed initial nominal per fill, without compounding or marking open positions. Peak exposure exceeds initial capital. These are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10039. Monthly blocks preserve within-month clustering but miss cross-month dependence. Schedules overlap. Repeated historical comparisons, current-member survivorship, adjusted-data revisions and inherited gates limit inference. Ideal auction execution and immediate protective orders may be unattainable. Daily bars obscure sequencing, fixed-level fills ignore liquidity, and incremental slippage, borrow and financing are omitted. Future holdout untouched.
