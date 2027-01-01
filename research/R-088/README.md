# R-088 • Give long signals at or above support priority

**The ranking failed the assigned tests.** Against R-087, long SMA20 hit rates fell 0.396 percentage points full and rose 0.459 in reused validation. Profitable share fell 0.799 and 0.688 points. All four paired intervals include zero. Neither measure achieved the required 2-point increase. Only 58 new validation fills across eight months entered the ranking, below the minimum of 100.

Long and pooled profitable and target rates were lower than R-085 in both periods. Pooled net per fill and per key improved slightly versus R-087 but remained below R-085 and R-076. Validation pooled net stayed negative. The evidence does not support adoption.

## Outcomes

Carry denotes unfiltered R-076, raw denotes R-085, near denotes primary control R-087 and filtered denotes R-088. Either counts full 5% covers plus fixed SMA20 hits before stops. Rates use fills. Positive means strictly positive after costs.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2649|547|314|1398|390|32.503|20.649|11.854|43.488|0.305|0.218|6.210|8.651
Full|Both|all|raw|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|near|3704|2651|547|320|1384|400|32.705|20.634|12.071|43.908|0.304|0.218|6.234|8.297
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1398|0|314|783|301|22.461|0.000|22.461|40.987|1.111|0.633|6.678|8.939
Full|LONG|all|raw|2453|1399|0|328|743|328|23.445|0.000|23.445|43.460|1.263|0.720|6.334|8.205
Full|LONG|all|near|2453|1400|0|320|769|311|22.857|0.000|22.857|41.786|1.108|0.632|6.702|8.657
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|94|450|86|35.030|23.636|11.394|42.909|-0.050|-0.035|2.940|2.968
Validation|Both|all|raw|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|near|1166|825|195|92|445|93|34.788|23.636|11.152|43.273|-0.058|-0.041|2.655|3.018
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|94|276|66|21.560|0.000|21.560|34.633|-0.071|-0.040|2.624|3.058
Validation|LONG|all|raw|777|436|0|100|262|74|22.936|0.000|22.936|38.073|0.222|0.124|2.194|2.699
Validation|LONG|all|near|777|436|0|92|271|73|21.101|0.000|21.101|35.321|-0.087|-0.049|2.489|3.052

## Priority minus near in pp with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|near|-0.202 [-0.613, 0.346]|0.016 [0.000, 0.046]|-0.217 [-0.626, 0.326]|-0.420 [-0.894, 0.097]|0.001 [-0.093, 0.101]|0.001 [-0.070, 0.071]
Full|LONG|all|near|-0.396 [-1.238, 0.629]|0.000 [0.000, 0.000]|-0.396 [-1.238, 0.629]|-0.799 [-1.737, 0.178]|0.003 [-0.188, 0.187]|0.001 [-0.110, 0.105]
Validation|Both|all|near|0.242 [-0.724, 0.991]|0.000 [0.000, 0.000]|0.242 [-0.724, 0.991]|-0.364 [-1.483, 0.861]|0.008 [-0.153, 0.182]|0.006 [-0.111, 0.125]
Validation|LONG|all|near|0.459 [-1.422, 1.705]|0.000 [0.000, 0.000]|0.459 [-1.422, 1.705]|-0.688 [-2.871, 1.493]|0.016 [-0.308, 0.314]|0.009 [-0.175, 0.175]

## Long allocation and selection

Period|Metric|R-076|Expected|Near|Priority|Allocation vs R-076|Selection vs expected|Allocation vs near|Selection vs near|Change vs near
---|---|---|---|---|---|---|---|---|---|---
Full|target_fill|22.35822|21.45772|22.85714|22.46066|-0.90050|1.00294|-0.01697|-0.37952|-0.39648
Full|positive_pct|41.81967|41.69607|41.78571|40.98712|-0.12359|-0.70895|-0.01186|-0.78673|-0.79859
Full|mean_fill|1.34526|1.23448|1.10804|1.11114|-0.11077|-0.12334|-0.00201|0.00512|0.00311
Full|mean_eligible|1.34416|0.70355|0.63239|0.63326|-0.64061|-0.07029|-0.00215|0.00302|0.00087
Validation|target_fill|21.62162|21.49380|21.10092|21.55963|-0.12782|0.06583|0.00000|0.45872|0.45872
Validation|positive_pct|34.62033|35.17996|35.32110|34.63303|0.55963|-0.54693|0.00000|-0.68807|-0.68807
Validation|mean_fill|0.00271|0.02901|-0.08679|-0.07091|0.02630|-0.09992|-0.00000|0.01587|0.01587
Validation|mean_eligible|0.00271|0.01628|-0.04870|-0.03979|0.01357|-0.05607|-0.00000|0.00891|0.00891

[Daily counts](daily.csv) distinguish signal counts from fills. Following [R-084](https://github.com/meskalinas23/stock-screener/tree/dfec90b05e338d4c983a1174f77720cd5bf88904/research/R-084), weight each date’s unfiltered target count, profitable count and net sum by retained fills divided by control fills separately for each ranking. Zero-fill dates contribute zero. Allocation equals expected minus unfiltered, selection equals actual minus expected. Subtract near components to compare rankings. Daily fills matched R-087 except on 2024-08-07 and 2024-10-24, so validation changes came entirely from within-date selection. These weights never affect eligibility. [Attribution](attribution.csv) covers all periods, singletons and multi-signal dates.

## Long swaps versus R-087

Period|Group|Fills|SMA20|Stops|Expiry|Profitable %|Net/fill %
---|---|---|---|---|---|---
Full|Common|1206|272|662|272|41.874|1.134
Full|Added|192|42|121|29|35.417|0.968
Full|Displaced|194|48|107|39|41.237|0.947
Validation|Common|378|79|237|62|34.921|−0.187
Validation|Added|58|15|39|4|32.759|0.688
Validation|Displaced|58|13|34|11|37.931|0.568

The full additions span 26 months. March 2023 contributed −54.601 summed trade points versus near. Validation ranged from −24.132 in July to +69.561 in February 2026. All shorts were unchanged, including 10,437 full and 2,868 validation borrow days costing 86.975 and 23.900 summed trade points. In [monthly totals](monthly.csv), after minus near_net gives the primary difference. The delta column and [exclusions](changes.csv) reference unfiltered R-076.

Validation signal drawdown worsened 10.74% versus near and 13.91% versus raw, exceeding the 10% limit. Exit drawdown improved 1.66% versus near but worsened 21.48% versus raw. Full pooled drawdowns and both periods’ loss tails passed against both ranked controls. Lower order p95/p99 losses versus near moved from 6.865/11.607 to 6.878/12.513% full and 6.796/12.710 to 6.865/12.710% validation. Peak slots moved from 110 to 102 and 61 to 58. Same-name overlaps moved from 103 to 119 and 24 to 27. Adverse stop gaps rose from 204 to 209 and 58 to 61. Dual hits stayed at five and zero.

## Selection and exclusion audit

Every long key had all ten preceding regular-session lows and a positive minimum S. Exclude the signal session from S. Within each schedule and date, sort by (close below S, |close − S| / S, ASCII ticker), false first, using exact fractions. Keep ceil(n/2), including singletons. Of 2,453 full and 1,765 reset long keys, 1,584 and 1,096 closed below support. None closed exactly on it. The ranking filled 703 full and 444 reset places from below support. No score ties. Both future skips participated and took places before opening outcomes were checked. Thus 194 added full keys gave 192 fills. No replacements. Skips and rejected keys earn zero. Independent pairwise checks using the sign and magnitude of close / S − 1 verified every rank. Both runs matched. Common, in, out and neither describe membership in both, priority only, near only and neither ranking. Fill-based differences are undefined when either arm has no fills.

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10088, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify exclusions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-088 directory and [R-087 PR #88](https://github.com/meskalinas23/stock-screener/tree/ddc12e6a9dc71a26fcff9fcd6b0d6a6182309b1b/research/R-087) at research/R-087 from immutable head `ddc12e6a9dc71a26fcff9fcd6b0d6a6182309b1b` and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
python3 research/R-088/audit.py research/R-013 research/R-076 research/R-085 research/R-087
(cd research/R-088 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 54 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.
