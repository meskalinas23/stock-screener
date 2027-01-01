# R-066 · Return from a Cutler RSI extreme

**The crossing rule failed the prespecified test.** Only 31 of 1,166 reused validation fills qualified (2.66%). Eight active months cleared the six-month minimum, but 31 fills fell well short of 100. The validation target rate rose 5.481 pp with a paired interval spanning zero. The full increase was just 0.382 pp against a required 2 pp. The profitable fraction fell in both periods. Full net per fill and per original key turned negative, and the full p95 loss exceeded the relative deterioration limit.

## Outcomes

W/L/E count targets, stops and expiries. Rates use fills. Net/original shows each group's contribution over all original keys in that period and side. Excluded fills show the outcomes forgone. Skips and exclusions contribute zero to filtered net. DD is additive booked drawdown in percent.

Period|Side|Group|Keys|Fills|W/L/E|Hit %|Positive %|Net/fill %|Net/original %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|base|3704|3702|711/2118/873|19.206|38.142|0.521|0.521|11.288|15.350
Full|Both|retained|97|97|19/75/3|19.588|22.680|-0.649|-0.017|0.870|0.956
Full|Both|excluded|3607|3605|692/2043/870|19.196|38.558|0.553|0.538|10.826|14.888
Validation|Both|base|1166|1166|237/725/204|20.326|34.734|-0.133|-0.133|4.928|4.624
Validation|Both|retained|31|31|8/22/1|25.806|29.032|0.264|0.007|0.375|0.487
Validation|Both|excluded|1135|1135|229/703/203|20.176|34.890|-0.143|-0.140|4.963|4.652

## Retained minus baseline in percentage points with paired 95% intervals

Period|Side|Hit Δ|Positive Δ|Net/fill Δ|Net/original Δ
---|---|---|---|---|---
Full|Both|0.382 [-6.381, 7.626]|-15.461 [-23.871, -7.657]|-1.170 [-2.937, 0.996]|-0.538 [-1.536, 0.258]
Earlier|Both|2.674 [-16.348, 15.670]|-18.078 [-37.133, -4.934]|-0.279 [-4.993, 2.044]|-0.296 [-1.739, 0.548]
Recent|Both|-0.838 [-6.840, 10.055]|-14.120 [-22.078, -1.424]|-1.615 [-3.445, 1.295]|-0.664 [-1.884, 0.538]
Reset|Both|-0.760 [-6.841, 10.055]|-14.152 [-22.078, -1.424]|-1.607 [-3.445, 1.295]|-0.657 [-1.884, 0.538]
Development|Both|-6.449 [-11.488, 12.406]|-21.853 [-31.682, -7.692]|-3.434 [-5.265, -0.077]|-1.381 [-3.141, 1.170]
Validation|Both|5.481 [-4.254, 16.510]|-5.702 [-18.251, 8.785]|0.397 [-1.820, 3.113]|0.140 [-0.571, 0.626]

## Coverage, concentration and risk

- Validation had 28 retained longs with eight hits. All three retained shorts stopped out. One profitable expiry brought the total to nine positive fills. A higher target rate coexisted with fewer positive outcomes per fill because profitable expiries became rare.
- July 2026 supplied 11 of 31 fills and one hit, losing 29.91 summed return points. February contributed 30.49 points against 8.20 for validation overall. Full frequency fell from 75.55 to 1.98 fills per calendar month. March 2025 alone contributed 15 of 97 fills and lost 30.90 points. Monthly sums precede nominal weighting.
- Full p95 loss rose from 6.749% to 7.437%, a **10.193% relative increase** above the 10% limit. Full p99 fell from 12.522% to 11.761%. Validation p95/p99 was 6.898/7.891% versus 6.683/12.798%. Loss percentiles use the lower order statistic among negative returns. Retained adverse gaps numbered 12 full and four in validation. Worst loss was 13.717% and there were no simultaneous stop and target touches.
- Both booked DD measures passed. Full peak positions fell from 211 to six and same-name overlaps from 275 to zero. Much lower exposure limits the interpretation of smaller drawdowns. Each position has 1% nominal size with no cash cap. Booking ultimate net by signal date is retrospective. Exit booking omits open marks. Neither is a funded equity path.

## Reproduce offline

Use original baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-066 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-066/audit.py research/R-013
(cd research/R-066 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 503-name universe has 454 names represented in the keys and 88,512 distinct archived OHLC bars. Two one-ULP closes above high were retained (IP 2023-01-20 and DOC 2023-10-04).

[Keyed decisions](keys.csv) reference R-013 schedule files by zero-based part and one-based data row excluding headers. The script regenerates full-ledger.csv and reset-ledger.csv locally with paired closes, positive and absolute change sums, RSI values, decisions and outcomes. Check against [ledger hashes](local.sha256). See [all side and period tables](tables.md), [metrics](metrics.csv), [intervals and gates](intervals.csv) and [monthly sums](monthly.csv). mean_eligible uses group keys and per_original uses the full period-side denominator.

## Protocol and limits

Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset begins separately on that date for 504 sessions, development before 2026 and reused validation from 2026. Preserve 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. No regeneration, divergence condition, tuning, regime filter or final holdout access.

At t−1 and t use 100 times positive change sum divided by absolute change sum over the seven completed close changes ending on each date. Require prior <30 and current ≥30 for longs, prior >70 and current ≤70 for shorts. Exclude undefined values (none). A separate comparison of gains and losses without division confirmed every decision. Of 3,704 continuous keys, 890 lacked the prior extreme and 2,717 stayed extreme. Reset retained 65 of 2,447 keys. Neither of the two continuous skips qualified.

Replay original next regular open, fixed signal SMA20, 5% stop first, adverse gaps at open, no favorable improvement, session 20 close expiry and 0.10 pp round trip. Daily bars cannot resolve sequencing. Variable slippage, borrow availability and financing are omitted.

Use 12,000 paired 63-session moving-block draws per period, seed 10066, shared starts across arms and sides, empty signal dates included, final block truncated. Recompute denominators each draw. Percentile intervals omit undefined draws and report their counts. Pooled primary contrasts had none. For validation shorts 108 draws had no retained fills. Three identical losses cannot capture the range of possible short outcomes, even with resampling. Survivor selection, shared schedules, clustered signals, repeated validation and few blocks limit inference.
