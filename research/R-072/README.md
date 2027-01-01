# R-072 · Sensitivity of R-071 to removing 63 consecutive signal sessions

**All 946 full and 181 reused validation omissions passed the comparative gates.** The smallest validation improvement was +4.322 percentage points in profitable share and +0.01575 pp in net per fill. At least 125 partial covers across eight months remained. SMA20 hits were identical between arms in every comparison.

**Absolute validation performance remained weak.** The intact candidate lost 0.045% per fill. After omission its mean was negative in 139 of 181 validation windows, with a median of −0.197%. Shorts contributed all the improvement but still lost money in 141 validation omissions and every full omission. Long outcomes were unchanged. The validation interval for the intact net improvement includes zero. The short-only rule was selected after R-070 and this diagnostic adds no independent observations.

## Exhaustive omission results

Each cell gives minimum / median / maximum. Gains are candidate minus original in percentage points. Risk changes are relative percentages. Each primary gate had zero failures and zero undefined cases.

Measure | Full | Reused validation
---|---|---
Profitable share gain | 4.597 / 5.087 / 6.210 | 4.322 / 5.371 / 7.673
Net per fill gain | 0.08819 / 0.11454 / 0.15585 | 0.01575 / 0.07192 / 0.21177
Net per original key gain | 0.08814 / 0.11447 / 0.15574 | 0.01575 / 0.07192 / 0.21177
Candidate net per fill (%) | 0.002 / 0.648 / 1.060 | −0.379 / −0.197 / 0.391
Partial covers | 477 / 516 / 543 | 125 / 144 / 161
Active signal months | 43 / 45 / 46 | 8 / 9 / 9
Signal drawdown change | −24.19 / 1.24 / 1.80 | −30.65 / −13.78 / −8.18
Exit drawdown change | −18.41 / 2.24 / 2.79 | −25.02 / −12.71 / −8.20
Loss p95 change | −1.50 / 0 / 1.51 | −4.59 / 0 / 6.06
Loss p99 change | −5.80 / 0 / 6.15 | −11.02 / 0 / 5.71

[Summary by metric](summary.csv) includes every panel and gate. The four secondary panels are descriptive. Earlier p99 loss worsened by over 10% in 9 of 442 omissions (maximum 19.108%). Development retained only 77–111 partials, below the validation count threshold in 119 of 199 cases. Recent and reset each had 442 windows with no failures.

[Full](Full.csv) · [Earlier](Earlier.csv) · [Recent](Recent.csv) · [Reset](Reset.csv) · [Development](Development.csv) · [Validation](Validation.csv)

Each file contains inclusive bounds, remaining denominators, absolute metrics, deltas, side contributions and failed tests. Side contributions use pooled fills so the two sides sum to the pooled mean. Empty failure fields mean all tests passed. The tests require at least +2 pp profitable share, strictly positive net gains per fill and retained original key, unchanged targets, at least 100 partials across six months in validation and no more than 10% relative deterioration in either drawdown or loss tail.

## Intact original → candidate

Period|Side|Group|Keys|Fills|Hit %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|3704|3702|19.206 → 19.206|38.142 → 43.220|0.521 → 0.636|0.521 → 0.636|11.288 → 11.428|15.350 → 15.693
Earlier|Both|all|1271|1269|16.076 → 16.076|39.953 → 45.784|0.297 → 0.457|0.296 → 0.457|6.126 → 4.645|6.048 → 5.407
Recent|Both|all|2433|2433|20.838 → 20.838|37.197 → 41.882|0.638 → 0.730|0.638 → 0.730|11.288 → 11.428|15.350 → 15.693
Reset|Both|all|2447|2447|20.760 → 20.760|37.229 → 41.888|0.631 → 0.725|0.631 → 0.725|11.288 → 11.428|15.350 → 15.693
Development|Both|all|1281|1281|21.155 → 21.155|39.500 → 43.326|1.326 → 1.426|1.326 → 1.426|11.288 → 11.428|15.350 → 15.693
Validation|Both|all|1166|1166|20.326 → 20.326|34.734 → 40.309|-0.133 → -0.045|-0.133 → -0.045|4.928 → 4.315|4.624 → 4.128

## Intact paired differences in pp with 95% intervals

Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---
Full|Both|all|0.000 [0.000, 0.000]|5.078 [3.308, 6.948]|0.115 [0.029, 0.204]|0.115 [0.029, 0.204]
Earlier|Both|all|0.000 [0.000, 0.000]|5.831 [3.469, 7.500]|0.161 [0.026, 0.256]|0.160 [0.026, 0.255]
Recent|Both|all|0.000 [0.000, 0.000]|4.686 [2.757, 8.083]|0.091 [0.010, 0.249]|0.091 [0.010, 0.249]
Reset|Both|all|0.000 [0.000, 0.000]|4.659 [2.757, 8.081]|0.095 [0.010, 0.249]|0.095 [0.010, 0.249]
Development|Both|all|0.000 [0.000, 0.000]|3.825 [1.721, 11.921]|0.101 [-0.003, 0.478]|0.101 [-0.003, 0.478]
Validation|Both|all|0.000 [0.000, 0.000]|5.575 [3.345, 8.195]|0.088 [-0.025, 0.226]|0.088 [-0.025, 0.226]

## Method and limitations

- Each panel of N sessions yields N−62 windows, stride one, including empty dates without wrapping. Delete identical signal cohorts and their denominators. All retained legs keep their original dates even inside the block (up to 211 retained final exits full and 89 validation). Two runs matched byte for byte. A separate row scan checked keys and pooled gains for every window. Adjacent windows share 62 sessions. Failure counts describe sensitivity and cannot be interpreted as independent success probabilities.
- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset starts separately then for 504 sessions, 261 development and 243 reused 2026 validation. Preserve 3,704 and 2,447 original keys after 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. Two continuous skips remain zero unless omitted. No regeneration, fitting, regime test, date selection or holdout access.
- Keep next regular open, fixed signal SMA20, 5% stop first, adverse gaps at open, no favorable improvement, session 20 close expiry. All longs stay unchanged. Cover 60% of shorts once at 95% of entry only if the target lies strictly below that level. Include entry day and book both levels separately if touched without stopping. Allocate 0.10 pp cost pro rata. Combine net once per trade. Exit drawdown books each leg on its actual date. Signal drawdown assigns eventual net retrospectively. Loss percentiles use lower order statistics among negative trades.
- Intact July and October 2026 together contributed +114.18 summed net points versus +102.42 validation overall. Full exposure peaked at 211 nominal 1% positions with 275 same-name overlaps. No cash cap or open marks. Daily bar sequencing, execution latency, survivor selection, shared schedules, omitted borrow, financing and variable slippage limit inference.
- Intact R-071 paired percentile intervals use 12,000 common 63-session moving-block draws, seed 10071, including empty dates, truncating the final block and recomputing denominators. All 12,000 draws are undefined for structurally empty long partial subsets only. Partial and unchanged subsets depend on subsequent outcomes.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-072 directory and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-072/omit.py research/R-013 research/R-071
(cd research/R-072 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

R-071 verifies the seven R-070 ledger hashes, then compares every short row including dates, prices, weights and cash flows (1,251 full and 682 reset). All matched. All 2,453 full and 1,765 reset long keys retained their original exits and net, including skips. R-071 writes seven local ledgers with original keys, leg dates, execution levels, weights, costs, net cash flows per 100 nominal and paired changes. Only [ledger hashes](local.sha256) are published for those rows. Two runs reproduced all files. All six pooled exit drawdowns also matched independent sums of dated leg flows.

Verified intact aggregates are copied unchanged from the frozen candidate. See [tables](tables.md), [metrics](metrics.csv), [intervals](intervals.csv), [paired outcomes](migrations.csv) and [monthly totals](monthly.csv). In subgroup tables net/key uses subgroup keys. per_original in metrics uses all period-side keys. changed counts actual partial fills. W/L/E in migrations count partials by final target/stop/expiry. The entry_touch flag there refers to the partial threshold, while entry_touches in metrics counts original target touches.