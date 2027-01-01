# R-068 · Abrupt displacement from the signal SMA20

**The filter failed the prespecified test.** The final adverse move had to cover at least half the distance to the mean. Target hits fell by 3.511 percentage points in the full sample and 0.396 points in reused validation. Both missed the required 2-point gain. Mean net per fill fell in both periods. Validation net per original opportunity improved slightly because the 880 excluded fills collectively lost money, but remained negative.

## Outcomes

W/L/E count targets, stops and expiries. Rates use fills. Net/original shows each group's contribution over all original keys in that period and side. The excluded group shows outcomes forgone. Skips and exclusions contribute zero to filtered net. DD is additive booked drawdown in percent.

Period|Side|Group|Keys|Fills|W/L/E|Hit %|Positive %|Net/fill %|Net/original %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|base|3704|3702|711/2118/873|19.206|38.142|0.521|0.521|11.288|15.350
Full|Both|retained|943|943|148/518/277|15.695|39.661|0.394|0.100|2.098|2.570
Full|Both|excluded|2761|2759|563/1600/596|20.406|37.622|0.565|0.420|9.679|13.299
Validation|Both|base|1166|1166|237/725/204|20.326|34.734|-0.133|-0.133|4.928|4.624
Validation|Both|retained|286|286|57/178/51|19.930|33.916|-0.346|-0.085|1.303|1.712
Validation|Both|excluded|880|880|180/547/153|20.455|35.000|-0.063|-0.048|4.288|3.789

## Retained minus baseline in percentage points with paired 95% intervals

Period|Side|Hit Δ|Positive Δ|Net/fill Δ|Net/original Δ
---|---|---|---|---|---
Full|Both|-3.511 [-6.089, -1.549]|1.519 [-1.355, 4.008]|-0.127 [-0.599, 0.248]|-0.420 [-1.236, 0.234]
Earlier|Both|-6.277 [-10.689, -2.536]|3.563 [-1.440, 7.688]|-0.080 [-0.788, 0.589]|-0.237 [-1.433, 0.533]
Recent|Both|-1.711 [-3.873, 0.237]|0.219 [-2.119, 3.598]|-0.140 [-0.559, 0.354]|-0.516 [-1.471, 0.482]
Reset|Both|-1.497 [-3.863, 0.306]|0.292 [-2.119, 3.651]|-0.117 [-0.559, 0.370]|-0.505 [-1.471, 0.482]
Development|Both|-2.506 [-5.607, 0.220]|1.336 [-2.380, 7.675]|-0.020 [-0.885, 0.985]|-1.009 [-2.448, 1.157]
Validation|Both|-0.396 [-2.627, 2.096]|-0.818 [-3.451, 2.604]|-0.214 [-0.688, 0.316]|0.048 [-0.529, 0.516]

## Coverage, concentration and risk

- The 286 retained validation fills across 11 active months cleared the minimum of 100 across six. Validation hit rates declined 1.292 pp for longs and gained 1.493 pp for shorts. Both side intervals span zero. The full profitable share rose despite fewer target hits because 226 of 277 retained expiries were profitable. Validation profitable share declined.
- Full frequency fell from 75.55 to 19.24 fills per calendar month. April 2025 contributed 90 fills and +453.13 summed net points, exceeding the full retained total of +371.88. February 2026 had the most validation fills (50). October lost 68.63 points against a total validation loss of 99.09. These sums precede nominal weighting.
- Both booked DD measures and both loss tails passed the 10% relative deterioration limit. Full p95/p99 loss fell from 6.749/12.522% to 6.488/10.892%. Validation fell from 6.683/12.798% to 5.764/9.535%. Percentiles use the lower order statistic among negative returns. Retained adverse stop gaps numbered 68 full and 21 in validation. No simultaneous stop and target touches occurred. Worst retained full loss was 20.88%.
- Full peak positions fell from 211 to 52 and same-name overlaps from 275 to two. Lower exposure contributes to smaller drawdowns. Positions have 1% nominal size with no cash cap. Signal booking assigns eventual net retrospectively. Exit booking omits open marks. Neither measures funded portfolio risk.

## Reproduce offline

Use original baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-068 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-068/audit.py research/R-013
(cd research/R-068 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 503-name universe has 454 names represented in the keys and 88,512 distinct archived OHLC bars. Two one-ULP closes above high were preserved (IP 2023-01-20 and DOC 2023-10-04).

The script regenerates full-ledger.csv and reset-ledger.csv locally with ticker, side, dates, both closes, fixed target, g, D, A, decision and outcomes. Only [ledger hashes](local.sha256) are published for these rows. See [all side and period tables](tables.md), [metrics](metrics.csv), [intervals and gates](intervals.csv) and [monthly sums](monthly.csv). mean_eligible uses group keys and per_original uses the full period-side denominator.

## Protocol and limitations

Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset begins separately on that date for 504 sessions, development before 2026 and reused validation from 2026. Preserve 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. No regeneration, gap exclusion, regime filter, tuning or final holdout access.

With g = +1 long and −1 short, D = g × (signal SMA20 − signal close) and A = g × (previous close − signal close). Require D > 0 and 2A ≥ D. Both schedules had zero nonpositive distances and zero exact half-distance ties. Synthetic tests cover equality and nonpositive D. A midpoint check verified all decisions. Only completed closes through the signal date enter the calculation. Reset retained 597 of 2,447 keys. Both continuous skips were in the excluded group.

Replay next regular open, fixed signal SMA20, 5% stop first, adverse gaps at open, no favorable improvement, session 20 close expiry and 0.10 pp round trip. Daily bars cannot resolve sequencing. Variable slippage, borrow availability and financing are omitted.

Use 12,000 paired 63-session moving-block draws per period, seed 10068, shared starts across arms and sides, empty signal dates included, last block truncated. Recompute denominators each draw. No undefined draws occurred. Percentile intervals cannot remove survivor selection, dependence across blocks, overlapping schedules or repeated validation. The short validation history limits inference.
