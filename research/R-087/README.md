# R-087 • Rank long signals by distance from ten-session support

**The ranking failed the assigned tests.** Versus R-085 the long SMA20 hit rate fell 0.588 percentage points full and 1.835 in reused validation. Profitable share fell 1.674 and 2.752 points. Neither rate achieved a 2-point gain with positive lower bounds. The 102 new validation fills across 11 months cleared the sample requirement.

Pooled profitable and target rates fell in both periods. Pooled net per fill and per key were lower than both controls in both periods and turned negative in validation. Validation drawdown booked at exit rose from 2.443% to 3.018%, about 23.5% worse against a 10% limit. Validation pooled return differences versus R-085 have intervals spanning zero. The evidence does not support adoption.

## Outcomes

Carry is unfiltered R-076, raw is primary control R-085 and filtered is support ranking R-087. Either counts full 5% covers plus fixed SMA20 hits before stops. Rates use fills. Positive means strictly positive after costs.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2651|547|320|1384|400|32.705|20.634|12.071|43.908|0.304|0.218|6.234|8.297
Full|Both|all|raw|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1400|0|320|769|311|22.857|0.000|22.857|41.786|1.108|0.632|6.702|8.657
Full|LONG|all|raw|2453|1399|0|328|743|328|23.445|0.000|23.445|43.460|1.263|0.720|6.334|8.205
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|92|445|93|34.788|23.636|11.152|43.273|-0.058|-0.041|2.655|3.018
Validation|Both|all|raw|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|92|271|73|21.101|0.000|21.101|35.321|-0.087|-0.049|2.489|3.052
Validation|LONG|all|raw|777|436|0|100|262|74|22.936|0.000|22.936|38.073|0.222|0.124|2.194|2.699

## Support ranking minus raw in pp with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|raw|-0.314 [-1.394, 0.759]|-0.008 [-0.028, 0.000]|-0.306 [-1.388, 0.771]|-0.884 [-1.833, 0.071]|-0.082 [-0.248, 0.089]|-0.058 [-0.169, 0.067]
Full|LONG|all|raw|-0.588 [-2.392, 1.547]|0.000 [0.000, 0.000]|-0.588 [-2.392, 1.547]|-1.674 [-3.167, 0.145]|-0.155 [-0.432, 0.178]|-0.088 [-0.242, 0.106]
Validation|Both|all|raw|-0.970 [-2.048, 0.359]|0.000 [0.000, 0.000]|-0.970 [-2.048, 0.359]|-1.455 [-3.072, -0.132]|-0.163 [-0.381, 0.083]|-0.115 [-0.258, 0.061]
Validation|LONG|all|raw|-1.835 [-3.482, 0.728]|0.000 [0.000, 0.000]|-1.835 [-3.482, 0.728]|-2.752 [-5.233, -0.278]|-0.309 [-0.641, 0.169]|-0.173 [-0.355, 0.097]

## Long allocation and selection

Period|Metric|R-076|Expected|Raw|Support|Allocation vs R-076|Selection vs expected|Allocation vs raw|Selection vs raw|Change vs raw
---|---|---|---|---|---|---|---|---|---|---
Full|target_fill|22.3582|21.4747|23.4453|22.8571|-0.8835|1.3825|0.0085|-0.5967|-0.5882
Full|positive_pct|41.8197|41.7079|43.4596|41.7857|-0.1117|0.0778|-0.0060|-1.6679|-1.6739
Full|mean_fill|1.3453|1.2365|1.2632|1.1080|-0.1088|-0.1285|0.0006|-0.1557|-0.1551
Full|mean_eligible|1.3442|0.7057|0.7204|0.6324|-0.6385|-0.0733|0.0008|-0.0889|-0.0880
Validation|target_fill|21.6216|21.4938|22.9358|21.1009|-0.1278|-0.3929|0.0000|-1.8349|-1.8349
Validation|positive_pct|34.6203|35.1800|38.0734|35.3211|0.5596|0.1411|0.0000|-2.7523|-2.7523
Validation|mean_fill|0.0027|0.0290|0.2218|-0.0868|0.0263|-0.1158|-0.0000|-0.3086|-0.3086
Validation|mean_eligible|0.0027|0.0163|0.1244|-0.0487|0.0136|-0.0650|-0.0000|-0.1731|-0.1731

[Daily counts](daily.csv) distinguish signal counts from fills. Following [R-084](https://github.com/meskalinas23/stock-screener/tree/dfec90b05e338d4c983a1174f77720cd5bf88904/research/R-084), weight each date’s unfiltered target count, profitable count and net sum by retained fills divided by control fills separately for each ranking. Zero-fill dates contribute zero. Allocation equals expected minus unfiltered, selection equals actual minus expected. Subtract raw components to compare rankings. Daily fills matched except on 2024-08-07, so validation changes came entirely from within-date selection. These weights are retrospective and never affect eligibility. [Attribution](attribution.csv) covers all periods, singletons and multi-signal dates.

## Long swaps

Period|Group|Fills|SMA20|Stops|Expiry|Profitable %|Net/fill %
---|---|---|---|---|---|---|---
Full|Common|1063|246|565|252|43.274|1.179
Full|Added|337|74|204|59|37.092|0.883
Full|Displaced|336|82|178|76|44.048|1.529
Validation|Common|334|74|198|62|38.623|0.251
Validation|Added|102|18|73|11|24.510|−1.194
Validation|Displaced|102|26|64|12|36.275|0.125

The full additions span 36 months. April 2025 contributed −194.140 summed trade points versus raw. Validation ranged from −101.668 in February to +34.531 in May 2026. All shorts were unchanged, including 10,437 full and 2,868 validation borrow days costing 86.975 and 23.900 summed trade points. In [monthly totals](monthly.csv), after minus raw_net gives the primary difference. The delta column and [exclusions](changes.csv) reference unfiltered R-076.

Other pooled drawdowns and both conditional loss tails passed the 10% limit. Lower order p95/p99 losses moved from 6.749/12.513 to 6.865/11.607% full and 6.683/12.710 to 6.796/12.710% validation. Peak slots moved from 115 to 110 and 60 to 61. Same-name overlaps moved from 129 to 103 and 36 to 24. Adverse stop gaps fell from 205 to 204 and 59 to 58. Dual hits stayed at five and zero.

## Selection and exclusion audit

Every long key had all ten preceding regular-session lows and a positive minimum. Support is that minimum, excluding the signal session. Rank the absolute difference between completed signal close and support divided by support using exact fractions. Of 2,453 full and 1,765 reset long keys, 1,584 and 1,096 respectively closed below support. None closed exactly on it. Both sides qualified for ranking. Sort ascending within schedule and signal date, then by ASCII ticker. Keep ceil(n/2), including singletons. No score ties. Ranks were fixed before inspecting entry outcomes. Both future skips participated. Raw selected one and support selected neither, so 337 displaced keys represent 336 fills. No replacements. Skips and rejected keys earn zero. Independent pairwise rank checks using |close / support − 1| verified every decision. Both runs matched. The common, in, out and neither subsets describe membership in both, support only, raw only and neither ranking. Fill-based differences are undefined when either arm has no fills.

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10087, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify exclusions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-087 directory and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
python3 research/R-087/audit.py research/R-013 research/R-076 research/R-085
(cd research/R-087 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 36 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.
