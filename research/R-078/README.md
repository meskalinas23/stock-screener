# R-078 • Upper wick longer than lower wick on short signals

**Hypothesis failed.** Short target rates gained 0.208 pp full and 0.589 pp in reused validation. Short profitable share fell 0.258 and 0.510 pp. Neither measure achieved the required 2 pp lift in either period. All four short intervals include zero. The pooled target rate and profitable share fell in both periods. Full pooled expectancy rose as short exposure dropped, even though retained shorts lost more per fill. Validation pooled net fell below control and remained negative on both denominators. No evidence for adoption.

## Outcomes

Carry denotes R-076. Wick requires a positive range and strictly longer upper wick on the completed short signal candle. Either counts full 5% covers plus fixed SMA20 hits before stops. Rates use fills. Positive means strictly positive after costs.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|wick|3704|3168|315|548|1704|601|27.241|9.943|17.298|42.771|0.894|0.764|11.722|15.974
Full|SHORT|all|carry|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|wick|1251|717|315|0|354|48|43.933|43.933|0.000|46.025|-0.651|-0.373|4.956|5.006
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|wick|1166|986|106|168|588|124|27.789|10.751|17.039|38.235|-0.020|-0.017|3.878|4.204
Validation|SHORT|all|carry|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|wick|389|209|106|0|97|6|50.718|50.718|0.000|51.675|-0.103|-0.055|0.702|0.794

## Wick minus carry in pp with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|-2.337 [-3.294, -1.386]|-4.833 [-5.970, -3.374]|2.495 [1.726, 3.016]|-0.556 [-1.490, 0.546]|0.204 [0.040, 0.362]|0.075 [-0.001, 0.141]
Full|SHORT|all|carry|0.208 [-2.155, 2.486]|0.208 [-2.155, 2.486]|0.000 [0.000, 0.000]|-0.258 [-2.325, 1.936]|-0.056 [-0.252, 0.161]|0.222 [-0.003, 0.385]
Validation|Both|all|carry|-3.343 [-4.240, -2.509]|-5.973 [-7.413, -4.756]|2.630 [1.976, 3.773]|-2.245 [-3.315, -0.693]|-0.013 [-0.142, 0.212]|-0.010 [-0.139, 0.108]
Validation|SHORT|all|carry|0.589 [-3.690, 2.781]|0.589 [-3.690, 2.781]|0.000 [0.000, 0.000]|-0.510 [-3.889, 2.330]|-0.077 [-0.435, 0.231]|-0.030 [-0.438, 0.306]

## Removed short trades

Period|Retained shorts|Active months|Excluded|Lost fills/month|Excluded cover / SMA / stop / expiry|Excluded profitable|Excluded net sum pp|Borrow days before → after|Debit saved pp
---|---|---|---|---|---|---|---|---|---
Full|717|47|534|10.90|232 / 0 / 261 / 41|249|−277.831|10437 → 5879|37.983
Validation|209|11|180|15.00|89 / 0 / 77 / 14|95|11.518|2868 → 1341|12.725

Excluded net includes the saved debit, so removing those trades changes summed trade returns by the opposite amount. Validation passed the minimum of 100 shorts across six signal months. Up to 62 full and 32 validation shorts remained in one month. January 2023 contributed +135.193 pp of the full change. Validation ranged from −29.248 pp in July to +60.308 pp in April 2026. These sums precede nominal sizing.

Both pooled booked drawdowns and loss tails met the 10% relative deterioration limit. Conditional loss p95/p99 using lower order statistics moved from 6.729/12.522 to 6.865/12.710% full and 6.508/12.823 to 6.683/12.710% validation. Peak slots moved from 211 to 211 and 81 to 71. Same-name overlaps fell from 262 to 228 and 67 to 58. Adverse gaps fell from 281 to 248 and 88 to 77. Dual hits moved from five to three and zero to zero.

## Protocol and limits

Using exact stored signal-day prices before entry, require H > L and H − max(O,C) > min(O,C) − L on shorts only. Exact rational and direct binary comparisons agreed. No signal bars were missing. No shorts had zero range. Ten full and five validation ties failed the strict test. The two archived full-schedule skips remain skips. Excluded shorts receive zero per original key, with no replacement or re-entry. All longs and retained outcomes were preserved. Every control fill was replayed and matched.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. Both arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover both arms for all six panels, sides and subsets. Retained includes original skips. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10078, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no wick fills, so all 12,000 fill-based differences are undefined. Excluded LONG also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify exclusions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-078 directory and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-075/audit.py research/R-013 research/R-071
(cd research/R-075 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-076/audit.py research/R-013 research/R-075
(cd research/R-076 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-078/audit.py research/R-013 research/R-076
(cd research/R-078 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.
