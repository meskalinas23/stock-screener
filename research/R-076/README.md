# R-076 · Fixed 3% annual short borrow stress

**The validation profitability requirement failed.** Across 1,166 reused validation fills, R-075 averaged +0.01376% before borrow and −0.00674% after the hypothetical charge. Net per original opportunity also turned negative. The implied pooled break-even annual rate was 2.0135%. The scenario uses no observed lending prices.

The sample, profitable-share, target and risk limits passed. Full pooled mean remained positive at +0.68960%. Shorts alone averaged −0.59498% full and −0.02561% in validation after carry. No long or gross trade outcome changed.

## Reconciliation

Sample | Overnight shorts | Calendar days | Debit (summed pp) | Net before → after (summed pp) | Wins lost | Break-even annual rate
---|---|---|---|---|---|---
Full pooled | 1,084 | 10,437 | 86.975 | 2,639.878 → 2,552.903 | 3 | 91.0564%
Full shorts | 1,084 | 10,437 | 86.975 | −657.343 → −744.318 | 3 | Already negative
Validation pooled | 331 | 2,868 | 23.900 | 16.041 → −7.859 | 1 | 2.0135%
Validation shorts | 331 | 2,868 | 23.900 | 13.937 → −9.963 | 1 | 1.7494%

Rows within each period share the same debit. At 1% initial nominal per fill, 104.37 and 28.68 portfolio notional-days cost 0.86975 and 0.23900 portfolio percentage points respectively. Each charged short pays 3.00 pp × calendar days / 360 once at its actual exit, including intervening weekends and holidays. Same-day trades pay zero, as do longs. The original 0.10 pp round trip stays in both arms.

Break-even equals 360 × aggregate pre-borrow net in percentage points / total short days. Zero days make the rate undefined. Negative algebraic rates flag an existing loss even at zero borrow. The high full pooled rate includes long gains and does not measure the viability of shorts on their own.

## Matched outcomes

Cover is frozen R-075 at zero borrow. Carry applies the fixed charge. Complete 5% covers are separate from actual SMA20 executions.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|cover|3704|3702|547|548|1965|642|14.803|43.409|0.713|0.713|11.626|15.928
Full|Both|all|carry|3704|3702|547|548|1965|642|14.803|43.328|0.690|0.689|11.643|15.942
Full|SHORT|all|cover|1251|1251|547|0|615|89|0.000|46.523|-0.525|-0.525|7.947|7.992
Full|SHORT|all|carry|1251|1251|547|0|615|89|0.000|46.283|-0.595|-0.595|8.678|8.719
Validation|Both|all|cover|1166|1166|195|168|665|138|14.408|40.566|0.014|0.014|3.906|3.882
Validation|Both|all|carry|1166|1166|195|168|665|138|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|SHORT|all|cover|389|389|195|0|174|20|0.000|52.442|0.036|0.036|1.138|1.232
Validation|SHORT|all|carry|389|389|195|0|174|20|0.000|52.185|-0.026|-0.026|1.239|1.329

## Carry minus cover in percentage points with paired 95% intervals

Period|Side|Group|Versus|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---
Full|Both|all|cover|0.000 [0.000, 0.000]|-0.081 [-0.189, 0.000]|-0.023 [-0.033, -0.016]|-0.023 [-0.033, -0.016]
Earlier|Both|all|cover|0.000 [0.000, 0.000]|-0.158 [-0.458, 0.000]|-0.035 [-0.050, -0.023]|-0.035 [-0.050, -0.023]
Recent|Both|all|cover|0.000 [0.000, 0.000]|-0.041 [-0.092, 0.000]|-0.018 [-0.028, -0.011]|-0.018 [-0.028, -0.011]
Reset|Both|all|cover|0.000 [0.000, 0.000]|-0.041 [-0.092, 0.000]|-0.017 [-0.028, -0.011]|-0.017 [-0.028, -0.011]
Development|Both|all|cover|0.000 [0.000, 0.000]|0.000 [0.000, 0.000]|-0.015 [-0.040, -0.006]|-0.015 [-0.040, -0.006]
Validation|Both|all|cover|0.000 [0.000, 0.000]|-0.086 [-0.171, 0.000]|-0.020 [-0.022, -0.017]|-0.020 [-0.022, -0.017]

## Checks and limitations

- The 331 overnight validation shorts spanned 11 signal months, clearing 100 and six months. February 2026 signals generated the largest validation debit (4.267 summed points). November booked the largest validation exit debit (3.700). Both monthly views reconcile to the same total.
- Pooled profitable share fell 0.081 pp full and 0.086 pp in validation, within 0.5 pp. Both drawdowns and both loss tails stayed within 10% relative worsening. Full loss p95/p99 stayed at 6.729/12.522%. Validation p95 stayed at 6.508% and p99 rose from 12.798% to 12.823%. Loss percentiles use the lower order statistic among negative trades.
- Preserve next regular open, fixed signal SMA20, 5% stop first, adverse gaps at open, no favorable improvement and session 20 expiry. When a short target is strictly below 95% of entry, cover all at 95% on first eligible regular touch including entry day. There were 547 and 195 covers, 281 and 88 adverse stop gaps, and five and zero conflicting touches full and validation. Daily data cannot resolve intraday timing.
- Full peak positions remained 211 with 262 same-name overlaps. Signal drawdown attributes final results retrospectively. Exit drawdown books the debit at actual exit. Fixed nominal accounting omits open marks, cash constraints, changing loan balances, locates, recalls, other financing and variable slippage.
- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18 split at 2024-12-16. Reset starts separately on that date for 504 sessions with development before 2026 and reused validation thereafter. Preserve 3,704 and 2,447 keys after 41 split purges, 68 end purges and 84 unresolved exclusions per schedule. Both continuous skips remain zero. No replacements, rate search, capacity filter, regime test or holdout access.
- Paired percentile intervals use 12,000 common moving-block draws of 63 signal sessions, seed 10076, including empty dates and truncating the final block. Recompute denominators per draw. Charged long subsets are empty with all draws undefined. All other contrasts had zero undefined draws. Charged status depends on realized holding time. Intervals reflect sample variation under a fixed charge, not uncertainty in the rate. Overlap, survivorship, post hoc selection and reused validation limit inference.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-076 directory and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-075/audit.py research/R-013 research/R-071
(cd research/R-075 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-076/audit.py research/R-013 research/R-075
(cd research/R-076 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. All 18 zero-borrow panels matched R-075. Only [hashes](local.sha256) are public for the two locally regenerated ledgers.

See [all tables](tables.md), [metrics](metrics.csv), [paired intervals](intervals.csv), [cost reconciliation](costs.csv) and [monthly costs](monthly.csv). W/C/L/E record SMA20, full 5% cover, stop and expiry. Subgroup net/key uses subgroup keys. per_original uses all period-side keys. Monthly before and after use signal cohorts. exit_debit uses booking month.