# R-097 — Ranking shorts by ten-session upside semivariance

**The ranking fails the sample, rate, full-period net and risk requirements.** It replaced 48 validation shorts across nine months, below the 75-fill minimum. Compared with R-096, validation stops fell from 103 to 99, expiries rose from 12 to 16 and covers stayed at 124. Average net per short rose from +0.119% to +0.222%, with a paired difference interval spanning zero. Over the full period shorts still lost 0.499% per fill despite nine fewer stops. Exploratory evidence for independent review.

## Selection audit

Preserve R-085 longs, including all skips and exits. R-096 uses the cumulative ten-session return. R-097 uses the same 11 closes through completed signal day t. Convert stored closes to exact fractions, square each positive daily simple return and divide the sum by ten. Nonpositive returns contribute zero. Within each schedule and date rank shorts ascending with ASCII ticker ties. Keep ceil(n/2) including singletons before checking next-open eligibility. No substitution or extra filter.

All 1,251 full and 682 reset short windows contained 11 positive finite closes. No ties occurred. The R-085, R-094, R-095 and R-096 ledgers matched byte for byte. A separate check walked backward, summed squared positive price changes divided by squared previous closes and counted names ahead of each ticker. Every score, rank and [daily quota](quotas.csv) matched. A second OHLC loop verified every short exit and fee and both pooled drawdowns reconciled independently. No short skipped at the open.

## Short fills versus R-096

Neither means excluded by both rankings. Outcomes show the R-085 fills for each group. Days are summed calendar days. Borrow and net are summed trade percentage points before nominal weighting. Net includes borrow.

Period|Selection|Fills|Months|Profitable|Gaps|Days|Borrow|Net|Covers|Stops|Expiry
---|---|---|---|---|---|---|---|---|---|---|---
Full|common|679|47|320|42|5975|49.792|-353.977|300|324|55
Full|added|125|35|60|11|1166|9.717|-47.100|57|58|10
Full|displaced|125|35|56|5|859|7.158|-97.147|54|67|4
Full|neither|322|41|143|25|2437|20.308|-246.094|136|166|20
Validation|common|191|11|103|10|1520|12.667|21.894|98|81|12
Validation|added|48|9|28|1|369|3.075|31.059|26|18|4
Validation|displaced|48|9|26|2|268|2.233|6.550|26|22|0
Validation|neither|102|11|46|6|711|5.925|-69.466|45|53|4

Borrow rose from 6,834 to 7,141 days full (+2.558 pp) and 1,788 to 1,889 validation (+0.842 pp). Compared with R-085 this saved 3,296 and 979 days respectively. Round-trip charges were unchanged versus R-096 at 80.4 and 23.9 summed points. Of 804 full selections, 254 singletons averaged −0.361% and 550 on multi-signal dates averaged −0.563%. Validation had 51 singletons at −0.489% and 188 selections from 338 multi-signal keys at +0.414%. December 2023 contributed +30.85 of the full +50.05 trade points. In validation October 2026 contributed +23.06 on nine replacements and November −24.26 on eight, large swings around a +24.51 total.

## Date allocation versus selection

For attribution only, weight each R-085 short fill on a signal date by k/n, where k is retained fills and n is original fills that day. The weighted mean gives each date its realized retained count while averaging over all its names. Allocation is weighted minus original, selection is actual minus weighted. These retrospective weights never enter ranking or execution. Differences are percentage points. See [attribution](attribution.csv) for all periods and cohorts.

Period|Metric|Original fills|Retained|Original|Weighted|Actual|Allocation|Selection|Total change
---|---|---|---|---|---|---|---|---|---
Full|tp_pct|1251|804|43.725|43.882|44.403|0.157|0.521|0.678
Full|positive_pct|1251|804|46.283|46.203|47.264|-0.080|1.061|0.981
Full|mean_fill|1251|804|-0.595|-0.592|-0.499|0.003|0.093|0.096
Validation|tp_pct|389|239|50.129|49.351|51.883|-0.778|2.532|1.754
Validation|positive_pct|389|239|52.185|51.345|54.812|-0.840|3.467|2.627
Validation|mean_fill|389|239|-0.026|-0.102|0.222|-0.077|0.324|0.247

Versus R-085 the validation cover gain reflects date allocation (−0.778 pp) and selection (+2.532 pp). R-096 and R-097 have identical daily fill counts, so their rate differences come entirely from within-date selection.

## Outcomes

carry = unfiltered R-076, filtered = R-085 safeguard, return10 = primary R-096, upside = R-097. Rates use fills. TP combines W (fixed SMA20) and C (5% short cover). L is stop and E expiry. Retained and excluded use R-097 membership for all four arms. Monthly before and delta use R-096, while saved_days uses R-085.

Period|Side|Group|Arm|Keys|Fills|Short cover|SMA20|Stops|Expiry|TP %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|return10|3704|2203|354|328|1134|387|30.958|16.069|14.889|44.666|0.597|0.355|5.901|8.038
Full|Both|all|upside|3704|2203|357|328|1125|393|31.094|16.205|14.889|44.848|0.620|0.369|5.883|7.949
Full|SHORT|all|carry|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|filtered|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|return10|1251|804|354|0|391|59|44.030|44.030|0.000|46.766|-0.561|-0.361|5.549|5.527
Full|SHORT|all|upside|1251|804|357|0|382|65|44.403|44.403|0.000|47.264|-0.499|-0.321|5.275|5.307
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|return10|1166|675|124|100|365|86|33.185|18.370|14.815|43.704|0.185|0.107|2.227|2.191
Validation|Both|all|upside|1166|675|124|100|361|90|33.185|18.370|14.815|44.000|0.222|0.128|2.139|2.215
Validation|SHORT|all|carry|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|filtered|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|return10|389|239|124|0|103|12|51.883|51.883|0.000|53.975|0.119|0.073|0.707|0.685
Validation|SHORT|all|upside|389|239|124|0|99|16|51.883|51.883|0.000|54.812|0.222|0.136|0.761|0.790

## Paired differences

Upside minus indicated control in percentage points with 95% intervals. Against R-096 neither short rate gained two points in either period and all four intervals span zero. Both short rates exceeded R-085 in both periods. Pooled rates held or improved versus R-096 but pooled target rates fell versus R-085, as did validation pooled profitable share. Both pooled net denominators improved versus both controls. Versus R-076, pooled net/fill changed by −0.069 pp full and +0.228 pp validation. R-076 and R-085 have identical shorts.

Period|Side|Group|Versus|TP Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|return10|0.136 [-0.224, 0.702]|0.136 [-0.224, 0.702]|0.000 [0.000, 0.000]|0.182 [-0.211, 0.719]|0.023 [-0.018, 0.085]|0.014 [-0.010, 0.052]
Full|Both|all|filtered|-1.925 [-2.617, -1.010]|-4.436 [-4.936, -3.339]|2.511 [1.868, 2.938]|0.055 [-0.830, 1.157]|0.234 [0.094, 0.382]|0.093 [0.034, 0.156]
Full|Both|all|carry|1.515 [0.510, 2.469]|1.429 [0.693, 2.246]|0.086 [-0.576, 0.646]|1.520 [-0.244, 2.722]|-0.069 [-0.300, 0.135]|-0.320 [-0.832, 0.096]
Full|SHORT|all|return10|0.373 [-0.659, 1.836]|0.373 [-0.659, 1.836]|0.000 [0.000, 0.000]|0.498 [-0.628, 1.865]|0.062 [-0.052, 0.215]|0.040 [-0.034, 0.141]
Full|SHORT|all|filtered|0.678 [-0.562, 2.273]|0.678 [-0.562, 2.273]|0.000 [0.000, 0.000]|0.981 [-0.594, 2.644]|0.096 [-0.050, 0.268]|0.274 [0.113, 0.430]
Full|SHORT|all|carry|0.678 [-0.562, 2.273]|0.678 [-0.562, 2.273]|0.000 [0.000, 0.000]|0.981 [-0.594, 2.644]|0.096 [-0.050, 0.268]|0.274 [0.113, 0.430]
Validation|Both|all|return10|0.000 [-0.571, 0.779]|0.000 [-0.571, 0.779]|0.000 [0.000, 0.000]|0.296 [-0.414, 1.111]|0.036 [-0.020, 0.107]|0.021 [-0.011, 0.064]
Validation|Both|all|filtered|-2.572 [-3.213, -1.196]|-5.266 [-5.916, -3.971]|2.694 [2.280, 3.176]|-0.727 [-1.573, 0.995]|0.117 [0.027, 0.283]|0.054 [-0.031, 0.138]
Validation|Both|all|carry|2.053 [1.118, 2.805]|1.647 [1.091, 2.754]|0.407 [-0.942, 0.846]|3.520 [2.191, 4.759]|0.228 [0.037, 0.390]|0.135 [-0.188, 0.299]
Validation|SHORT|all|return10|0.000 [-1.810, 2.033]|0.000 [-1.810, 2.033]|0.000 [0.000, 0.000]|0.837 [-1.327, 3.017]|0.103 [-0.063, 0.281]|0.063 [-0.040, 0.179]
Validation|SHORT|all|filtered|1.754 [-0.388, 4.027]|1.754 [-0.388, 4.027]|0.000 [0.000, 0.000]|2.627 [0.418, 4.727]|0.247 [-0.011, 0.465]|0.162 [-0.104, 0.378]
Validation|SHORT|all|carry|1.754 [-0.388, 4.027]|1.754 [-0.388, 4.027]|0.000 [0.000, 0.000]|2.627 [0.418, 4.727]|0.247 [-0.011, 0.465]|0.162 [-0.104, 0.378]

Validation short exit-booked drawdown rose from 0.685% to 0.790%, a 15.25% relative deterioration versus R-096 exceeding 10%. Other tested short and pooled drawdown and tail comparisons passed. Loss percentiles use the lower order statistic among absolute negative returns. Pooled adverse gaps versus R-096 rose from 169 to 175 full and fell from 52 to 51 validation. Dual touches stayed at three full and zero validation. Pooled peak slots stayed at 115 full and rose from 49 to 50 validation. Same-name overlaps changed from 103 to 108 and 31 to 29 respectively.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10097, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no upside fills, so all 12,000 fill-based differences are undefined. All net/key differences were defined. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify selection changes and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-097 directory and [R-096 PR #97](https://github.com/meskalinas23/stock-screener/tree/0e3004d6d85e9793f494c2b1d80a82fa58ebb1ef/research/R-096) at research/R-096 from immutable head `0e3004d6d85e9793f494c2b1d80a82fa58ebb1ef` and [R-095 PR #96](https://github.com/meskalinas23/stock-screener/tree/41c4f83b5c491e3f88cfe4453b2752239c1d0aac/research/R-095) at research/R-095 from immutable head `41c4f83b5c491e3f88cfe4453b2752239c1d0aac` and [R-094 PR #95](https://github.com/meskalinas23/stock-screener/tree/2ee709f9ea89c5a37b3fe3bd522402f3d0c02d6d/research/R-094) at research/R-094 from immutable head `2ee709f9ea89c5a37b3fe3bd522402f3d0c02d6d` and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
python3 research/R-094/audit.py research/R-013 research/R-076 research/R-085
(cd research/R-094 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-095/audit.py research/R-013 research/R-076 research/R-085 research/R-094
(cd research/R-095 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-096/audit.py research/R-013 research/R-076 research/R-085 research/R-094 research/R-095
(cd research/R-096 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-097/audit.py research/R-013 research/R-076 research/R-085 research/R-094 research/R-095 research/R-096
(cd research/R-097 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 54 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
63e43525c32b932c647b9ee4504a59f00ee2698c2547ec19b1b9983d870660a9  full-ledger.csv
de2507e24159c3700e0a1fa644e3fa08009a40e8a2045a75df521073fb6942ec  reset-ledger.csv
1252fbd799c0a804c75030ff5c270f9a0305b332b92aaa9ef44102393b6a184e  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
4e0b399a91bd2e13e1d1ed16eac4d49660719ad9a1ef9b93f1869410ef5b85fe  intervals.csv
be486d8a4a824ffc83edea191320982f52fad4581ba352f2a09b6f1eac0b6578  local.sha256
42538bc2158c603313113242dcf594f9ffad182eff7bf070b3eee4d589ac76fc  metrics.csv
61470d59ef70d4b26b7652f9bb6c29ae760514ee98010130e0ce064db937d251  changes.csv
51d826ef4d1d15b501fe1d675f3ef30a84e436d437f34304963d6aaafec75110  monthly.csv
92c446115bcab4882c1fd250989b2cbaf6331dd9ccae39812032ae20e509f8e4  attribution.csv
3c1853d7d83faf852e4145ad132d74dfc85af7d1d1abd8650d20c808abfc7e94  quotas.csv
c1eafa3a81b9e49e6d78d3c150b445e4c12f3c1beb96c84bbcb75089a464c3ae  tables.md
```
