# R-071 · Cover 60% of shorts at a favorable 5% move

**The pooled point estimates passed all prespecified thresholds. Absolute profitability remains unproven.** The fraction of whole trades finishing positive rose 5.078 percentage points full and 5.575 points in reused validation. The SMA20 hit rate was unchanged. Full net per fill increased from 0.521% to 0.636%. Validation still lost 0.045% per fill, versus 0.133% lost originally. Its paired net improvement interval includes zero.

**Shorts still lost money in both periods.** Their mean net moved from −1.093% to −0.753% full and −0.403% to −0.140% in validation. Unchanged longs averaged +1.345% full and +0.003% in validation. This side was chosen after seeing R-070. The same observations cannot independently validate that choice. No live change is supported.

## Original → short-only partial

Period|Side|Group|Keys|Fills|Hit %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|3704|3702|19.206 → 19.206|38.142 → 43.220|0.521 → 0.636|0.521 → 0.636|11.288 → 11.428|15.350 → 15.693
Earlier|Both|all|1271|1269|16.076 → 16.076|39.953 → 45.784|0.297 → 0.457|0.296 → 0.457|6.126 → 4.645|6.048 → 5.407
Recent|Both|all|2433|2433|20.838 → 20.838|37.197 → 41.882|0.638 → 0.730|0.638 → 0.730|11.288 → 11.428|15.350 → 15.693
Reset|Both|all|2447|2447|20.760 → 20.760|37.229 → 41.888|0.631 → 0.725|0.631 → 0.725|11.288 → 11.428|15.350 → 15.693
Development|Both|all|1281|1281|21.155 → 21.155|39.500 → 43.326|1.326 → 1.426|1.326 → 1.426|11.288 → 11.428|15.350 → 15.693
Validation|Both|all|1166|1166|20.326 → 20.326|34.734 → 40.309|-0.133 → -0.045|-0.133 → -0.045|4.928 → 4.315|4.624 → 4.128

## Paired differences in percentage points with 95% intervals

Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---
Full|Both|all|0.000 [0.000, 0.000]|5.078 [3.308, 6.948]|0.115 [0.029, 0.204]|0.115 [0.029, 0.204]
Earlier|Both|all|0.000 [0.000, 0.000]|5.831 [3.469, 7.500]|0.161 [0.026, 0.256]|0.160 [0.026, 0.255]
Recent|Both|all|0.000 [0.000, 0.000]|4.686 [2.757, 8.083]|0.091 [0.010, 0.249]|0.091 [0.010, 0.249]
Reset|Both|all|0.000 [0.000, 0.000]|4.659 [2.757, 8.081]|0.095 [0.010, 0.249]|0.095 [0.010, 0.249]
Development|Both|all|0.000 [0.000, 0.000]|3.825 [1.721, 11.921]|0.101 [-0.003, 0.478]|0.101 [-0.003, 0.478]
Validation|Both|all|0.000 [0.000, 0.000]|5.575 [3.345, 8.195]|0.088 [-0.025, 0.226]|0.088 [-0.025, 0.226]

## Contribution and risk

Period | Short partials | Active months | Positive trades before → after | Stops turned positive | Expiries turned positive | Still negative after partial
---|---:|---:|---:|---:|---:|---:
Full | 547 | 47 | 1,412 → 1,600 | 146 | 42 | 7
Reused validation | 195 | 11 | 405 → 470 | 57 | 8 | 3

- The 195 validation partials exceeded 100 across six months. No positive trade turned negative. The original target/stop/expiry counts remained 711/2,118/873 full and 237/725/204 validation. These classify final exits. Profitability uses combined net.
- All changes came from shorts. Full improvements summed to 1,261.92 return points including 905.16 of reduced losses. Smaller gains cost 835.64 points, leaving +426.28. Validation improvements of 437.91 included 329.17 of reduced losses against 335.49 forgone, leaving +102.42. Totals precede nominal weighting.
- July and October 2026 contributed +56.66 and +57.52 points, together exceeding the entire validation gain. March 2026 contributed −23.98. The largest full monthly gain was +62.26 in January 2023. October 2025 lost 27.39 relative to control.
- Both drawdowns and both loss tails passed the 10% relative worsening guard. Full exit-booked drawdown rose 2.24% relatively, from 15.350% to 15.693%. Full p95/p99 loss moved from 6.749/12.522% to 6.729/12.513%. Validation moved from 6.683/12.798% to 6.508/12.798%. Percentiles use the lower order statistic among negative trades. Adverse stop gaps remained 305 full and 94 validation.

## Replay and bias checks

Use the original next regular open, fixed signal SMA20, 5% stop, adverse gaps at open and session 20 close expiry. Leave longs unchanged. A short qualifies only if the fixed target lies strictly below 95% of the fill. One full short had a closer or equal target. Cover 60% once at the threshold, then 40% at original exit. No favorable gap improvement or extended hours. Split the 0.10 pp cost into 0.06 and 0.04. An ordinary later stop yields +0.90% combined, but gaps can erase that gain.

- A stop takes priority over a new partial. Five conflicts occurred full and none in validation. Of 78 entry-day threshold touches full, 74 received partial fills. All 27 validation touches received fills. Favorable opening gaps beyond the partial level received threshold pricing on 82 full and 28 validation fills. Both profit levels executed at their own prices on 18 full and seven validation bars. Daily ranges cannot resolve order latency or intraday sequencing.
- Signal drawdown books the combined result retrospectively. Exit drawdown books each weighted net leg on its actual date. Initial size is 1% nominal without compounding or a cash cap. Full peak slots remained 211 with 275 same-name overlaps. Residual positions keep a slot. No open marks, financing, variable slippage or borrow constraints.
- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset starts separately on that date for 504 sessions with development before 2026 and reused validation thereafter. Preserve 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. Both continuous skips remain zero. No regeneration, other filter, regime test, parameter search or final holdout access.
- Paired percentile intervals use 12,000 common 63-session moving-block draws per period, seed 10071, including empty signal dates and truncating the last block. Denominators are recomputed per draw. All 12,000 draws are undefined for the structurally empty long partial subsets. All other contrasts had zero undefined draws. Partial subsets are known only after entry. Shared schedules, cross-block dependence, survivor selection, repeated testing and few validation blocks limit inference.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-071 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

R-071 verifies the seven R-070 ledger hashes, then compares every short row including dates, prices, weights and cash flows (1,251 full and 682 reset). All matched. All 2,453 full and 1,765 reset long keys retained their original exits and net, including skips. The script writes seven local ledgers with original keys, leg dates, execution levels, weights, costs, net cash flows per 100 nominal and paired changes. Only [ledger hashes](local.sha256) are published for those rows. Two runs reproduced all files. All six pooled exit drawdowns also matched independent sums of dated leg flows.

See [tables](tables.md), [metrics](metrics.csv), [intervals](intervals.csv), [paired outcomes](migrations.csv) and [monthly totals](monthly.csv). In subgroup tables net/key uses subgroup keys. per_original in metrics uses all period-side keys. changed counts actual partial fills. W/L/E in migrations count partials by final target/stop/expiry. The entry_touch flag there refers to the partial threshold, while entry_touches in metrics counts original target touches.