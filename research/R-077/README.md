# R-077 • Five-session short expiry

**Hypothesis failed.** Pooled net per fill improved by 0.097 pp full and 0.047 pp in reused validation, both above the 0.02 pp requirement. Both new pooled means per key and fill were positive. Profitable share increased only 0.486 pp and 0 pp against a 1 pp minimum. The combined target-before-stop rate fell 5.348 and 5.660 pp as earlier expiry removed later covers. SMA20 hits alone were unchanged. Full-period shorts still lost 0.307% per fill. The validation net lift interval includes zero. Exploratory evidence only, pending independent review.

## Outcomes

Carry uses R-076. Week closes remaining shorts at the fifth regular close after stop and profit checks, counting entry as day one. The closing order is predetermined. Either counts 5% covers plus fixed SMA20 hits. Rates use fills. Positive means strictly positive after costs.

## Outcomes

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|week|3704|3702|349|548|1712|1093|24.230|9.427|14.803|43.814|0.787|0.786|11.750|15.928
Full|SHORT|all|carry|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|week|1251|1251|349|0|362|540|27.898|27.898|0.000|47.722|-0.307|-0.307|5.698|5.747
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|week|1166|1166|129|168|594|275|25.472|11.063|14.408|40.480|0.041|0.041|3.498|3.812
Validation|SHORT|all|carry|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|week|389|389|129|0|103|157|33.162|33.162|0.000|52.185|0.116|0.116|1.335|1.432



## Week minus carry in pp with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|-5.348 [-7.294, -3.749]|-5.348 [-7.294, -3.749]|0.000 [0.000, 0.000]|0.486 [-0.262, 1.376]|0.097 [0.020, 0.180]|0.097 [0.020, 0.179]
Earlier|Both|all|carry|-6.935 [-9.832, -4.374]|-6.935 [-9.832, -4.374]|0.000 [0.000, 0.000]|1.340 [-0.456, 3.171]|0.184 [-0.023, 0.350]|0.184 [-0.023, 0.349]
Recent|Both|all|carry|-4.521 [-7.106, -2.891]|-4.521 [-7.106, -2.891]|0.000 [0.000, 0.000]|0.041 [-0.676, 0.589]|0.052 [0.000, 0.108]|0.052 [0.000, 0.108]
Reset|Both|all|carry|-4.495 [-7.106, -2.888]|-4.495 [-7.106, -2.888]|0.000 [0.000, 0.000]|0.041 [-0.676, 0.589]|0.052 [0.000, 0.108]|0.052 [0.000, 0.108]
Development|Both|all|carry|-3.435 [-9.076, -1.383]|-3.435 [-9.076, -1.383]|0.000 [0.000, 0.000]|0.078 [-0.602, 0.929]|0.056 [0.003, 0.192]|0.056 [0.003, 0.192]
Validation|Both|all|carry|-5.660 [-6.617, -4.781]|-5.660 [-6.617, -4.781]|0.000 [0.000, 0.000]|0.000 [-0.764, 0.981]|0.047 [-0.008, 0.110]|0.047 [-0.008, 0.110]

## Shortened trades

Period|Count|Signal months|Later cover / SMA / stop / expiry|Wins gained / lost|Sessions saved|Borrow days before → after|Pre-borrow Δ pp|Saved pp|Total Δ pp
---|---|---|---|---|---|---|---|---|---
Full|540|45|198 / 0 / 253 / 89|95 / 77|3717|10437 → 4926|314.221|45.925|360.146
Validation|157|11|66 / 0 / 71 / 20|28 / 28|986|2868 → 1439|43.197|11.908|55.106

Sums are trade percentage points before nominal sizing. Each changed key reconciles price effect plus saved debit. Validation cleared 100 changes across six months, but July 2026 accounted for 37.969 of 55.106 pp and February contributed −33.526. November 2023 contributed 98.894 pp full. Signal months contained up to 62 changes full and 27 validation.

Pooled risk passed the 10% relative deterioration limit on both booked drawdowns and conditional loss tails. Full p95/p99 loss magnitudes moved from 6.729/12.522 to 6.477/11.787%, validation from 6.508/12.823 to 6.180/12.710% using lower order statistics. Peak slots were 211 → 211 and 81 → 77. Same-name overlaps fell 262 → 249 and 67 → 64. Adverse gaps fell 281 → 245 and 88 → 78. Dual hits stayed at five and zero.

## Protocol and limits

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. Skips earn zero. Neither schedule replaces trades. Both arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Other expiries remain session 20. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all six panels and sides. Shortened is defined retrospectively by a later control exit, unchanged includes skips. Subsets describe attribution only. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in the intact schedule. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10077, common signal cohorts including empty sessions and a truncated final block. Empty shortened LONG samples have 12,000 undefined draws per measure. All populated samples had defined draws. [Changes](changes.csv) and [monthly contributions](monthly.csv) show displacement and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-077 directory and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-075/audit.py research/R-013 research/R-071
(cd research/R-075 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-076/audit.py research/R-013 research/R-075
(cd research/R-076 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-077/audit.py research/R-013 research/R-076
(cd research/R-077 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.
