# R-075 · Cover 100% versus 60% of qualifying shorts

**The pooled point estimates passed the assigned thresholds against R-071.** Closing the residual added seven profitable trades full and three in reused validation. Net per fill rose 0.077 and 0.059 percentage points respectively, both above 0.02. Both net/key estimates improved. All 547 full and 195 validation exits matched R-071 cover events. Validation covered 11 active months.

**Validation averaged +0.01376% per fill after modeled costs.** The paired net improvement interval includes zero. Just 1.38 additional basis points per fill would erase the observed validation mean. Shorts alone averaged −0.525% full and +0.036% in validation. This result is exploratory and sensitive to execution costs and repeated selection.

## Three matched arms

Base is intact original. Test is uncapped R-071. Cover is R-075. The 5% exit column counts complete threshold exits only. R-071 partial covers leave residual shares eligible for the SMA20 target. All rates use fills.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|base|3704|3702|0|711|2118|873|19.206|38.142|0.521|0.521|11.288|15.350
Full|Both|all|test|3704|3702|0|711|2118|873|19.206|43.220|0.636|0.636|11.428|15.693
Full|Both|all|cover|3704|3702|547|548|1965|642|14.803|43.409|0.713|0.713|11.626|15.928
Validation|Both|all|base|1166|1166|0|237|725|204|20.326|34.734|-0.133|-0.133|4.928|4.624
Validation|Both|all|test|1166|1166|0|237|725|204|20.326|40.309|-0.045|-0.045|4.315|4.128
Validation|Both|all|cover|1166|1166|195|168|665|138|14.408|40.566|0.014|0.014|3.906|3.882

## Cover minus comparator in percentage points with paired 95% intervals

Period|Side|Group|Versus|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---
Full|Both|all|test|-4.403 [-5.584, -3.063]|0.189 [0.032, 0.362]|0.077 [0.019, 0.135]|0.077 [0.019, 0.135]
Full|Both|all|base|-4.403 [-5.584, -3.063]|5.267 [3.443, 7.153]|0.192 [0.046, 0.338]|0.192 [0.046, 0.338]
Earlier|Both|all|test|-4.255 [-5.440, -2.374]|0.158 [0.000, 0.336]|0.107 [0.019, 0.172]|0.107 [0.019, 0.171]
Earlier|Both|all|base|-4.255 [-5.440, -2.374]|5.989 [3.522, 7.603]|0.268 [0.047, 0.429]|0.267 [0.047, 0.429]
Recent|Both|all|test|-4.480 [-6.536, -2.879]|0.206 [0.040, 0.505]|0.061 [0.007, 0.166]|0.061 [0.007, 0.166]
Recent|Both|all|base|-4.480 [-6.536, -2.879]|4.891 [2.954, 8.417]|0.152 [0.018, 0.416]|0.152 [0.018, 0.416]
Reset|Both|all|test|-4.414 [-6.536, -2.877]|0.204 [0.040, 0.505]|0.063 [0.007, 0.166]|0.063 [0.007, 0.166]
Reset|Both|all|base|-4.414 [-6.536, -2.877]|4.863 [2.954, 8.417]|0.158 [0.018, 0.416]|0.158 [0.018, 0.416]
Development|Both|all|test|-3.044 [-7.176, -1.808]|0.156 [0.000, 0.451]|0.067 [-0.002, 0.322]|0.067 [-0.002, 0.322]
Development|Both|all|base|-3.044 [-7.176, -1.808]|3.981 [1.796, 12.371]|0.168 [-0.005, 0.805]|0.168 [-0.005, 0.805]
Validation|Both|all|test|-5.918 [-7.502, -4.384]|0.257 [0.000, 0.870]|0.059 [-0.017, 0.150]|0.059 [-0.017, 0.150]
Validation|Both|all|base|-5.918 [-7.502, -4.384]|5.832 [3.656, 8.594]|0.146 [-0.044, 0.374]|0.146 [-0.044, 0.374]

## What changed

- Actual SMA20 executions fell by 163 full and 69 in validation. On the original matched paths, 711 of 3,702 and 237 of 1,166 reached SMA20 before stop or expiry, unchanged by construction. Only 548 and 168 actually executed there under R-075, all longs. A 5% cover never counts as an SMA20 execution, even if both levels traded that session.
- The last 40% now books +1.96 points per trigger after costs instead of its later outcome. Full residual losses avoided totaled 368.41 points and positive residual payouts replaced totaled 1,156.34. Relative to R-071, improvements of 841.28 outweighed 557.09 of upside forgone. Validation avoided 133.44 of residual losses and replaced 447.36 of positive residual payouts. Improvements of 291.94 outweighed 223.66 forgone. These are summed return points before nominal weighting.
- No profitable trades became losses. Versus original, 195 trades turned positive full and 68 in validation. Versus R-071, validation positive count moved from 470 to 473. July and October 2026 contributed +37.77 and +38.35 points, exceeding the total validation improvement of +68.28.
- Time to final exit declined by 4,888 position sessions full and 1,673 in validation, averaging 8.94 and 8.58 sessions saved per trigger. In 25 and eight cases respectively, both exits occurred on the same date. Overall holding time fell from 10.13 to 8.81 sessions full and 8.93 to 7.50 in validation. No replacement trades or reinvestment.
- Full signal and exit drawdowns rose 1.73% and 1.49% relatively versus R-071. Both declined in validation. Full p95/p99 losses moved from 6.729/12.513% to 6.729/12.522%. Validation stayed at 6.508/12.798%. These lower order statistics among negative trades passed the 10% risk limit.

## Protocol and bias checks

Use unchanged regular next-open entries and a fixed 5% stop, adverse gaps at open, fixed signal SMA20 and session 20 close expiry. Only shorts with SMA20 strictly below 95% of entry qualify. On first regular-session touch including entry day, cover all at 95% of fill without favorable improvement. Charge 0.10 pp once for +4.90% net. Keep all other outcomes. Every R-071 row was matched before the change. R-071 realizes its legs separately and R-075 realizes the entire position on the cover date.

- Stop first on conflicts (five full, zero validation). Entry-day covers numbered 74 and 27. Favorable opening breaches numbered 82 and 28. Both profit levels traded on 18 and seven trigger bars. Daily data cannot resolve order latency or sequencing. Adverse stop gaps numbered 281 and 88 under R-075.
- Pooled positions start at 1% nominal with no cash cap. Full peak slots remained 211 with 262 same-name overlaps under R-075. Signal drawdown assigns eventual net retrospectively. Exit drawdown books actual realizations and omits open marks. Financing, variable slippage and borrow constraints remain unmodeled.
- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset starts separately then for 504 sessions with development before 2026 and reused validation thereafter. Preserve 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. Both continuous skips remain zero. No capacity filter, regeneration, regime test, parameter search or holdout access.
- Paired percentile intervals use 12,000 common 63-session moving-block draws per period, seed 10075, empty dates included, last block truncated. Recompute denominators per draw. Empty long triggered subsets have 12,000 undefined draws. Other contrasts have none. Triggered subsets are known only after entry. Dependence across blocks, shared schedules, survivor selection, post hoc short selection and short validation history limit inference.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-075 directory and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-075/audit.py research/R-013 research/R-071
(cd research/R-075 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Both runs reproduced the same files. All six pooled exit drawdowns matched independent dated cash-flow sums. Seven local ledgers retain original, partial and full exit records. Only [ledger hashes](local.sha256) are published for those rows.

See [tables](tables.md), [metrics](metrics.csv), [paired intervals](intervals.csv), [outcome changes](migrations.csv) and [monthly totals](monthly.csv). W, C, L and E denote actual SMA20, complete 5% cover, stop and expiry. shadow_hits tracks the original path. Net/key uses subgroup keys and per_original uses all period-side keys. Residual columns always refer to R-071. Monthly increment is versus R-071.