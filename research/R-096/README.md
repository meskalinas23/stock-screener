# R-096 — Prioritizing shorts with weaker ten-session returns

**The ranking fails the sample, rate, full-period net and risk requirements.** It replaced 69 validation shorts across nine months, below the 75-fill minimum. Compared with R-095, validation stops fell from 105 to 103 and average net per short rose from −0.098% to +0.119%. November contributed 50.56 of the 51.83 trade percentage points gained. Over the full period stops stayed at 391 and shorts still lost 0.561% per fill. Exploratory evidence for independent review.

## Selection audit

Preserve R-085 longs, including all skips and exits. R-095 ranks shorts by (high − low) / close. R-096 changes only the short score to close[t] / close[t−10] − 1, ending on completed signal date t. Within schedule and date convert stored closes to exact fractions before arithmetic. Sort ascending with ASCII ticker ties. Keep ceil(n/2) including singletons before checking next-open eligibility. No replacements or extra filters.

All 1,251 full and 682 reset short windows contained 11 positive finite closes. No ties occurred. R-085, R-094 and R-095 ledgers matched byte for byte. A separate check compounded the ten daily gross returns and counted names ahead of each ticker. Every score, rank and [daily quota](quotas.csv) matched. A second OHLC loop verified every short exit and fee and both pooled drawdowns reconciled independently. No short skipped at the open.

## Short fills versus R-095

Neither means excluded by both rankings. Outcomes show the R-085 fills for each group. Days are summed calendar days. Borrow and net are summed trade percentage points before nominal weighting. Net includes borrow.

Period|Selection|Fills|Months|Profitable|Gaps|Days|Borrow|Net|Covers|Stops|Expiry
---|---|---|---|---|---|---|---|---|---|---|---
Full|common|607|47|284|36|5420|45.167|-343.879|265|292|50
Full|added|197|38|92|11|1414|11.783|-107.245|89|99|9
Full|displaced|197|38|84|19|2014|16.783|-186.422|78|99|20
Full|neither|250|40|119|17|1589|13.242|-106.773|115|125|10
Validation|common|170|11|89|11|1398|11.650|-17.330|84|76|10
Validation|added|69|9|40|1|390|3.250|45.774|40|27|2
Validation|displaced|69|9|36|5|693|5.775|-6.054|33|29|7
Validation|neither|81|11|38|2|387|3.225|-32.353|38|42|1

Borrow fell from 7,434 to 6,834 days full (5.000 pp saved) and 2,091 to 1,788 validation (2.525 pp saved). Compared with R-085 this saved 3,603 and 1,080 days respectively. Round-trip charges were unchanged versus R-095 at 80.4 and 23.9 summed points. Of 804 full selections, 254 singletons averaged −0.361% and 550 on multi-signal dates averaged −0.654%. Validation had 51 singletons at −0.489% and 188 selections from 338 multi-signal keys at +0.284%. May 2025 had the most full replacements (19). November 2026 had 13 replacements and February had ten (−10.55 points).

## Date allocation versus selection

For attribution only, weight each R-085 short fill on a signal date by k/n, where k is retained fills and n is original fills that day. The weighted mean gives each date its realized retained count while averaging over all its names. Allocation is weighted minus original, selection is actual minus weighted. These retrospective weights never enter ranking or execution. Differences are percentage points. See [attribution](attribution.csv) for all periods and cohorts.

Period|Metric|Original fills|Retained|Original|Weighted|Actual|Allocation|Selection|Total change
---|---|---|---|---|---|---|---|---|---
Full|tp_pct|1251|804|43.725|43.882|44.030|0.157|0.148|0.305
Full|positive_pct|1251|804|46.283|46.203|46.766|-0.080|0.563|0.483
Full|mean_fill|1251|804|-0.595|-0.592|-0.561|0.003|0.031|0.034
Validation|tp_pct|389|239|50.129|49.351|51.883|-0.778|2.532|1.754
Validation|positive_pct|389|239|52.185|51.345|53.975|-0.840|2.630|1.790
Validation|mean_fill|389|239|-0.026|-0.102|0.119|-0.077|0.221|0.145

Versus R-085 the validation cover gain reflects date allocation (−0.778 pp) and selection (+2.532 pp). R-095 and R-096 have identical daily fill counts, so their rate differences come entirely from within-date selection.

## Outcomes

carry = unfiltered R-076, filtered = R-085 safeguard, narrow = primary R-095, return10 = R-096. Rates use fills. TP combines W (fixed SMA20) and C (5% short cover). L is stop and E expiry. Retained and excluded use R-096 membership for all four arms. Monthly before and delta use R-095, while saved_days uses R-085.

Period|Side|Group|Arm|Keys|Fills|Short cover|SMA20|Stops|Expiry|TP %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|narrow|3704|2203|343|328|1134|398|30.458|15.570|14.889|44.303|0.561|0.334|5.988|7.996
Full|Both|all|return10|3704|2203|354|328|1134|387|30.958|16.069|14.889|44.666|0.597|0.355|5.901|8.038
Full|SHORT|all|carry|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|filtered|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|narrow|1251|804|343|0|391|70|42.662|42.662|0.000|45.771|-0.660|-0.424|5.668|5.750
Full|SHORT|all|return10|1251|804|354|0|391|59|44.030|44.030|0.000|46.766|-0.561|-0.361|5.549|5.527
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|narrow|1166|675|117|100|367|91|32.148|17.333|14.815|43.111|0.109|0.063|2.791|2.772
Validation|Both|all|return10|1166|675|124|100|365|86|33.185|18.370|14.815|43.704|0.185|0.107|2.227|2.191
Validation|SHORT|all|carry|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|filtered|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|narrow|389|239|117|0|105|17|48.954|48.954|0.000|52.301|-0.098|-0.060|0.638|0.683
Validation|SHORT|all|return10|389|239|124|0|103|12|51.883|51.883|0.000|53.975|0.119|0.073|0.707|0.685

## Paired differences

Return10 minus indicated control in percentage points with 95% intervals. Against R-095, validation short cover rate gained 2.929 pp but profitable share gained only 1.674 pp. Full gains were below two points and all four rate intervals include zero. Short rates exceeded R-085 in both windows. Pooled rates improved versus R-095 but fell versus R-085. Both pooled net denominators improved versus both controls in both windows. Versus R-076, pooled net/fill changed by −0.092 pp full and +0.192 pp validation. R-076 and R-085 have identical shorts.

Period|Side|Group|Versus|TP Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|narrow|0.499 [-0.367, 0.997]|0.499 [-0.367, 0.997]|0.000 [0.000, 0.000]|0.363 [-0.484, 0.872]|0.036 [-0.059, 0.094]|0.021 [-0.036, 0.056]
Full|Both|all|filtered|-2.061 [-2.866, -1.158]|-4.573 [-5.180, -3.496]|2.511 [1.862, 2.953]|-0.126 [-1.053, 0.946]|0.211 [0.060, 0.362]|0.079 [0.015, 0.132]
Full|Both|all|carry|1.379 [0.296, 2.250]|1.293 [0.382, 2.049]|0.086 [-0.572, 0.650]|1.338 [-0.467, 2.466]|-0.092 [-0.309, 0.091]|-0.334 [-0.832, 0.076]
Full|SHORT|all|narrow|1.368 [-0.954, 2.948]|1.368 [-0.954, 2.948]|0.000 [0.000, 0.000]|0.995 [-1.266, 2.609]|0.098 [-0.153, 0.272]|0.063 [-0.101, 0.176]
Full|SHORT|all|filtered|0.305 [-1.102, 1.675]|0.305 [-1.102, 1.675]|0.000 [0.000, 0.000]|0.483 [-1.041, 1.934]|0.034 [-0.112, 0.175]|0.234 [0.049, 0.375]
Full|SHORT|all|carry|0.305 [-1.102, 1.675]|0.305 [-1.102, 1.675]|0.000 [0.000, 0.000]|0.483 [-1.041, 1.934]|0.034 [-0.112, 0.175]|0.234 [0.049, 0.375]
Validation|Both|all|narrow|1.037 [-0.167, 2.137]|1.037 [-0.167, 2.137]|0.000 [0.000, 0.000]|0.593 [-0.460, 1.662]|0.077 [-0.078, 0.225]|0.044 [-0.046, 0.130]
Validation|Both|all|filtered|-2.572 [-3.345, -1.301]|-5.266 [-6.134, -3.896]|2.694 [2.267, 3.171]|-1.024 [-2.152, 0.777]|0.080 [-0.013, 0.222]|0.033 [-0.061, 0.113]
Validation|Both|all|carry|2.053 [0.755, 2.708]|1.647 [1.183, 2.647]|0.407 [-0.969, 0.831]|3.223 [1.508, 4.439]|0.192 [-0.028, 0.333]|0.114 [-0.224, 0.285]
Validation|SHORT|all|narrow|2.929 [-0.465, 6.015]|2.929 [-0.465, 6.015]|0.000 [0.000, 0.000]|1.674 [-1.316, 4.661]|0.217 [-0.227, 0.626]|0.133 [-0.146, 0.377]
Validation|SHORT|all|filtered|1.754 [-0.300, 3.835]|1.754 [-0.300, 3.835]|0.000 [0.000, 0.000]|1.790 [-0.137, 3.772]|0.145 [-0.061, 0.383]|0.099 [-0.189, 0.325]
Validation|SHORT|all|carry|1.754 [-0.300, 3.835]|1.754 [-0.300, 3.835]|0.000 [0.000, 0.000]|1.790 [-0.137, 3.772]|0.145 [-0.061, 0.383]|0.099 [-0.189, 0.325]

Validation short signal-booked drawdown worsened 10.82% relative to R-095 and short p95 loss increased 12.36% relative to R-085. Both breached 10%. Other tested short and pooled drawdown and tail comparisons passed. Loss percentiles use the lower order statistic among absolute negative returns. Pooled adverse gaps versus R-095 fell from 177 to 169 full and 56 to 52 validation. Dual touches stayed at three full and zero validation. Pooled peak slots stayed at 115 full and 49 validation. Same-name overlaps changed from 107 to 103 and 30 to 31 respectively.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10096, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no return10 fills, so all 12,000 fill-based differences are undefined. All net/key differences were defined. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify selection changes and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-096 directory and [R-095 PR #96](https://github.com/meskalinas23/stock-screener/tree/41c4f83b5c491e3f88cfe4453b2752239c1d0aac/research/R-095) at research/R-095 from immutable head `41c4f83b5c491e3f88cfe4453b2752239c1d0aac` and [R-094 PR #95](https://github.com/meskalinas23/stock-screener/tree/2ee709f9ea89c5a37b3fe3bd522402f3d0c02d6d/research/R-094) at research/R-094 from immutable head `2ee709f9ea89c5a37b3fe3bd522402f3d0c02d6d` and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 54 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
22e5592622ac8a5cce0fba2101d51a57f874db92d511b1676f40ffaa43c4f5c2  full-ledger.csv
82d1f24f9248a1a6870c5524f0f02426e84856535d787a211a2f72e4dc2a6747  reset-ledger.csv
a49214c04e47b6402e21a4ac928d6071c6b4ac5576f6972f6cbbb2785a00cb7c  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
c163b6f04da068c47e8c622470e7248b23a7a903065e95ba06fb8b525c8ec6c9  intervals.csv
59296942fb19010d178309eff38df7a4bec2a97b39184f86b3ea80e8f30ee895  local.sha256
6475c27f7db9408a9a4e2c1a7a85e0c8067916669c04da99c9a2888a826b1f47  metrics.csv
1c286d16d1fafcd9cd99aa239f4b9049ecc61d9f6fa28eed3ee8ef67e20106c2  changes.csv
7d632ab9e19748c7a267e1b5c0475cadffa6ede952a7bc865ca62fc4dbf0e310  monthly.csv
f918c1feb65df4108cb4006f4f06d7039692eac76e9c61a53c12002d53d47343  attribution.csv
3c1853d7d83faf852e4145ad132d74dfc85af7d1d1abd8650d20c808abfc7e94  quotas.csv
da7e5b148674ff2ddc3cfbf66e0feedce7abf78324450f8091c588aaa2f59ac8  tables.md
```
