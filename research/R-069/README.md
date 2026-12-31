# R-069 · Negative lag-one correlation of prior stock returns

**The filter failed the prespecified test.** Target hits increased by 0.893 percentage points full and 0.750 points in reused validation. Both missed the required 2-point gain. Full net per fill rose from 0.521% to 0.644%, but excluding 1,677 fills averaging +0.373% lowered net per original opportunity. Validation profitable share and net per fill both declined slightly. Validation net per original key improved by 0.050 pp because the 497 excluded fills averaged −0.118%, yet remained negative.

## Outcomes

W/L/E count targets, stops and expiries. Rates use fills. Net/original shows each group's contribution over all original keys in that period and side. The excluded group shows outcomes forgone. Skips and exclusions contribute zero to filtered net. DD is additive booked drawdown in percent.

Period|Side|Group|Keys|Fills|W/L/E|Hit %|Positive %|Net/fill %|Net/original %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|base|3704|3702|711/2118/873|19.206|38.142|0.521|0.521|11.288|15.350
Full|Both|retained|2026|2025|407/1149/469|20.099|38.272|0.644|0.352|6.226|7.283
Full|Both|excluded|1678|1677|304/969/404|18.128|37.984|0.373|0.169|5.308|8.136
Validation|Both|base|1166|1166|237/725/204|20.326|34.734|-0.133|-0.133|4.928|4.624
Validation|Both|retained|669|669|141/421/107|21.076|34.679|-0.144|-0.082|2.920|3.612
Validation|Both|excluded|497|497|96/304/97|19.316|34.809|-0.118|-0.050|2.419|2.017

## Retained minus baseline in percentage points with paired 95% intervals

Period|Side|Hit Δ|Positive Δ|Net/fill Δ|Net/original Δ
---|---|---|---|---|---
Full|Both|0.893 [0.050, 2.206]|0.130 [-1.273, 1.723]|0.123 [-0.079, 0.405]|-0.169 [-0.591, 0.207]
Earlier|Both|1.606 [0.563, 4.520]|0.482 [-1.097, 4.880]|0.267 [-0.053, 0.882]|0.010 [-0.626, 0.588]
Recent|Both|0.510 [-0.431, 1.651]|-0.043 [-1.394, 1.322]|0.048 [-0.213, 0.340]|-0.262 [-0.775, 0.232]
Reset|Both|0.524 [-0.453, 1.651]|-0.112 [-1.406, 1.316]|0.042 [-0.215, 0.339]|-0.263 [-0.775, 0.228]
Development|Both|0.337 [-1.640, 1.911]|0.052 [-2.619, 2.399]|0.162 [-0.362, 0.642]|-0.548 [-1.331, 0.476]
Validation|Both|0.750 [-0.485, 1.973]|-0.056 [-2.141, 0.956]|-0.011 [-0.324, 0.109]|0.050 [-0.355, 0.245]

## Coverage, concentration and risk

- The 669 validation fills across 11 active months cleared the minimum of 100 across six. Validation hit rates rose 0.750 pp long and 0.731 pp short. Both side intervals span zero. The full hit difference interval narrowly excludes zero, but repeated testing limits that evidence. Validation remains uncertain.
- Full frequency fell from 75.55 to 41.33 fills per calendar month. April 2025 contributed 177 retained fills and +1,503.03 summed net points, exceeding the full retained total of +1,304.53. February 2026 had the most validation fills (123). October lost 185.46 points against a total validation loss of 96.15. Monthly sums precede nominal weighting.
- Both booked DD measures and both loss tails passed the 10% relative deterioration limit. Full p95/p99 loss moved from 6.749/12.522% to 6.749/12.710%. Validation fell from 6.683/12.798% to 6.508/11.607%. Percentiles use the lower order statistic among negative returns. Retained adverse stop gaps numbered 167 full and 48 in validation. No simultaneous stop and target touches occurred. Worst retained full loss was 28.12%.
- Full peak positions fell from 211 to 107 and same-name overlaps from 275 to 90. Lower exposure contributes to smaller drawdowns. Positions have 1% nominal size with no cash cap. Signal booking assigns eventual net retrospectively. Exit booking omits open marks. Neither measures funded portfolio risk.

## Reproduce offline

Use original baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-069 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-069/audit.py research/R-013
(cd research/R-069 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 503-name universe has 454 names represented in the keys and 88,512 distinct archived OHLC bars. Two one-ULP closes above high were preserved (IP 2023-01-20 and DOC 2023-10-04).

The script regenerates full-ledger.csv and reset-ledger.csv locally with ticker, side, signal date, all 19 input dates, correlation, decision and outcomes. Only [ledger hashes](local.sha256) are published for these rows. See [all side and period tables](tables.md), [metrics](metrics.csv), [intervals and gates](intervals.csv) and [monthly sums](monthly.csv). mean_eligible uses group keys and per_original uses the full period-side denominator.

## Protocol and limitations

Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset begins separately on that date for 504 sessions, development before 2026 and reused validation from 2026. Preserve 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. No regeneration, displacement filter, regime filter, tuning or final holdout access.

For each stock use 19 completed closes from t−19 through t−1. Calculate 18 simple returns as consecutive close ratios minus one. Center returns 1–17 and 2–18 separately and retain either side only if their Pearson correlation is strictly negative. The signal-day return and next open are unavailable to the filter. The audit compares the centered calculation to NumPy and checks synthetic positive, negative, zero and constant cases.

The continuous schedule had 2,026 negative and 1,678 positive correlations, including one original skip in each group. Reset had 1,339 negative and 1,108 positive. **Neither schedule had any zero or undefined correlations.** The 17 pairs share returns with adjacent pairs. Estimates are noisy, individual moves can flip the sign, and nearby signals may share nearly the entire window. A negative estimate alone offers little evidence of a persistent reversal tendency.

Replay next regular open, fixed signal SMA20, 5% stop first, adverse gaps at open, no favorable improvement, session 20 close expiry and 0.10 pp round trip. Daily bars cannot resolve sequencing. Variable slippage, borrow availability and financing are omitted.

Use 12,000 paired 63-session moving-block draws per period, seed 10069, shared starts across arms and sides, empty signal dates included, last block truncated. Recompute denominators each draw. No undefined draws occurred. Percentile intervals cannot remove survivor selection, dependence across blocks, overlapping schedules or repeated validation. The short validation history limits inference.
