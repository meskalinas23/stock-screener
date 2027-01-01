# R-092 — Ranking long signals by ten-session downside semivariance

**The ranking fails the prespecified rate and full-period net requirements.** In reused validation it swapped 115 longs across ten months, above the 100-fill and six-month minimum. Six additional SMA20 hits lifted the target rate by 1.376 percentage points. Both selections had 166 profitable longs out of 436. Long net per fill rose only 0.003 pp in validation and fell 0.094 pp over the full period. Exploratory evidence for independent review.

## Selection audit

Rank every long key separately within its schedule and completed signal date. R-085 ranks ascending (high − low) / close. R-092 takes 11 consecutive stored closes ending at the signal close, converts each to an exact fraction, then averages the squared negative parts of the ten simple returns. Nonnegative returns contribute zero and the divisor stays ten. Sort ascending by score then ASCII ticker, keeping ceil(n/2) including singletons before inspecting next-open eligibility. No replacement, extra filter or exit change.

All 2,453 full and 1,765 reset long windows contained 11 finite positive closes. There were no exact score ties or quota boundary ties. The R-085 ledgers matched byte for byte. A separate check walked backward, summed squared drops divided by squared prior closes, then counted names ahead of each ticker. Every score, rank and quota matched. A second OHLC loop verified selected long exits and net. Both pooled booked drawdowns reconciled independently. All short outcomes and debits matched, including 10,437 full and 2,868 validation calendar days.

## Replacements and upside forgone

These are R-076 outcomes grouped by membership in the two selections. Neither means excluded by both. Upside sums positive net returns and loss sums absolute negative returns, in trade percentage points before weighting.

Period|Long selection|Keys|Fills|Months|Profitable|Net sum|Upside|Loss|Stop %|SMA20|Stops|Expired
---|---|---|---|---|---|---|---|---|---|---|---|---
Full|common|1061|1061|47|468|1274.27|4381.73|3107.46|52.12|258|553|250
Full|added|339|339|41|141|363.04|1359.68|996.63|53.98|82|183|74
Full|displaced|339|338|41|140|492.90|1523.63|1030.73|56.21|70|190|78
Full|neither|714|713|42|276|1167.00|3481.75|2314.75|59.47|138|424|151
Validation|common|321|321|11|130|113.75|1138.62|1024.87|57.32|80|184|57
Validation|added|115|115|10|36|-15.69|391.21|406.90|65.22|26|75|14
Validation|displaced|115|115|10|36|-17.06|389.42|406.48|67.83|20|78|17
Validation|neither|226|226|11|67|-78.89|758.46|837.35|68.14|42|154|30

One displaced and one jointly excluded full key skipped at the open. Equal quotas therefore yielded one extra full fill. Full long stop frequency fell from 53.11% to 52.57%, but the additions earned 163.95 points less upside than the displaced group and saved just 34.09 points of losses. Validation stops fell from 60.09% to 59.40%. The additions replaced 389.42 points of upside with 391.21 and incurred 0.43 more points of losses.

April 2025 contributed 50 of 339 full additions and −261.66 trade points versus R-085. February 2026 supplied the most validation additions (22). October and November 2026 contributed +61.15 and −48.64 respectively, large relative to the total validation gain of 1.37 points.

## Outcomes

carry = unfiltered R-076, filtered = primary R-085, downside = R-092. Rates use fills. TP combines W (fixed SMA20) and C (5% short cover). L is stop and E expiry. Retained and excluded use R-092 membership for all three arms.

Period|Side|Group|Arm|Keys|Fills|Short cover|SMA20|Stops|Expiry|TP %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|downside|3704|2651|547|340|1351|413|33.459|20.634|12.825|44.813|0.337|0.241|6.233|8.092
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|328|743|328|23.445|0.000|23.445|43.460|1.263|0.720|6.334|8.205
Full|LONG|all|downside|2453|1400|0|340|736|324|24.286|0.000|24.286|43.500|1.170|0.667|6.697|8.413
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|downside|1166|825|195|106|433|91|36.485|23.636|12.848|44.727|0.107|0.076|1.975|2.591
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|100|262|74|22.936|0.000|22.936|38.073|0.222|0.124|2.194|2.699
Validation|LONG|all|downside|777|436|0|106|259|71|24.312|0.000|24.312|38.073|0.225|0.126|1.545|2.178

## Paired differences

Downside minus indicated control in percentage points with 95% intervals. Neither long rate achieved the required +2 pp with positive lower bounds in both windows versus R-085. Pooled rates held or improved. Both long and pooled net denominators deteriorated over the full period. Versus unfiltered R-076 the validation long target rate rose 2.690 pp and profitable share rose 3.453 pp, but the full long net per original key declined 0.677 pp.

Period|Side|Group|Versus|TP Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|filtered|0.440 [-0.250, 1.227]|-0.008 [-0.028, 0.000]|0.448 [-0.247, 1.241]|0.021 [-0.939, 1.142]|-0.049 [-0.243, 0.137]|-0.035 [-0.164, 0.103]
Full|Both|all|carry|3.880 [2.675, 5.012]|5.858 [5.042, 6.315]|-1.977 [-2.797, -0.933]|1.485 [-0.336, 2.970]|-0.353 [-0.770, 0.027]|-0.448 [-1.031, 0.026]
Full|LONG|all|filtered|0.840 [-0.445, 2.442]|0.000 [0.000, 0.000]|0.840 [-0.445, 2.442]|0.040 [-1.596, 2.301]|-0.094 [-0.403, 0.281]|-0.053 [-0.223, 0.169]
Full|LONG|all|carry|1.927 [0.890, 3.191]|0.000 [0.000, 0.000]|1.927 [0.890, 3.191]|1.680 [0.224, 3.055]|-0.176 [-0.588, 0.254]|-0.677 [-1.470, 0.041]
Validation|Both|all|filtered|0.727 [0.422, 2.240]|0.000 [0.000, 0.000]|0.727 [0.422, 2.240]|0.000 [-0.800, 1.548]|0.002 [-0.080, 0.209]|0.001 [-0.055, 0.150]
Validation|Both|all|carry|5.353 [4.707, 6.308]|6.913 [6.258, 7.629]|-1.560 [-2.153, -0.770]|4.247 [3.011, 5.333]|0.114 [-0.040, 0.282]|0.082 [-0.181, 0.306]
Validation|LONG|all|filtered|1.376 [0.734, 4.478]|0.000 [0.000, 0.000]|1.376 [0.734, 4.478]|0.000 [-1.412, 2.978]|0.003 [-0.140, 0.401]|0.002 [-0.078, 0.229]
Validation|LONG|all|carry|2.690 [1.782, 4.940]|0.000 [0.000, 0.000]|2.690 [1.782, 4.940]|3.453 [2.661, 4.995]|0.222 [0.134, 0.476]|0.123 [-0.275, 0.466]

The largest relative deterioration across long and pooled booked drawdowns and loss percentiles versus R-085 was +6.26% for full pooled signal drawdown, within the 10% limit. Loss percentiles use the lower order statistic among absolute negative returns. Pooled adverse gaps rose from 205 to 207 full and 59 to 65 validation. Dual touches stayed at five full and zero validation. Pooled peak slots changed from 115 to 113 full and 60 to 61 validation. Same-name overlaps fell from 129 to 125 and 36 to 34 respectively.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10092, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no downside fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify selection changes and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-092 directory and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
python3 research/R-092/audit.py research/R-013 research/R-076 research/R-085
(cd research/R-092 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 36 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
e0006cc4777c64320e59ac2c6245470ac8d8543f14eceaf757010722327106da  full-ledger.csv
6659df13dfe535a6c0229b1e62f7045c9871b5f0926afca38d12544be141c39f  reset-ledger.csv
39a2b8d3484f8bf158210ed9060301e927a29f8f8151936d66f320bbcb0ba9d5  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
e0e1298e7a65cb095399deabdd71057e963ee38a2e2d473e488339a3c3583bdc  intervals.csv
e934492e23561ea92e4a4baae4e928bb78cff85db6f68cfbc1c81db70d22e44b  local.sha256
eaee644120dff349882e9e5bfe11de2389c2ad870c095bb565f3f4373074d091  metrics.csv
928f7cfa2f497aa8d41fa495954c1c4c2234183cce9db780887b46965813af0c  changes.csv
7e37612d3fc71cf5d48f60f831fb1f6f460dd328f48420033c6aaf1354b48dbe  monthly.csv
3366b45e171dc4a6eee0978dcfb5f01f3994cec0314064e8895c6d93bbe918ec  tables.md
```
