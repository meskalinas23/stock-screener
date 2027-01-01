# R-074 · Immediate short covers on identical 100-slot admissions

**The pooled point estimates passed all prespecified comparative thresholds.** Profitable share rose 5.424 percentage points full and 5.575 points in reused validation. Original target hits stayed fixed. Full net per fill rose from 0.298% to 0.421%. Both net denominators improved in validation, although their paired intervals include zero.

**Validation still lost 0.045% per fill.** Shorts averaged −0.753% full and −0.140% in validation after partial covers. Unchanged longs averaged +1.083% and +0.003%. The cap rejected only longs, so it removed no short covers. The short-side improvement is the same one observed in R-071. Validation did not test binding capacity. This post hoc comparison gives no independent evidence of profitability.

## Capped original → capped short-only partial

Period|Side|Group|Keys|Fills|Hit %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|3704|3466|18.379 → 18.379|37.450 → 42.874|0.298 → 0.421|0.278 → 0.394|9.071 → 9.211|10.158 → 10.502
Earlier|Both|all|1271|1269|16.076 → 16.076|39.953 → 45.784|0.297 → 0.457|0.296 → 0.457|6.126 → 4.645|6.048 → 5.407
Recent|Both|all|2433|2197|19.709 → 19.709|36.004 → 41.193|0.298 → 0.399|0.269 → 0.361|9.071 → 9.211|10.158 → 10.502
Reset|Both|all|2447|2211|19.629 → 19.629|36.047 → 41.203|0.292 → 0.397|0.264 → 0.358|9.071 → 9.211|10.158 → 10.502
Development|Both|all|1281|1045|18.852 → 18.852|37.512 → 42.201|0.765 → 0.889|0.624 → 0.725|9.071 → 9.211|10.158 → 10.502
Validation|Both|all|1166|1166|20.326 → 20.326|34.734 → 40.309|-0.133 → -0.045|-0.133 → -0.045|4.928 → 4.315|4.624 → 4.128

## Paired differences in percentage points with 95% intervals

Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---
Full|Both|all|0.000 [0.000, 0.000]|5.424 [3.758, 7.050]|0.123 [0.031, 0.210]|0.115 [0.028, 0.202]
Earlier|Both|all|0.000 [0.000, 0.000]|5.831 [3.497, 7.462]|0.161 [0.024, 0.256]|0.160 [0.024, 0.256]
Recent|Both|all|0.000 [0.000, 0.000]|5.189 [3.290, 8.221]|0.101 [0.008, 0.258]|0.091 [0.007, 0.246]
Reset|Both|all|0.000 [0.000, 0.000]|5.156 [3.289, 8.221]|0.105 [0.008, 0.258]|0.095 [0.007, 0.246]
Development|Both|all|0.000 [0.000, 0.000]|4.689 [2.302, 12.037]|0.124 [-0.004, 0.493]|0.101 [-0.003, 0.486]
Validation|Both|all|0.000 [0.000, 0.000]|5.575 [3.283, 8.183]|0.088 [-0.029, 0.224]|0.088 [-0.029, 0.224]

## Admissions and contributions

Schedule | Original keys | Original skips | Blocked longs | Blocked shorts | Accepted | Covers | Excluded covers | Peak slots
---|---|---|---|---|---|---|---|---
Full | 3,704 | 2 | 236 | 0 | 3,466 | 547 | 0 | 100
Reset | 2,447 | 0 | 236 | 0 | 2,211 | 327 | 0 | 100
Reused validation | 1,166 | 0 | 0 | 0 | 1,166 | 195 | 0 | 93

- Both schedules reached 100 positions on 11 sessions. Ten opening auctions rejected trades, all in March and April 2025. Process each schedule once in chronological order with ASCII ticker, side and signal priority. Release a slot only after the original exit date. Apply identical decisions in both arms without recycling proceeds, revisiting blocked keys or restarting at panel boundaries. Original skips and capacity rejections count zero per original opportunity. The skips column in metrics combines them.
- Validation had 195 covers across 11 active months, clearing 100 across six. Full positive outcomes rose from 1,298 to 1,486. Of the 188 gains, 146 came from stop exits and 42 from expiries. Validation rose from 405 to 470 with 57 stop and eight expiry conversions. No positive trades became losses. Seven partials full and three in validation still lost money. Final target/stop/expiry counts remained 637/1,997/832 full and 237/725/204 validation.
- Full improvements summed to 1,261.92 return points including 905.16 of reduced losses. Smaller gains cost 835.64 points, leaving +426.28. Validation improvements of 437.91 included 329.17 of reduced losses against 335.49 forgone, leaving +102.42. July and October 2026 together contributed +114.18, exceeding the entire validation improvement. Sums precede nominal weighting.
- Both drawdowns and both loss tails passed the 10% relative worsening guard. Full exit-booked drawdown rose 3.38% relatively. Full p95/p99 loss moved from 6.815/12.710% to 6.836/12.710%. Validation moved from 6.683/12.798% to 6.508/12.798%. Percentiles use the lower order statistic among negative trades. Adverse stop gaps remained 297 full and 94 validation.

## Replay and bias checks

Use the original next regular open, fixed signal SMA20, 5% stop, adverse gaps at open and session 20 close expiry. Leave longs unchanged. A short qualifies only if the fixed target lies strictly below 95% of the fill. One full short had a closer or equal target. Cover 60% once at the threshold, then 40% at original exit. No favorable gap improvement or extended hours. Split the 0.10 pp cost into 0.06 and 0.04. An ordinary later stop yields +0.90% combined, but gaps can erase that gain.

- A stop takes priority over a new partial. Five conflicts occurred full and none in validation. Of 78 entry-day threshold touches full, 74 received partial fills. All 27 validation touches received fills. Favorable opening gaps beyond the partial level received threshold pricing on 82 full and 28 validation fills. Both profit levels executed at their own prices on 18 full and seven validation bars. Daily ranges cannot resolve order latency or intraday sequencing.
- Signal drawdown books the combined result retrospectively. Exit drawdown books each weighted net leg on its actual date. Initial size is 1% nominal without compounding or a cash cap. Full peak slots were 100 with 212 same-name overlaps. A slot limit alone does not model funded capital. Residual positions keep a slot. No open marks, financing, variable slippage or borrow constraints.
- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset starts separately on that date for 504 sessions with development before 2026 and reused validation thereafter. Preserve 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. Both continuous skips remain zero. No regeneration, other filter, regime test, parameter search or final holdout access.
- Paired percentile intervals use 12,000 common 63-session moving-block draws per period, seed 10074, including empty signal dates and truncating the last block. Denominators are recomputed per draw. All 12,000 draws are undefined for the structurally empty long partial subsets. All other contrasts had zero undefined draws. Partial subsets are known only after entry. Shared schedules, cross-block dependence, survivor selection, repeated testing and few validation blocks limit inference.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-074 directory, [R-050 PR #51](https://github.com/meskalinas23/stock-screener/tree/9fd9c71b7c7fc13d182d73e592147e2e1281eb0b/research/R-050) at research/R-050 from immutable head `9fd9c71b7c7fc13d182d73e592147e2e1281eb0b` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-050/audit.py research/R-013
(cd research/R-050 && sha256sum -c outputs.sha256)
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-074/audit.py research/R-013 research/R-071 research/R-050
(cd research/R-074 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

R-074 verifies both reference manifests, matches all intact R-071 rows, independently reconstructs every admission and checks R-050 pre/post slot counts, accepted entries, exits, net, overlap and [daily occupancy](occupancy.csv). Both runs reproduced the same files. All six pooled exit drawdowns matched independent sums of dated leg flows. Seven local ledgers record keys, decisions, exit dates, prices, weights, costs and cash flows. Only [ledger hashes](local.sha256) are published for those rows.

See [tables](tables.md), [metrics](metrics.csv), [intervals](intervals.csv), [paired outcomes](migrations.csv) and [monthly totals](monthly.csv). In subgroup tables net/key uses subgroup keys. per_original in metrics uses all period-side keys. changed counts actual partial fills. W/L/E in migrations count partials by final target/stop/expiry. The entry_touch flag there refers to the partial threshold, while entry_touches in metrics counts original target touches.