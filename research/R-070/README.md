# R-070 · Sell 60% at a favorable 5% move

**More trades finished profitable, but the rule failed the full-period expectancy requirement.** Profitable share rose 14.452 percentage points full and 16.638 points in reused validation. The original SMA20 hit rate stayed fixed. Full net per fill fell from 0.521% to 0.262% and net per original key fell by 0.259 pp. Validation improved by 0.051 pp per fill but remained negative. Both net difference intervals include zero.

## Original → partial rule

Period|Side|Group|Keys|Fills|Hit %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|3704|3702|19.206 → 19.206|38.142 → 52.593|0.521 → 0.262|0.521 → 0.262|11.288 → 6.717|15.350 → 7.426
Earlier|Both|all|1271|1269|16.076 → 16.076|39.953 → 50.906|0.297 → 0.038|0.296 → 0.038|6.126 → 5.188|6.048 → 4.898
Recent|Both|all|2433|2433|20.838 → 20.838|37.197 → 53.473|0.638 → 0.379|0.638 → 0.379|11.288 → 6.717|15.350 → 7.426
Reset|Both|all|2447|2447|20.760 → 20.760|37.229 → 53.412|0.631 → 0.373|0.631 → 0.373|11.288 → 6.717|15.350 → 7.426
Development|Both|all|1281|1281|21.155 → 21.155|39.500 → 55.269|1.326 → 0.787|1.326 → 0.787|11.288 → 6.717|15.350 → 7.426
Validation|Both|all|1166|1166|20.326 → 20.326|34.734 → 51.372|-0.133 → -0.082|-0.133 → -0.082|4.928 → 2.921|4.624 → 2.807

## Paired differences in percentage points with 95% intervals

Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---
Full|Both|all|0.000 [0.000, 0.000]|14.452 [11.642, 16.871]|-0.259 [-0.701, 0.113]|-0.259 [-0.701, 0.113]
Earlier|Both|all|0.000 [0.000, 0.000]|10.954 [9.974, 11.962]|-0.258 [-0.716, 0.074]|-0.258 [-0.713, 0.074]
Recent|Both|all|0.000 [0.000, 0.000]|16.276 [12.665, 19.428]|-0.259 [-0.858, 0.307]|-0.259 [-0.858, 0.307]
Reset|Both|all|0.000 [0.000, 0.000]|16.183 [12.665, 19.410]|-0.257 [-0.858, 0.305]|-0.257 [-0.858, 0.305]
Development|Both|all|0.000 [0.000, 0.000]|15.769 [11.258, 21.550]|-0.538 [-1.447, 0.682]|-0.538 [-1.447, 0.682]
Validation|Both|all|0.000 [0.000, 0.000]|16.638 [11.542, 20.964]|0.051 [-0.317, 0.362]|0.051 [-0.317, 0.362]

## What drove the change

Period | Partial fills | Active months | Net positive before → after | Stops turned positive | Expiries turned positive | Still negative after partial
---|---:|---:|---:|---:|---:|---:
Full | 1,886 | 47 | 1,412 → 1,947 | 446 | 89 | 21
Reused validation | 583 | 11 | 405 → 599 | 174 | 20 | 7

- The 583 validation partials cleared 100 fills across six months. No profitable trade became a loss. Original target/stop/expiry counts remained 711/2,118/873 full and 237/725/204 validation. Counts describe the final exit. Profitability uses the combined position.
- Full improvements totaled 3,608.90 return points including 2,680.58 of reduced losses. Smaller gains cost 4,567.27 points, leaving −958.37. Average positive trade fell from 9.700% to 5.166%. Validation improvements of 1,290.50 included 992.62 of reduced losses against 1,231.03 forgone, leaving +59.47. Validation net per fill changed −0.055 pp long and +0.263 pp short.
- April 2025 had 254 partials and a −1,150.00 point difference, larger than the full decline. October 2026 contributed +166.29 points versus +59.47 across validation. February 2026 had the most validation partials (90) and lost 47.11 points relative to control. Sums are before nominal weighting.
- Both booked drawdowns and both loss tails passed the 10% relative worsening guard. Full p95/p99 losses fell from 6.749/12.522% to 6.584/11.787%. Validation fell from 6.683/12.798% to 6.477/12.522%. Percentiles use the lower order statistic among negative trades. Worst full loss remained 30.238%. Adverse stop gaps remained 305 full and 94 validation.

## Replay and bias checks

Use the same next regular open, fixed signal SMA20, original 5% stop, adverse gaps at open and session 20 close expiry. Keep the entire original exit when the target is closer than or equal to the threshold (12 full, nine validation). Otherwise exit 60% once at 1.05 times entry long or 0.95 short and keep 40% on the original exit. No favorable gap improvement. Allocate the 0.10 pp cost as 0.06 and 0.04 on split trades. An ordinary later stop gives +0.90% combined, but gaps can erase that gain.

- A stop takes priority over a new partial on the same bar. Full had 12 such conflicts, including seven on entry day. Validation had none. Of 414 full entry-day threshold touches, 407 received a partial. All 90 validation touches received one. Entry-day order latency could prevent execution.
- Favorable opens beyond the partial level received threshold pricing on 284 full and 101 validation fills. Two other full opening breaches were denied by stop priority. Both profit levels executed at their respective prices on 66 full and 23 validation bars. Daily ranges cannot resolve intraday order. The replay checks first touch against the original exit day.
- Signal-booked drawdown assigns the combined result retrospectively to the signal. Exit-booked drawdown realizes each weighted net leg on its own date. Positions start at 1% nominal without compounding or a cash cap. Full peak slots remained 211 with 275 same-name overlaps. A residual position occupies a slot until its final exit. No open marks, financing, variable slippage or borrow constraints.
- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset starts independently on that date for 504 sessions with development before 2026 and reused validation thereafter. Preserve 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. Both continuous skips remain zero. No signal regeneration, extra filter, regime test, tuning or final holdout access.
- Paired percentile intervals use 12,000 common 63-session moving-block draws per period, seed 10070, including empty signal dates and truncating the final block. Recompute denominators per draw. Zero undefined draws. Dependence across blocks, repeated validation, shared schedules, survivorship and few validation blocks limit inference. Partial and unchanged subsets are defined after entry and cannot be used as advance filters.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-070 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

The script writes seven local ledgers with original keys, leg dates, execution levels, weights, costs, net cash flows per 100 nominal and paired changes. Only [ledger hashes](local.sha256) are published for those rows. Two runs reproduced all files. All six pooled exit drawdowns also matched independent sums of dated leg flows.

See [tables](tables.md), [metrics](metrics.csv), [intervals](intervals.csv), [paired outcomes](migrations.csv) and [monthly totals](monthly.csv). In subgroup tables net/key uses subgroup keys. per_original in metrics uses all period-side keys. changed counts actual partial fills. W/L/E in migrations count partials by final target/stop/expiry. The entry_touch flag there refers to the partial threshold, while entry_touches in metrics counts original target touches.