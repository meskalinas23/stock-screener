# R-073 · Delay the short partial cover to the next regular open

**All pooled point thresholds passed against the original.** Whole-trade profitable share increased 3.674 percentage points full and 3.945 points in reused validation. Original SMA20 hit rates were unchanged. Net per fill and per eligible key increased in both periods, although the validation interval for the improvement includes zero.

**Validation still lost 0.090% per fill.** Immediate R-071 lost 0.045% and the original lost 0.133%. Shorts alone averaged −0.793% full and −0.276% in validation after delay. Longs stayed unchanged at +1.345% and +0.003%. These post hoc observations provide no independent confirmation.

## Original → delayed short cover

Period|Side|Group|Keys|Fills|Hit %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|3704|3702|19.206 → 19.206|38.142 → 41.815|0.521 → 0.623|0.521 → 0.622|11.288 → 11.424|15.350 → 15.653
Earlier|Both|all|1271|1269|16.076 → 16.076|39.953 → 44.129|0.297 → 0.437|0.296 → 0.437|6.126 → 4.903|6.048 → 5.558
Recent|Both|all|2433|2433|20.838 → 20.838|37.197 → 40.608|0.638 → 0.719|0.638 → 0.719|11.288 → 11.424|15.350 → 15.653
Reset|Both|all|2447|2447|20.760 → 20.760|37.229 → 40.621|0.631 → 0.714|0.631 → 0.714|11.288 → 11.424|15.350 → 15.653
Development|Both|all|1281|1281|21.155 → 21.155|39.500 → 42.389|1.326 → 1.446|1.326 → 1.446|11.288 → 11.424|15.350 → 15.653
Validation|Both|all|1166|1166|20.326 → 20.326|34.734 → 38.679|-0.133 → -0.090|-0.133 → -0.090|4.928 → 4.348|4.624 → 4.158

## Delayed minus original in pp with paired 95% intervals

Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---
Full|Both|all|0.000 [0.000, 0.000]|3.674 [2.443, 5.043]|0.101 [0.022, 0.186]|0.101 [0.022, 0.186]
Earlier|Both|all|0.000 [0.000, 0.000]|4.177 [2.656, 5.522]|0.140 [0.023, 0.222]|0.140 [0.023, 0.221]
Recent|Both|all|0.000 [0.000, 0.000]|3.411 [2.014, 5.767]|0.081 [0.001, 0.233]|0.081 [0.001, 0.233]
Reset|Both|all|0.000 [0.000, 0.000]|3.392 [2.014, 5.767]|0.083 [0.001, 0.233]|0.083 [0.001, 0.233]
Development|Both|all|0.000 [0.000, 0.000]|2.888 [1.279, 8.915]|0.121 [0.013, 0.524]|0.121 [0.013, 0.524]
Validation|Both|all|0.000 [0.000, 0.000]|3.945 [2.368, 5.505]|0.042 [-0.057, 0.137]|0.042 [-0.057, 0.137]

## Delayed minus immediate R-071

Period | Positive share Δ (pp) | Net/fill Δ (pp) | Net/key Δ (pp) | Wins gained / lost
---|---|---|---|---
Full | −1.405 [−2.173, −0.730] | −0.01373 [−0.04219, 0.01363] | −0.01372 [−0.04214, 0.01361] | 2 / 54
Validation | −1.630 [−3.403, −0.618] | −0.04540 [−0.11057, −0.01701] | −0.04540 [−0.11057, −0.01701] | 2 / 21

- Full had 552 threshold touches including 78 on entry day. On the trigger session five stops, 18 targets and seven expiries ended the position. Three stops and one target at the next open took priority. This left 518 delayed covers versus 547 immediate. Of these, 233 executed better than threshold and 285 worse, including 12 at or above the short entry price.
- Validation had 195 touches including 27 on entry day. Seven trigger-day targets, one expiry and one next-open stop left 186 covers across 11 signal months, clearing 100 across six. Of these, 75 executed better and 111 worse, including two at or above entry.
- Execution shortfall is 60% times the cover price excess over threshold divided by entry, in percentage points. Matched covers cost 91.94 summed points full and 63.54 validation. Cancellations offset 41.12 and 10.60 respectively relative to immediate execution. Original target differences were zero.
- Versus original, 136 losses turned positive full (95 stops, 41 expiries) and 46 in validation (38 stops, eight expiries). No original wins were lost. Still, 56 delayed covers ended in net losses full and 21 in validation. Gains forgone totaled 754.63 and 332.58 points. Improvements totaled 1,130.09 and 382.06. July and October 2026 together contributed +96.85 points against +49.48 across validation. Sums precede nominal weighting.
- Both drawdowns and loss tails stayed within 10% relative worsening. Full exit-booked drawdown rose 1.97% relatively. Full p95/p99 losses moved from 6.749/12.522% to 6.729/12.522%. Validation moved from 6.683/12.798% to 6.508/12.798%. Percentiles use the lower order statistic among negative trades. Adverse stop gaps remained 305 full and 94 validation.

## Execution and limitations

- Preserve next regular open entry, fixed signal SMA20, 5% stop first, adverse gaps at open, no favorable target improvement and session 20 close expiry. Only shorts with SMA20 strictly below 95% of entry qualify. Use the first regular-session low at or below that threshold. If the position survives the day and the next open is strictly between target and stop, cover 60% at that actual open before intraday events. Leave 40% on the original exit. In 23 full and four validation trades the residual exited later that day. No extended hours.
- Allocate 0.10 pp cost pro rata. Count positive combined net once per trade. Signal drawdown assigns eventual net retrospectively. Exit drawdown books weighted net legs on their actual dates. Full peak slots remained 211 with 275 same-name overlaps. Initial position size is 1% nominal with no cash cap or open marks. Actual auction access, slippage, liquidity, financing and borrow are unmodeled.
- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset starts separately then for 504 sessions with development before 2026 and reused validation thereafter. Preserve 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. Both continuous skips remain zero. No regeneration, parameter search, regime filter or holdout access.
- Paired percentile intervals use 12,000 common 63-session moving-block draws per period, seed 10073, including empty signal dates and truncating the last block. Recompute denominators per draw. Structurally empty long partial subsets have 12,000 undefined draws. Partial subsets depend on future execution. Shared schedules, clustered signals, survivor selection, post hoc short selection, repeated validation and few blocks limit inference.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-073 directory and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-073/audit.py research/R-013 research/R-071
(cd research/R-073 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

The replay reconciles every immediate row to the verified R-071 ledgers before applying the delay. Seven local ledgers record triggers, next opens, gaps, cancellations, leg costs and net flows per 100 nominal. Only [ledger hashes](local.sha256) are published. Two runs matched and independent leg sums reproduced all six pooled exit drawdowns.

See [tables](tables.md), [metrics](metrics.csv), [intervals versus original](intervals.csv), [differences versus immediate](latency.csv), [outcome changes versus original](migrations.csv) and [monthly totals](monthly.csv). Subgroups use delayed fills. Unchanged means no delayed cover versus original, including cancellations. Net/key uses subgroup keys and per_original uses all period-side keys. W/L/E classify final targets, stops and expiries. In migrations, entry_touch, partial_open_gap, stop_conflict and same_bar_target refer to trigger conditions. changed counts executed delayed covers.