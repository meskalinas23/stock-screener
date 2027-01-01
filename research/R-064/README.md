# R-064 · Capping the target at a confirmed opposing swing

**The cap failed the prespecified test.** Target hits increased by 0.972 pp full and 1.286 pp in reused validation, both below 2 pp. Profitable fractions rose, but net per fill and per eligible key fell in both periods. The intervals include zero for both net differences. The evidence does not establish a net benefit.

## Original → capped

Period|Side|Group|Keys|Fills|Hit %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|3704|3702|19.206 → 20.178|38.142 → 38.412|0.521 → 0.485|0.521 → 0.485|11.288 → 10.889|15.350 → 15.042
Earlier|Both|all|1271|1269|16.076 → 17.258|39.953 → 40.110|0.297 → 0.245|0.296 → 0.244|6.126 → 6.226|6.048 → 6.198
Recent|Both|all|2433|2433|20.838 → 21.702|37.197 → 37.526|0.638 → 0.611|0.638 → 0.611|11.288 → 10.889|15.350 → 15.042
Reset|Both|all|2447|2447|20.760 → 21.618|37.229 → 37.556|0.631 → 0.605|0.631 → 0.605|11.288 → 10.889|15.350 → 15.042
Development|Both|all|1281|1281|21.155 → 21.624|39.500 → 39.813|1.326 → 1.311|1.326 → 1.311|11.288 → 10.889|15.350 → 15.042
Validation|Both|all|1166|1166|20.326 → 21.612|34.734 → 35.077|-0.133 → -0.171|-0.133 → -0.171|4.928 → 4.722|4.624 → 4.623

## Paired differences in pp with 95% intervals

Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---
Full|Both|all|0.972 [0.594, 1.446]|0.270 [0.085, 0.442]|-0.036 [-0.109, 0.015]|-0.036 [-0.109, 0.015]
Earlier|Both|all|1.182 [0.490, 1.860]|0.158 [0.000, 0.480]|-0.052 [-0.126, 0.072]|-0.052 [-0.125, 0.072]
Recent|Both|all|0.863 [0.439, 1.533]|0.329 [0.103, 0.545]|-0.028 [-0.071, 0.014]|-0.028 [-0.071, 0.014]
Reset|Both|all|0.858 [0.439, 1.532]|0.327 [0.103, 0.545]|-0.026 [-0.071, 0.014]|-0.026 [-0.071, 0.014]
Development|Both|all|0.468 [0.147, 0.936]|0.312 [0.000, 0.594]|-0.014 [-0.074, 0.040]|-0.014 [-0.074, 0.040]
Validation|Both|all|1.286 [0.534, 2.072]|0.343 [0.000, 0.754]|-0.039 [-0.094, 0.006]|-0.039 [-0.094, 0.006]

## What changed

- 499 full targets changed in 46 months. In validation 167 changed across 11 months, clearing 100 and six. February and July each accounted for 24. February supplied five of the 15 additional hits. October improved by 20.01 summed return points while March lost 16.62. Seven validation months deteriorated.
- Full target/stop/expiry counts moved from 711/2118/873 to 747/2109/846. Nine stops and 27 expiries became hits. Reduced payouts on original hits cost 302.61 summed points. Total deterioration across worse trades was 315.48 against 181.96 gained, including 53.23 of avoided losses. Net change was −133.53. These sums precede nominal weighting.
- Validation moved from 237/725/204 to 252/721/193. Four stops and 11 expiries became hits. Original hits gave up 100.25 points. Total deterioration of 107.05 outweighed 62.06 gained including 20.40 of loss reduction. Net change was −44.99. Even within changed validation trades, hits rose 23.35% to 32.34% while mean net fell 0.511% to 0.241%.
- Both drawdown measures and loss tails passed the 10% relative guard. Full p95/p99 loss went from 6.749/12.522% to 6.729/12.522%. Validation stayed at 6.683/12.798%. Full adverse gaps fell from 305 to 303, validation stayed at 94. Worst full loss was 30.24% in both arms.
- No simultaneous stop and target bars occurred. Five changed full targets touched on the entry day (summed difference −1.23 points), including one in validation (+6.11). A target selected after the opening fill may miss that touch. Daily bars cannot establish order latency, liquidity or queue priority.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-064 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-064/audit.py research/R-013
(cd research/R-064 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

[Key index](keys.csv) references R-013 schedule files by zero-based part and one-based data row excluding headers. W/L/E/S denote target, stop, expiry and skip in original then capped order. The script regenerates seven price-bearing ledgers locally with all pivot levels and targets, checked by [ledger hashes](local.sha256). See [side and subgroup tables](tables.md), [metrics](metrics.csv), [paired tests](intervals.csv), [migrations](migrations.csv) and [monthly sums](monthly.csv). Subgroup net/key uses group keys. per_original uses all period-side keys. Unchanged includes skips at zero.

## Protocol and limits

Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset starts separately on that date for 504 sessions, with development before 2026 and reused validation thereafter. Preserve frozen schedules, 25-session boundary purges and next-open fills, including two continuous skips beyond the signal SMA20. No signal regeneration when positions close early.

Freeze centers t−17 through t−3 using strict highs for longs and strict lows for shorts against two bars each side through t−1. At fill choose the nearest level strictly between entry and fixed signal SMA20, latest center on ties (none selected on a tie). Otherwise retain SMA20. Start on entry day with fixed 5% stop first, adverse gap at open, no favorable improvement, session 20 close expiry and 0.10 pp round trip. A second scan checks levels and first-touch outcomes.

Paired percentile intervals use 12,000 common 63-session moving-block draws per period, seed 10064, including empty signal dates and truncating the last block. Undefined counts are in intervals.csv (zero for pooled full and validation). Clustering, overlapping trades, shared schedules, repeated testing and few validation blocks limit inference. The frozen universe remains exposed to survivorship bias. No fresh holdout or regime filter.

Drawdown uses additive 1% nominal per fill by signal or exit date, without marking open positions. Full peak concurrent positions fell from 211 to 210 with 275 same-name overlaps in each arm. Exposure can exceed capital. These diagnostics omit financing, borrow availability and variable slippage.
