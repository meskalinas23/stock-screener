# R-054 · Retests of established support and resistance

**The joint hypothesis fails.** The rule retained 21 of 3,702 continuous fills (0.57%). In reused 2026 validation it kept only 8 of 1,166 fills across four active months, below both minimums of 100 fills and six months. Only two of the eight reached target. The point increase exceeded two percentage points in both samples, but both hit-rate intervals include deterioration. Full net per original opportunity fell from 0.521% to 0.019%. There is insufficient evidence of an edge.

## Results by signal period

Period|Side|Group|Keys|Fills|Active months|Target %|Positive %|Net/fill %|Net/original %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|base|3704|3702|47|19.206|38.142|0.521|0.521|11.288|15.350
Full|Both|retained|21|21|15|33.333|52.381|3.308|0.019|0.102|0.153
Full|Both|excluded|3683|3681|47|19.125|38.060|0.505|0.502|11.376|15.438
Earlier|Both|base|1271|1269|25|16.076|39.953|0.297|0.296|6.126|6.048
Earlier|Both|retained|11|11|9|36.364|54.545|4.715|0.041|0.102|0.102
Earlier|Both|excluded|1260|1258|25|15.898|39.825|0.258|0.256|6.594|5.997
Recent|Both|base|2433|2433|23|20.838|37.197|0.638|0.638|11.288|15.350
Recent|Both|retained|10|10|6|30.000|50.000|1.760|0.007|0.102|0.153
Recent|Both|excluded|2423|2423|23|20.801|37.144|0.634|0.631|11.376|15.438
Reset|Both|base|2447|2447|23|20.760|37.229|0.631|0.631|11.288|15.350
Reset|Both|retained|10|10|6|30.000|50.000|1.760|0.007|0.102|0.153
Reset|Both|excluded|2437|2437|23|20.722|37.177|0.626|0.624|11.376|15.438
Development|Both|base|1281|1281|12|21.155|39.500|1.326|1.326|11.288|15.350
Development|Both|retained|2|2|2|50.000|50.000|1.840|0.003|0.051|0.051
Development|Both|excluded|1279|1279|12|21.110|39.484|1.325|1.323|11.376|15.438
Validation|Both|base|1166|1166|11|20.326|34.734|-0.133|-0.133|4.928|4.624
Validation|Both|retained|8|8|4|25.000|50.000|1.740|0.012|0.102|0.102
Validation|Both|excluded|1158|1158|11|20.294|34.629|-0.146|-0.145|4.877|4.735

## Retained minus original, percentage points with paired 95% intervals

Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/original Δ
---|---|---|---|---|---|---
Full|Both|retained|14.127 [-6.977, 37.715]|14.239 [-10.229, 35.096]|2.787 [-1.267, 6.541]|-0.502 [-1.935, 0.801]
Earlier|Both|retained|20.288 [-15.093, 56.101]|14.593 [-25.962, 46.600]|4.418 [-2.403, 9.953]|-0.256 [-1.598, 1.117]
Recent|Both|retained|9.162 [-21.813, 39.762]|12.803 [-19.128, 38.410]|1.122 [-3.881, 5.190]|-0.631 [-2.527, 1.267]
Reset|Both|retained|9.240 [-21.840, 39.762]|12.771 [-19.132, 38.383]|1.129 [-3.883, 5.190]|-0.624 [-2.530, 1.260]
Development|Both|retained|28.845 [-29.721, 89.005]|10.500 [-51.008, 77.582]|0.514 [-9.107, 10.845]|-1.323 [-4.293, 2.185]
Validation|Both|retained|4.674 [-23.376, 26.921]|15.266 [-21.366, 28.345]|1.873 [-3.725, 4.145]|0.145 [-0.602, 0.818]

## Interpretation

- Continuous retained trades comprised 14 longs and seven shorts. Seven hit target, nine stopped and five expired, including four profitable expiries. Average positive and negative net returns were +10.76% and −4.88%. Validation had two targets, four stops and two profitable expiries. Positive rates and net per fill improved in both samples. Validation net per original eligible gained 0.145 points, but this did not carry over to the full history.
- Validation counts were February 3, March 1, August 2 and October 2. February contributed 12.99 of 13.92 summed net return points. Other months had no fills. Only two development fills survived. Continuous frequency fell from 75.55 to 0.43 fills per month. See [every month including zeros](monthly.csv).
- No retained stop gaps or dual touches occurred. Full control had 305 stop gaps and zero dual touches. Worst continuous loss fell from 30.24% to 5.10%, and validation from 19.48% to 5.10%. Retained loss p95 and p99 both equal 5.10% in these samples. Ten full and four validation losses cannot establish tail safety. Neither aggregate drawdown increased by over 10% in either sample. Much lower exposure explains why small booked losses offer little assurance. Peak full slots fell from 211 to three, with same-stock overlaps falling from 275 to zero.

## Offline reproduction

Start with original `21d99432958f836a54cce92f23eb98af24da1427` plus this PR's research/R-054 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable PR #14 head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. From the repository root with Python 3.12.16, standard library only, run

```sh
python3 research/R-054/audit.py research/R-013
(cd research/R-054 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Both offline runs matched [output hashes](outputs.sha256). Verified offsets, 88,512 distinct bars, 454 represented stocks among 503 frozen current names and all 6,151 original keys. Kept archived one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Replayed original entries, outcomes, prices, dates and net returns and reconciled 42 control panels.

## Eligibility and timing

- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18. Recent and independent schedule reset begin 2024-12-16 (504 sessions). Earlier ends before that date. Reset development ends December 2025. Reused validation covers 2026. Keep original eligibility and 25-session split and end purges, including two continuous skips and no reset skips. No replacement signals, unlocking, regime test or holdout access.
- For longs take minimum low, for shorts maximum high, over t−19 through t−1 only. A touch means absolute distance at most 1% of the level. Require two prior touches at least three indices apart, the same touch condition on the signal extreme, and a completed close strictly above support or below resistance. Log the earliest lexicographic pair. Exact rational checks on archived binary64 inputs agreed with the inclusive comparison. The full-0 through full-2 and reset-0 through reset-1 CSVs contain ordered prior extremes, zero-based session indices, decisions and matched outcomes. Excluded keys and skips contribute zero to retained net per original eligible.
- Keep next regular open, fixed 5% stop, fixed signal SMA20 and 20th session close expiry. Stop wins dual touches. Adverse gaps pay the opening price, favorable target gaps receive no improvement. Deduct 0.10 percentage points per round trip. Daily data obscure intraday order. Ideal auction and level fills omit extra slippage, borrow costs and financing. Current-member survivorship, adjusted-price revisions and repeated testing limit generalization.

## Reading the evidence

[All period, year and side tables](tables.md) and [metrics](metrics.csv) split original keys into retained and excluded. W/L/E denote target, stop and expiry. Positive means net above zero. Mean eligible uses group keys, per_original uses all original panel keys. Loss percentiles use floor(p × (n−1)) on loss magnitudes. Same-stock overlap includes the previous exit session across the schedule within each group. Peak slots include both endpoints within each panel. Drawdowns book net by signal or exit date at fixed 1% initial nominal per fill, without marking open positions, cash limits or compounding.

[Paired intervals](intervals.csv) use 12,000 common signal-month bootstrap draws per multi-month panel, seed 10054, including empty months. Differences compare each subset with the overlapping original sample. Blank ratios are undefined, single-month panels have no interval, and sparse flags mark fewer than 100 fills. Omit zero-denominator draws by statistic. Validation retained 11,925 valid fill-based draws and all 12,000 original-denominator draws. Monthly blocks preserve within-month clustering but miss dependence across months and recurring stocks. Schedules overlap and 2026 has been repeatedly reused. No independent validation claim.
