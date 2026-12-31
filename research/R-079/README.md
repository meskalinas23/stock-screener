# R-079 • Skip shorts closing above the prior ten-session high

**The filter failed the assigned tests.** Short target rates fell 1.980 percentage points over the full sample and 7.105 points in reused validation. Profitable share fell 2.358 and 7.999 points. Both measures required a 2-point increase in each sample. All four short intervals include zero. Only 86 of 389 validation shorts remained across 11 months, below the 100-trade minimum.

Pooled target rates and profitable share also fell in both periods. Removing losing exposure improved full pooled expectancy, but retained shorts lost more per fill. Validation pooled net fell below control and remained negative on both denominators. The evidence does not support adoption.

## Outcomes

Carry denotes R-076. Filtered skips a short if its completed signal close strictly exceeds the maximum high from sessions t−10 through t−1. Either counts full 5% covers plus fixed SMA20 hits before stops. Rates use fills. Positive means strictly positive after costs.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2772|134|548|1520|570|24.603|4.834|19.769|42.063|1.087|0.813|11.830|16.142
Full|SHORT|all|carry|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|filtered|1251|321|134|0|170|17|41.745|41.745|0.000|43.925|-0.888|-0.228|2.942|2.849
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|863|37|168|533|125|23.754|4.287|19.467|35.574|-0.081|-0.060|4.104|4.188
Validation|SHORT|all|carry|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|filtered|389|86|37|0|42|7|43.023|43.023|0.000|44.186|-0.837|-0.185|0.861|0.764

## Filtered minus carry in pp with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|-4.975 [-6.573, -3.207]|-9.942 [-11.978, -7.198]|4.966 [3.470, 6.246]|-1.264 [-2.967, 1.223]|0.397 [0.093, 0.768]|0.124 [0.010, 0.248]
Full|SHORT|all|carry|-1.980 [-6.059, 4.168]|-1.980 [-6.059, 4.168]|0.000 [0.000, 0.000]|-2.358 [-6.538, 4.425]|-0.293 [-0.727, 0.347]|0.367 [0.032, 0.662]
Validation|Both|all|carry|-7.378 [-8.814, -5.149]|-12.436 [-15.176, -9.651]|5.059 [4.149, 6.881]|-4.907 [-6.798, -1.976]|-0.074 [-0.268, 0.223]|-0.053 [-0.209, 0.072]
Validation|SHORT|all|carry|-7.105 [-12.645, 4.523]|-7.105 [-12.645, 4.523]|0.000 [0.000, 0.000]|-7.999 [-13.730, 3.740]|-0.812 [-1.447, 0.210]|-0.159 [-0.615, 0.235]

## Removed short trades

Period|Retained shorts|Active months|Excluded|Lost fills/month|Excluded cover / SMA / stop / expiry|Excluded profitable|Excluded net sum pp|Borrow days before → after|Debit saved pp
---|---|---|---|---|---|---|---|---|---
Full|321|44|930|18.98|413 / 0 / 445 / 72|438|−459.380|10437 → 2180|68.808
Validation|86|11|303|25.25|158 / 0 / 132 / 13|165|62.038|2868 → 656|18.433

Excluded net already includes borrow. Removing those trades changes summed returns by the opposite amount. Up to 26 full and 17 validation shorts remained in one signal month. January 2023 contributed +181.773 pp of the full change. Validation ranged from −47.125 pp in June to +41.581 pp in April 2026. These sums precede nominal sizing.

Both pooled booked drawdowns and loss tails met the 10% relative deterioration limit. Conditional loss p95/p99 using lower order statistics moved from 6.729/12.522 to 6.878/12.710% full and 6.508/12.823 to 6.796/12.961% validation. Peak slots moved from 211 to 211 and 81 to 64. Same-name overlaps fell from 262 to 228 and 67 to 57. Adverse gaps fell from 281 to 219 and 88 to 77. Dual hits moved from five to two and zero to zero.

## Protocol and limits

The mask uses exact stored prices and the frozen regular-session calendar. Every short had all ten prior observations, with 12,510 checks full and 6,820 reset including 3,890 in validation. These counts include repeated observations. The signal bar was excluded from the maximum. Equality retains the short, with no ties observed. No wick rule or lookback search. The two original full-schedule skips remain skips. Excluded shorts receive zero per original key, with no replacement or re-entry. All longs and retained outcomes were preserved. Every control fill was replayed and matched.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. Both arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover both arms for all six panels, sides and subsets. Retained includes original skips. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10079, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded LONG also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify exclusions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-079 directory and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-075/audit.py research/R-013 research/R-071
(cd research/R-075 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-076/audit.py research/R-013 research/R-075
(cd research/R-076 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-079/audit.py research/R-013 research/R-076
(cd research/R-079 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.
