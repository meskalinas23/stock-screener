# R-089 — A 5% long profit cap raises win rates but cuts expectancy

**The prespecified net criteria fail.** In reused validation the cap added 63 profitable longs without losing a winner, but taking smaller profits reduced average long net from +0.222% to −0.047%. Pooled net per fill and per original key turned negative in both windows. Validation uncertainty includes zero for net differences. Exploratory only, pending independent review.

The daily R-085 rule ranks original longs by ascending signal (high − low) / close using exact fractions of archived floats, breaking ties by ASCII ticker. Keep the first ceil(n/2) before observing the open. No reranking, substitution, recycling or new entries. Both original R-085 ledgers matched byte for byte before replay. All shorts, skips and entry prices stay fixed, including 10,437 full and 2,868 validation short calendar days. A separate OHLC loop verified filled long prices and exit dates and independently reconstructed pooled exit drawdowns.

## Outcomes

carry = unfiltered R-076, filtered = primary R-085, cap = R-089. Rates use fills. Any TP counts only executed targets (P long cap, W signal SMA20, C short cover). On retained filled longs sell all at the lesser of fixed signal SMA20 and 1.05 × actual entry. Equality belongs to W and never occurred. P earns 4.90% net even when a bar also reaches SMA20. A higher high alone does not count as a W exit.

Period|Side|Group|Arm|Keys|Fills|Long cap|Short cover|SMA20|Stops|Expiry|Any TP %|Cap %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|0|547|548|1965|642|29.579|0.000|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|0|547|328|1358|417|33.019|0.000|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|cap|3704|2650|769|547|2|1194|138|49.736|29.019|20.642|0.075|52.000|-0.048|-0.035|5.277|5.215
Full|LONG|all|carry|2453|2451|0|0|548|1350|553|22.358|0.000|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|0|328|743|328|23.445|0.000|0.000|23.445|43.460|1.263|0.720|6.334|8.205
Full|LONG|all|cap|2453|1399|769|0|2|579|49|55.111|54.968|0.000|0.143|57.112|0.440|0.251|2.528|2.638
Validation|Both|all|carry|1166|1166|0|195|168|665|138|31.132|0.000|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|0|195|100|436|94|35.758|0.000|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|cap|1166|825|221|195|1|379|29|50.545|26.788|23.636|0.121|52.364|-0.037|-0.026|1.592|1.564
Validation|LONG|all|carry|777|777|0|0|168|491|118|21.622|0.000|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|0|100|262|74|22.936|0.000|0.000|22.936|38.073|0.222|0.124|2.194|2.699
Validation|LONG|all|cap|777|436|221|0|1|205|9|50.917|50.688|0.000|0.229|52.523|-0.047|-0.026|1.329|1.482

## Paired differences

Cap minus the indicated control, percentage points with 95% intervals. Both long rates clear +2 pp with positive lower bounds in both windows. Pooled rates improve. Lower targets cover 1,395 full fills in 47 months and 433 validation fills in 11 months.

Period|Side|Group|Versus|Any TP Δ|Cap Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|filtered|16.717 [13.708, 20.988]|29.019 [23.122, 36.587]|0.000 [0.000, 0.000]|-12.302 [-16.124, -9.118]|7.208 [4.473, 10.505]|-0.434 [-0.914, -0.030]|-0.311 [-0.637, -0.022]
Full|Both|all|carry|20.157 [16.769, 24.641]|29.019 [23.122, 36.587]|5.866 [5.039, 6.326]|-14.727 [-18.459, -11.097]|8.672 [4.253, 12.977]|-0.738 [-1.515, -0.077]|-0.724 [-1.551, -0.028]
Full|LONG|all|filtered|31.665 [29.283, 34.240]|54.968 [50.576, 59.322]|0.000 [0.000, 0.000]|-23.302 [-27.273, -19.268]|13.653 [9.579, 17.043]|-0.823 [-1.661, -0.059]|-0.469 [-0.944, -0.034]
Full|LONG|all|carry|32.753 [30.209, 35.304]|54.968 [50.576, 59.322]|0.000 [0.000, 0.000]|-22.215 [-26.047, -18.141]|15.293 [9.890, 19.077]|-0.905 [-1.946, -0.001]|-1.093 [-2.282, -0.046]
Validation|Both|all|filtered|14.788 [12.712, 16.667]|26.788 [24.492, 30.429]|0.000 [0.000, 0.000]|-12.000 [-14.612, -10.701]|7.636 [5.079, 9.518]|-0.142 [-0.566, 0.152]|-0.101 [-0.398, 0.109]
Validation|Both|all|carry|19.413 [16.462, 21.197]|26.788 [24.492, 30.429]|6.913 [6.255, 7.630]|-14.287 [-17.695, -13.023]|11.883 [8.001, 13.716]|-0.030 [-0.522, 0.269]|-0.019 [-0.566, 0.319]
Validation|LONG|all|filtered|27.982 [25.000, 29.696]|50.688 [48.947, 53.982]|0.000 [0.000, 0.000]|-22.706 [-27.294, -20.764]|14.450 [9.409, 18.353]|-0.269 [-1.050, 0.297]|-0.151 [-0.591, 0.167]
Validation|LONG|all|carry|29.296 [25.524, 30.929]|50.688 [48.947, 53.982]|0.000 [0.000, 0.000]|-21.392 [-26.609, -19.741]|17.903 [12.916, 20.907]|-0.050 [-0.765, 0.347]|-0.029 [-0.858, 0.488]

## Long outcomes versus R-085

L means stop, E expiry and S no fill including excluded keys. Saved and forgone are sums of positive and absolute negative net differences in trade percentage points before nominal weighting.

Period|Old|New|Keys|Lower|Wins gained|Lost|Saved|Forgone
---|---|---|---|---|---|---|---|---
Full|E|E|49|49|0|0|0.00|0.00
Full|E|P|279|279|27|0|408.46|625.51
Full|L|L|579|577|0|0|0.00|0.00
Full|L|P|164|164|164|0|1697.60|0.00
Full|S|S|1054|0|0|0|0.00|0.00
Full|W|P|326|326|0|0|0.00|2631.71
Full|W|W|2|0|0|0|0.00|0.00
Validation|E|E|9|9|0|0|0.00|0.00
Validation|E|P|65|65|6|0|108.92|100.97
Validation|L|L|205|203|0|0|0.00|0.00
Validation|L|P|57|57|57|0|580.06|0.00
Validation|S|S|341|0|0|0|0.00|0.00
Validation|W|P|99|99|0|0|0.00|705.26
Validation|W|W|1|0|0|0|0.00|0.00

The 99 displaced validation SMA20 exits alone cost 705.26 points, exceeding the 580.06 saved on stopped trades plus the net 7.95 saved on expiries. Monthly differences ranged from −903.05 in April 2025 to +440.00 in March 2025. April alone accounted for 137 capped exits. Validation ranged from −92.07 in July to +99.98 in October 2026.

Long favorable opens above executed targets received no improvement (138 full, 46 validation). Three full long bars touched both stop and target, all booked at stop, none in validation. Pooled adverse gaps fell from 205 to 169 full and 59 to 49 validation. Pooled dual touches went from five to eight full and stayed zero in validation. Both booked drawdowns improved for longs and pooled. The largest relative loss-tail increase across these comparisons was 9.06% (validation long p95), within 10%. Loss percentiles use the lower order statistic among absolute negative returns. Pooled peak slots fell from 115 to 68 full and 60 to 58 validation.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. The two controls retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Retained and excluded use the pre-open mask. Lower and same_target are descriptive filled-long subsets determined after entry. Sparse same_target draws can be undefined as recorded by field. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10089, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify transitions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-089 directory and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-075/audit.py research/R-013 research/R-071
(cd research/R-075 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-076/audit.py research/R-013 research/R-075
(cd research/R-076 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-085/audit.py research/R-013 research/R-076
(cd research/R-085 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-089/audit.py research/R-013 research/R-076 research/R-085
(cd research/R-089 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 36 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
3df319f92318ee36fb7ecef633fa1a9aed77c4eb70c8ad6b7319071ebb45d4e5  full-ledger.csv
7376e0f783f80700c383922bee5b8770e4908c365197aa008a4766d37d9597cf  reset-ledger.csv
77772a60b68750419c32d5b8961dffcb78a3452e4b247f23032b29d681a224db  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
c4368f42804c1af1ab11deadb626d5fb1be4d9b37b825ff058ae69133235c631  intervals.csv
19641dd766f3abf86803751a15e0ad97bca2c59fbf00e3d0cc8657d64d9d8a28  local.sha256
9191f203ee5e825186ad79a8c4e1f96b76f360cec3b908bd15a3882dec4212e2  metrics.csv
764578fa961da558338d22f21af8265bcdc5825b720a189504ae80b13f3e3fe2  changes.csv
71ccb2667a7de67d3bb03d179f9ce9d09e26ebf7503e37d59bf3a0f8994c7139  monthly.csv
50f54e8e045b1ea61b5c5434b8727d6d29e1cbe2fcf35080b2269a6d20ca59ee  tables.md
```
