# R-102 long ranking by ten-session intraday downside semivariance

**The hypothesis failed.** Against R-085, long target rates fell 0.555 percentage points full and rose 0.688 points in reused validation. Profitable rates moved +0.389 and −0.459 points respectively. All four paired intervals include zero. Neither rate reached the required two-point gain. Pooled target share fell full and pooled profitable share fell in validation.

The sample and net criteria passed. Validation long net per fill rose from +0.222% to +0.236%, but the paired change spans −0.236 to +0.573 points. Validation exit-booked drawdowns increased 12.92% for longs and 13.43% pooled, both above the 10% relative limit. Other full and validation drawdowns and p95/p99 loss changes stayed within tolerance against R-085. Exploratory only. No evidence for promotion.

## Outcomes

Carry is unfiltered R-076, filtered is R-085, overnight is R-101 and intraday is R-102. Either counts fixed SMA20 and capped short covers. Rates use fills.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|overnight|3704|2651|547|316|1366|422|32.554|20.634|11.920|44.549|0.302|0.216|6.139|8.490
Full|Both|all|intraday|3704|2649|547|320|1339|443|32.729|20.649|12.080|44.998|0.423|0.302|6.186|8.292
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|328|743|328|23.445|0.000|23.445|43.460|1.263|0.720|6.334|8.205
Full|LONG|all|overnight|2453|1400|0|316|751|333|22.571|0.000|22.571|43.000|1.103|0.629|6.607|8.850
Full|LONG|all|intraday|2453|1398|0|320|724|354|22.890|0.000|22.890|43.848|1.333|0.760|6.654|8.613
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|overnight|1166|825|195|100|439|91|35.758|23.636|12.121|44.000|-0.005|-0.004|1.906|2.271
Validation|Both|all|intraday|1166|825|195|103|433|94|36.121|23.636|12.485|44.485|0.112|0.080|2.601|2.771
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|100|262|74|22.936|0.000|22.936|38.073|0.222|0.124|2.194|2.699
Validation|LONG|all|overnight|777|436|0|100|265|71|22.936|0.000|22.936|36.697|0.013|0.007|1.477|1.975
Validation|LONG|all|intraday|777|436|0|103|259|74|23.624|0.000|23.624|37.615|0.236|0.132|2.282|3.048

## Intraday minus each comparator in percentage points with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|filtered|-0.290 [-0.986, 0.367]|0.008 [0.000, 0.029]|-0.297 [-0.993, 0.355]|0.206 [-0.745, 1.409]|0.037 [-0.073, 0.187]|0.026 [-0.049, 0.139]
Full|Both|all|overnight|0.176 [-1.601, 1.874]|0.016 [0.000, 0.047]|0.160 [-1.634, 1.868]|0.449 [-0.625, 1.753]|0.121 [-0.097, 0.342]|0.086 [-0.070, 0.240]
Full|Both|all|carry|3.151 [1.909, 4.206]|5.874 [5.057, 6.328]|-2.723 [-3.571, -1.728]|1.670 [-0.005, 3.163]|-0.267 [-0.601, 0.058]|-0.387 [-0.911, 0.052]
Full|LONG|all|filtered|-0.555 [-1.891, 0.712]|0.000 [0.000, 0.000]|-0.555 [-1.891, 0.712]|0.389 [-1.248, 2.888]|0.070 [-0.121, 0.394]|0.039 [-0.068, 0.233]
Full|LONG|all|overnight|0.318 [-3.158, 3.333]|0.000 [0.000, 0.000]|0.318 [-3.158, 3.333]|0.848 [-1.158, 3.514]|0.231 [-0.184, 0.634]|0.131 [-0.108, 0.363]
Full|LONG|all|carry|0.532 [-1.180, 1.965]|0.000 [0.000, 0.000]|0.532 [-1.180, 1.965]|2.029 [0.612, 3.747]|-0.012 [-0.310, 0.385]|-0.584 [-1.317, 0.080]
Validation|Both|all|filtered|0.364 [-0.908, 2.041]|0.000 [0.000, 0.000]|0.364 [-0.908, 2.041]|-0.242 [-1.659, 1.766]|0.007 [-0.135, 0.283]|0.005 [-0.093, 0.206]
Validation|Both|all|overnight|0.364 [-2.190, 2.260]|0.000 [0.000, 0.000]|0.364 [-2.190, 2.260]|0.485 [-2.426, 3.890]|0.118 [-0.260, 0.575]|0.083 [-0.184, 0.414]
Validation|Both|all|carry|4.989 [3.228, 6.160]|6.913 [6.252, 7.640]|-1.923 [-3.722, -0.722]|4.005 [2.109, 6.289]|0.119 [-0.088, 0.389]|0.086 [-0.176, 0.243]
Validation|LONG|all|filtered|0.688 [-1.695, 3.970]|0.000 [0.000, 0.000]|0.688 [-1.695, 3.970]|-0.459 [-2.840, 3.606]|0.014 [-0.236, 0.573]|0.008 [-0.132, 0.326]
Validation|LONG|all|overnight|0.688 [-4.146, 4.054]|0.000 [0.000, 0.000]|0.688 [-4.146, 4.054]|0.917 [-4.569, 7.745]|0.223 [-0.486, 1.127]|0.125 [-0.276, 0.640]
Validation|LONG|all|carry|2.002 [-1.143, 4.650]|0.000 [0.000, 0.000]|2.002 [-1.143, 4.650]|2.994 [0.325, 7.450]|0.233 [-0.153, 0.883]|0.130 [-0.255, 0.382]

## Long selection

On each completed signal date t use ten consecutive adjusted sessions t−9 through t. Average the squared negative parts of close / open − 1 over all ten sessions, with gains contributing zero. R-101 uses open / previous close − 1 on those dates. R-085 uses signal range divided by close. Every required price was positive and present. A separate check decoded the archive and recomputed each intraday score from squared fractional shortfalls below the opening price.

Within each schedule and day rank exact fractions ascending then ASCII ticker, keeping ceil(n/2) including singletons before checking next-open eligibility. Independent counts of smaller score and ticker pairs confirmed every rank. [Daily quotas](daily.csv) show no ties. All three rankings selected 1,400 of 2,453 full longs. Of two ineligible opens, R-102 selected both, R-085 one and R-101 neither. No replacements. Reset selected 977 of 1,765 with no skips. Short outcomes and fees matched exactly.

Period|Versus|Group|Months|Fills|Hits|Profitable|Gap stops|Other stops|Excess loss pp|Avg win %|Avg loss %|Sum net pp
---|---|---|---|---|---|---|---|---|---|---|---|---
Full|filtered|common|47|1057|249|477|88|448|206.817|9.427|-5.182|1491.357
Full|filtered|added|37|341|71|136|24|164|48.411|10.325|-5.033|372.490
Full|filtered|displaced|37|342|79|131|34|173|70.990|10.753|-5.369|275.819
Full|overnight|common|47|887|211|400|73|375|171.158|9.232|-5.167|1176.582
Full|overnight|added|44|511|109|213|39|237|84.069|10.367|-5.104|687.265
Full|overnight|displaced|44|513|105|202|45|258|102.774|10.035|-5.337|367.112
Validation|filtered|common|11|324|78|128|33|155|64.858|8.940|-5.270|111.383
Validation|filtered|added|11|112|25|36|10|61|20.918|10.616|-5.142|-8.634
Validation|filtered|displaced|11|112|22|38|7|67|21.036|10.099|-5.384|-14.692
Validation|overnight|common|11|269|74|112|23|126|57.549|9.089|-5.276|189.553
Validation|overnight|added|11|167|29|52|20|90|28.227|9.779|-5.177|-86.804
Validation|overnight|displaced|11|167|26|48|13|103|33.397|9.275|-5.286|-183.870

Against R-085, validation added 112 fills over 11 months. Three extra hits accompanied two fewer positive trades. Gap stops increased from 40 to 43 while other stops fell from 222 to 216. Summed losses beyond the stop before costs eased from 85.89 to 85.78 trade pp. The largest validation excess was 14.38 pp. Full lost eight hits but gained five positive trades. Against R-101, validation gained three hits and four positive trades, with net per fill up 0.223 points. Full gained four hits and eleven positive trades. The paired rate and net intervals against R-101 include zero.

[Changes](changes.csv) uses R-076 outcomes for each group including keys neither rule selected. Retained and excluded use the intraday mask across arms. In [monthly results](monthly.csv), the validation net advantage of 6.06 summed trade pp versus R-085 depended heavily on May 2026 (+54.80). February contributed −30.00 on 21 additions. Full ranged from −93.94 in April 2025 to +61.75 in July 2024. Pooled R-102 had 195 gaps, five dual touches, 140 overlaps and 107 peak slots full. Validation had 62 gaps, no dual touches, 36 overlaps and 60 peak slots. Separate date aggregation verified both drawdowns by side and arm for full, reset and validation.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10102, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no intraday fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify selection changes and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-102 directory and [R-101 PR #102](https://github.com/meskalinas23/stock-screener/tree/d526ff7090f67be5e5ae2e58b677089bfd023227/research/R-101) at research/R-101 from immutable head `d526ff7090f67be5e5ae2e58b677089bfd023227` and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
python3 research/R-101/audit.py research/R-013 research/R-076 research/R-085
(cd research/R-101 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-102/audit.py research/R-013 research/R-076 research/R-085 research/R-101
(cd research/R-102 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 54 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
a283869835c524583fadb4dbf4567bfca3c348fec15e19d2867d0b33a1db1fde  full-ledger.csv
01a019223ac78a3a6717b483e3b9e185d7379dfabce0dcaf737a37800a5255db  reset-ledger.csv
00281a5bb75c5b84f88fbbe2a7fe4a0a98da5cc0c896c40bbf8201af1de1aabd  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
673e43580e1668286459cd985381ea029db34ad879f0fdcc18c3697028631e98  intervals.csv
08c0343d3d6f90dbd8ede918aacf95164ca3f87fca11b85e2d5193051ac899c1  local.sha256
6bbdb162b1308f6d844c28d2ca026372b07e61c85cf4d66cf3c4559294c5760c  metrics.csv
e0159f835741c9ffc8928b56080c21f0c33f294ff6c7905633b52de3d5cdf042  changes.csv
7c8606c3c293cb402e66e66844d03be48b7b8d65db99cf535fe2a3403b6dc92c  monthly.csv
4d4ddd0f8e737a07335dff122d043ca61ed68debae85b07d573ce7decd77f373  daily.csv
d45ab3b7059a3adcbac9a0bc467515a537be7a8a0cdafa3fc1bfec3a9583f287  tables.md
```
