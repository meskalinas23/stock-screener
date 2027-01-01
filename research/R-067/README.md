# R-067 · Excluding unfilled adverse gaps on the signal day

**The filter failed the prespecified test.** Target hits increased by 0.770 pp full and 0.458 pp in reused validation. Both fell short of 2 pp and both paired intervals include zero. Full profitable share fell 2.200 pp. Net per fill fell from 0.521% to 0.186% and net per original key fell from 0.521% to 0.127%. Validation improved on both net measures but remained negative.

## Outcomes

W/L/E count targets, stops and expiries. Rates use fills. Net/original shows each group's contribution over all original keys in the period and side. The excluded group shows outcomes forgone. Skips and excluded keys contribute zero to the filtered strategy. DD is additive booked drawdown in percent.

Period|Side|Group|Keys|Fills|W/L/E|Hit %|Positive %|Net/fill %|Net/original %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|base|3704|3702|711/2118/873|19.206|38.142|0.521|0.521|11.288|15.350
Full|Both|retained|2520|2518|503/1515/500|19.976|35.941|0.186|0.127|10.618|13.019
Full|Both|excluded|1184|1184|208/603/373|17.568|42.821|1.234|0.394|2.151|2.608
Validation|Both|base|1166|1166|237/725/204|20.326|34.734|-0.133|-0.133|4.928|4.624
Validation|Both|retained|842|842|175/521/146|20.784|35.392|-0.029|-0.021|3.506|3.367
Validation|Both|excluded|324|324|62/204/58|19.136|33.025|-0.402|-0.112|1.648|2.123

## Retained minus baseline in percentage points with paired 95% intervals

Period|Side|Hit Δ|Positive Δ|Net/fill Δ|Net/original Δ
---|---|---|---|---|---
Full|Both|0.770 [-0.598, 2.746]|-2.200 [-3.990, -0.361]|-0.335 [-0.820, 0.128]|-0.394 [-0.983, 0.090]
Earlier|Both|1.945 [0.071, 5.191]|-3.531 [-5.699, -1.577]|-0.235 [-0.762, 0.174]|-0.258 [-1.083, 0.235]
Recent|Both|0.029 [-1.573, 2.275]|-1.474 [-3.914, 0.874]|-0.395 [-1.042, 0.198]|-0.466 [-1.222, 0.155]
Reset|Both|-0.084 [-1.586, 2.275]|-1.376 [-3.910, 0.874]|-0.387 [-1.042, 0.199]|-0.457 [-1.222, 0.154]
Development|Both|-0.580 [-2.673, 5.256]|-3.217 [-6.453, -0.033]|-0.829 [-1.616, 0.253]|-0.975 [-1.865, 0.189]
Validation|Both|0.458 [-0.584, 1.201]|0.658 [-0.561, 1.806]|0.104 [-0.090, 0.285]|0.112 [-0.106, 0.233]

## Coverage, concentration and risk

- The 842 retained validation fills across 11 active months cleared the minimum of 100 across six months. Long and short validation hit rates gained 0.392 and 0.231 pp respectively. The full sample averaged 51.39 retained fills per calendar month versus 75.55 originally.
- Excluded trades had fewer full-period hits but 299 profitable expiries across 1,184 fills, compared with 402 across 2,518 retained fills. Exclusion removed an average 1.234% net per excluded fill full, versus −0.402% in validation.
- April 2025 accounted for 1,313.65 of 1,460.63 excluded net percentage points full. Retained trades also clustered that month with 246 fills and +1,183.45 points against +468.78 over the whole period. In validation February had the most retained fills (140), while October lost 192.42 points against a cumulative loss of 24.28. Monthly sums precede nominal weighting.
- Both DD measures and both loss percentiles passed the 10% relative worsening limit. Full p95/p99 loss fell from 6.749/12.522% to 6.729/11.553%. Validation fell from 6.683/12.798% to 6.248/12.522%. Percentiles use the lower order statistic among negative returns. Adverse **stop** gaps numbered 212 retained full and 67 in validation. These occur after selection and differ from the signal gap. No simultaneous stop and target touches occurred. Worst retained full loss was 22.84%.
- Full peak positions fell from 211 to 134 and same-name overlaps from 275 to 146. Lower exposure contributes to smaller drawdowns. Each position has 1% nominal size with no cash cap. Signal booking assigns eventual net retrospectively. Exit booking omits open marks. Neither measures funded portfolio risk.

## Reproduce offline

Use original baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-067 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-067/audit.py research/R-013
(cd research/R-067 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 503-name universe has 454 names represented in the keys and 88,512 distinct archived OHLC bars. Two one-ULP closes above high were preserved (IP 2023-01-20 and DOC 2023-10-04).

The locally generated keys.csv decisions reference R-013 schedule files by zero-based part and one-based data row excluding headers. The script regenerates full-ledger.csv and reset-ledger.csv locally with both compared extremes, absolute and percentage gap, dates, decision and outcome. Automatic approval review rejected public upload of per-trade gap percentages and outcomes. All three keyed files remain local. Verify keys.csv against [output hashes](outputs.sha256) and the ledgers against [ledger hashes](local.sha256). See [all side and period tables](tables.md), [metrics](metrics.csv), [intervals and gates](intervals.csv) and [monthly sums](monthly.csv). mean_eligible uses group keys and per_original uses the full period-side denominator.

## Protocol and limitations

Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset begins separately on that date for 504 sessions, development before 2026 and reused validation from 2026. Preserve 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. No signal regeneration, extra RSI test, regime filter, threshold tuning or final holdout access.

For longs exclude when signal high is below prior low. For shorts exclude when signal low exceeds prior high. Divide positive adverse separation by the prior edge for gap_pct in percent, otherwise zero. One exact touch qualified in each schedule. Synthetic boundary tests cover both directions. Only the completed regular bars at t−1 and t enter the filter. Reset excluded 701 of 2,447 keys. Both continuous skips passed the filter and remained unfilled.

Replay next regular open, fixed signal SMA20, 5% stop first, adverse gaps at open, no favorable improvement, session 20 close expiry and 0.10 pp round trip. Daily bars cannot resolve sequencing. Variable slippage, borrow availability and financing are omitted.

Use 12,000 paired 63-session moving-block draws per period, seed 10067, shared starts across arms and sides, empty signal dates included, last block truncated. Recompute denominators for every draw. No undefined draws occurred. Percentile intervals cannot remove survivor selection, dependence across blocks, overlapping schedules or repeated validation. The short validation history limits inference.
