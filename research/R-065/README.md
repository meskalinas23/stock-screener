# R-065 · Seven-change Cutler RSI divergence

**The filter failed the predeclared test.** Target hits improved by 1.839 pp full, below the 2 pp minimum, and declined by 1.807 pp in reused validation. Full net per fill rose, but the filter removed 3,013 fills with positive aggregate net. Net per original opportunity fell from 0.521% to 0.150%. In validation the profitable fraction and net per fill both fell. Excluding 950 fills that collectively lost money improved validation net per original key by 0.052 pp, leaving it negative at −0.081%.

## Outcomes

W/L/E count target, stop and expiry. Rates use fills. Net/original shows each group's contribution over the entire period and side, counting skips and omitted keys at zero. DD is additive booked drawdown in percent.

Period|Side|Group|Keys|Fills|W/L/E|Hit %|Positive %|Net/fill %|Net/original %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|base|3704|3702|711/2118/873|19.206|38.142|0.521|0.521|11.288|15.350
Full|Both|retained|690|689|145/393/151|21.045|38.607|0.805|0.150|2.654|2.900
Full|Both|excluded|3014|3013|566/1725/722|18.785|38.035|0.456|0.371|8.940|12.645
Earlier|Both|base|1271|1269|204/672/393|16.076|39.953|0.297|0.296|6.126|6.048
Earlier|Both|retained|237|236|43/122/71|18.220|41.949|1.000|0.186|1.614|1.685
Earlier|Both|excluded|1034|1033|161/550/322|15.586|39.497|0.136|0.111|4.894|5.142
Recent|Both|base|2433|2433|507/1446/480|20.838|37.197|0.638|0.638|11.288|15.350
Recent|Both|retained|453|453|102/271/80|22.517|36.865|0.703|0.131|2.654|2.900
Recent|Both|excluded|1980|1980|405/1175/400|20.455|37.273|0.623|0.507|8.940|12.645
Reset|Both|base|2447|2447|508/1454/485|20.760|37.229|0.631|0.631|11.288|15.350
Reset|Both|retained|459|459|101/275/83|22.004|36.819|0.617|0.116|2.654|2.900
Reset|Both|excluded|1988|1988|407/1179/402|20.473|37.324|0.634|0.515|8.940|12.645
Development|Both|base|1281|1281|271/729/281|21.155|39.500|1.326|1.326|11.288|15.350
Development|Both|retained|243|243|61/135/47|25.103|41.564|1.554|0.295|2.654|2.900
Development|Both|excluded|1038|1038|210/594/234|20.231|39.017|1.272|1.031|8.940|12.645
Validation|Both|base|1166|1166|237/725/204|20.326|34.734|-0.133|-0.133|4.928|4.624
Validation|Both|retained|216|216|40/140/36|18.519|31.481|-0.437|-0.081|1.801|1.682
Validation|Both|excluded|950|950|197/585/168|20.737|35.474|-0.063|-0.052|3.808|3.531

## Retained minus baseline in percentage points with paired 95% intervals

Period|Side|Hit Δ|Positive Δ|Net/fill Δ|Net/original Δ
---|---|---|---|---|---
Full|Both|1.839 [-0.956, 5.561]|0.465 [-2.497, 4.936]|0.284 [-0.241, 1.135]|-0.371 [-1.128, 0.249]
Earlier|Both|2.145 [-3.260, 7.179]|1.996 [-3.842, 7.711]|0.703 [-0.426, 1.956]|-0.111 [-1.021, 0.499]
Recent|Both|1.678 [-2.460, 3.468]|-0.332 [-5.083, 2.533]|0.065 [-0.616, 0.410]|-0.507 [-1.512, 0.406]
Reset|Both|1.244 [-2.462, 3.412]|-0.410 [-5.100, 2.496]|-0.014 [-0.617, 0.404]|-0.515 [-1.512, 0.402]
Development|Both|3.948 [-1.041, 6.951]|2.063 [-5.430, 4.966]|0.228 [-0.665, 0.870]|-1.031 [-2.447, 1.024]
Validation|Both|-1.807 [-5.174, 1.724]|-3.253 [-6.867, 1.852]|-0.305 [-0.966, 0.385]|0.052 [-0.532, 0.354]

## Concentration and risk

- The sample passed with 216 validation fills across 11 active months. October 2026 had 32 fills, two hits and −104.65 summed net percentage points against −94.49 for all validation. Short target rate fell 6.447 pp versus 0.193 pp for longs. Side comparisons are exploratory.
- April 2025 alone contributed 536.47 of 554.50 full retained net points from 58 fills and 30 targets. These sums precede nominal weighting. Full frequency fell from 75.55 to 14.06 fills per calendar month. The pooled intervals for hits and both expectancy measures include zero in both primary periods.
- Both booked DD measures and both loss tails passed the 10% relative deterioration limit. Full retained p95/p99 loss was 6.99/10.17% (changes +3.62% and −18.78% relative). Validation was 5.83/8.59% (−12.80% and −32.89%). Loss quantiles use the lower order statistic among negative returns. There were 55 retained adverse gaps full and 15 in validation, with no dual-touch bars. Worst retained loss was 17.97% full.
- Full peak slots fell from 211 to 40 and same-name overlaps from 275 to five. Reduced exposure explains part of the lower drawdown. Each position has 1% nominal size without a cash cap. Signal-date booking attributes eventual net to the signal day for diagnosis only. Exit booking also ignores open marks. Neither measures funded portfolio risk.

## Reproduce offline

Use original baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-065 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-065/audit.py research/R-013
(cd research/R-065 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 baseline panels matched. The archive covers 503 names with 88,512 distinct OHLC observations for 454 names represented in the keys. Two one-ULP closes above high were preserved (IP 2023-01-20 and DOC 2023-10-04).

[Decisions](keys.csv) reference R-013 schedule files by zero-based part and one-based data row excluding headers. Each run writes full-ledger.csv and reset-ledger.csv locally with paired prices, positive and absolute change sums, RSI values, decisions and outcomes. Verify with [ledger hashes](local.sha256). See [all tables](tables.md), [metrics](metrics.csv), [intervals and gates](intervals.csv) and [monthly sums](monthly.csv). In metrics, mean_eligible uses group keys and per_original uses all original keys in the period and side. Excluded outcomes show what was forgone.

## Protocol and limitations

Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset begins separately on that date for 504 sessions with development before 2026 and reused validation thereafter. Preserve 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. No regeneration, regime filter, tuning or final holdout access.

For longs take the latest minimum close over t−10 to t−1. Require a strictly lower close and strictly higher RSI at t. Reverse for shorts with the latest maximum. RSI uses 100 times positive change sum divided by absolute change sum over seven changes ending at each date. Reject zero denominators and equality. No flat windows occurred. Eight full references and six reset references had repeated extremes. A reverse lookup and endpoint-displacement check reproduced decisions using only closes through t. The original signals remain fixed.

Replay next regular open, preserving both continuous skips (one passes the filter). Fixed signal SMA20, 5% stop first, adverse gap at open, no favorable price improvement, session 20 close expiry and 0.10 pp round trip. No variable slippage, borrow availability, financing or intraday sequencing model.

Use 12,000 paired moving-block draws of 63 signal sessions per block, seed 10065, with common starts across arms and sides, empty dates included and final block truncated to period length. Recompute denominators per draw. Zero undefined draws across reported contrasts. Percentile intervals cannot remove survivorship, dependence across blocks, shared schedules, repeated selection or the short validation history.
