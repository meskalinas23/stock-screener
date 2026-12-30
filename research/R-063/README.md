# R-063 · Direction of successive confirmed swings

**The hypothesis fails.** Higher swing lows for longs and lower swing highs for shorts reduced the full target rate by 1.13 percentage points. In reused validation it rose only 0.62 points, below the required two. Both periods had lower profitable fractions and lower net per fill. The 191 validation fills across 11 active months cleared the sample minimum. No evidence supports promotion.

## Results by signal period

Period|Side|Group|Keys|Fills|Active months|Target %|Positive %|Net/fill %|Net/original %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|base|3704|3702|47|19.206|38.142|0.521|0.521|11.288|15.350
Full|Both|retained|665|664|47|18.072|35.542|-0.112|-0.020|2.612|3.985
Full|Both|excluded|3039|3038|47|19.454|38.710|0.659|0.541|9.839|11.716
Earlier|Both|base|1271|1269|25|16.076|39.953|0.297|0.296|6.126|6.048
Earlier|Both|retained|245|244|25|14.344|38.115|-0.339|-0.065|1.762|1.773
Earlier|Both|excluded|1026|1025|25|16.488|40.390|0.448|0.361|4.850|4.554
Recent|Both|base|2433|2433|23|20.838|37.197|0.638|0.638|11.288|15.350
Recent|Both|retained|420|420|23|20.238|34.048|0.020|0.003|2.252|3.746
Recent|Both|excluded|2013|2013|23|20.964|37.854|0.767|0.635|9.839|11.716
Reset|Both|base|2447|2447|23|20.760|37.229|0.631|0.631|11.288|15.350
Reset|Both|retained|421|421|23|19.952|33.967|-0.006|-0.001|2.252|3.746
Reset|Both|excluded|2026|2026|23|20.928|37.907|0.763|0.632|9.839|11.716
Development|Both|base|1281|1281|12|21.155|39.500|1.326|1.326|11.288|15.350
Development|Both|retained|230|230|12|19.130|35.652|0.592|0.106|2.252|3.746
Development|Both|excluded|1051|1051|12|21.598|40.343|1.486|1.219|9.839|11.716
Validation|Both|base|1166|1166|11|20.326|34.734|-0.133|-0.133|4.928|4.624
Validation|Both|retained|191|191|11|20.942|31.937|-0.726|-0.119|2.018|2.065
Validation|Both|excluded|975|975|11|20.205|35.282|-0.016|-0.014|4.770|4.399

## Retained minus original in percentage points with paired 95% intervals

Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/original Δ
---|---|---|---|---|---|---
Full|Both|retained|-1.134 [-3.248, 0.680]|-2.599 [-5.977, 0.275]|-0.633 [-1.159, -0.206]|-0.541 [-1.403, 0.158]
Earlier|Both|retained|-1.731 [-5.297, 1.511]|-1.838 [-8.270, 3.478]|-0.635 [-1.374, 0.162]|-0.361 [-1.604, 0.467]
Recent|Both|retained|-0.600 [-3.593, 1.797]|-3.149 [-5.920, 0.688]|-0.618 [-1.239, -0.023]|-0.635 [-1.703, 0.409]
Reset|Both|retained|-0.808 [-3.593, 1.778]|-3.263 [-5.931, 0.671]|-0.636 [-1.240, -0.023]|-0.632 [-1.703, 0.406]
Development|Both|retained|-2.025 [-4.652, 3.336]|-3.848 [-5.916, 4.576]|-0.733 [-1.420, 0.514]|-1.219 [-2.748, 1.043]
Validation|Both|retained|0.617 [-4.268, 3.684]|-2.797 [-8.943, -0.255]|-0.593 [-1.703, -0.051]|0.014 [-0.687, 0.486]

## Interpretation

- Full net per original opportunity fell from +0.521% to −0.020%. Validation improved by 0.014 points per original opportunity because fewer trades were taken, but remained negative at −0.119%. Net per fill fell from −0.133% to −0.726%. The 132 retained validation longs averaged −1.362%, and 59 shorts averaged +0.697%. These descriptive subgroups share market exposure.
- Of 664 full fills, 120 reached target, 400 stopped and 144 expired. Another 116 profitable expiries brought positive fills to 236. Average positive and negative returns were +9.05% and −5.17%. Validation had 40 targets, 126 stops and 25 expiries. Full frequency fell from 75.55 to 13.55 fills per month. [Monthly evidence](monthly.csv) shows April 2025 supplied 82 fills and +299.15 summed net points, while all full retained trades summed to −74.12 points. Trade sums ignore sizing.
- Both drawdown and loss-tail limits passed in both periods. Full p95 and p99 loss magnitudes fell from 6.75% and 12.52% to 5.99% and 11.55%. Full retained positions had 48 adverse gaps averaging −7.46% and a worst net loss of 20.88%. No retained dual touches occurred. Lower exposure accompanied lower booked drawdowns. Peak full slots fell from 211 to 52 and same-stock overlaps from 275 to 24.

## Reproduce offline

Use original baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-063 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. From the repository root under Python 3.12.16 with NumPy 2.3.5 run

```sh
python3 research/R-063/audit.py research/R-013
python3 research/R-063/index_keys.py
(cd research/R-063 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Checked offsets, 503 frozen current names, 88,512 distinct bars for 454 represented stocks and all 6,151 keys. Kept archived one-ULP close discrepancies for IP 2023-01-20 and DOC 2023-10-04. Replayed original next-open outcomes and reconciled 18 control panels. Two runs matched [output hashes](outputs.sha256) and [local ledger hashes](local.sha256).

## Timing and audit

- Search t−17 through t−3 using only lows for longs and highs for shorts from t−19 through t−1. Require a strict extreme against both preceding and both following sessions. Confirm two sessions after the center. Independently verify the centers by reversing the search and checking unique five-session extremes. Compare the newest two even when their windows overlap. Keep strictly higher lows or strictly lower highs without a signal-close, touch or path condition.
- [Decisions](decisions.csv) separate equal levels from insufficient pivots. Full had 665 favorable, 1,776 opposite, 1,262 insufficient and one equal. Reset had 421 favorable, 1,176 opposite, 850 insufficient and zero equal. The latest two windows overlapped for 717 full and 395 reset keys. Tied neighboring extremes disqualify a center. [Key index](keys.csv) records both center and confirmation dates by R-013 schedule, zero-based file part and one-based data row excluding header. Price levels and surrounding observations are reproducible locally in full-0 through full-3 and reset-0 through reset-2 CSVs.
- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18. Earlier ends before 2024-12-16, when recent and separately reset 504-session histories begin. Reset development ends in 2025 and validation reuses 2026. Keep original gates, 25-session purges, two full skips (one retained) and uncapped schedules. No regeneration. Use next regular open, fixed 5% stop first, adverse gaps at open, fixed signal SMA20 without favorable improvement, day 20 close expiry and 0.10 percentage point cost.
- [Side tables](tables.md), [metrics](metrics.csv) and [guard checks and intervals](intervals.csv) show all three groups. Per_original divides by all original panel keys including skips and excluded opportunities at zero. Mean_eligible uses group keys. Loss quantiles use floor(p × (n−1)) of negative net magnitudes. Same-stock overlaps include prior exit day within each schedule and cohort. Panel peaks include both endpoints. Drawdowns book net on signal or exit dates at 1% fixed initial nominal per trade without cash constraints, compounding or open marks.
- NumPy seed 10063, 12,000 paired resamples of contiguous 63-session signal blocks with replacement including empty sessions. Truncate the last block to panel length and preserve complete outcomes. No undefined draws. Panel boundaries underweight endpoints and dependence can span blocks. Overlapping schedules, repeated testing, current-member survivorship, adjusted-price revisions, daily sequencing, idealized liquidity and omitted extra slippage, financing and short borrow limit inference. No holdout accessed.
