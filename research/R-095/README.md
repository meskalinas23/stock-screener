# R-095 — Prioritizing shorts with narrower daily ranges

**The ranking fails the sample, rate, net and risk requirements.** It replaced 73 validation shorts across 11 months, below the 75-fill minimum. Compared with R-094, it reduced validation stops from 110 to 105 and raised profitable share by 2.092 percentage points. But cover rate gained only 1.255 pp and both paired intervals include zero. Over the full period both rates declined and stops increased from 389 to 391. Short net per fill remained negative in both windows. Exploratory evidence for independent review.

## Selection audit

Preserve R-085 longs, including all skips and exits. R-094 ranks shorts ascending by (close − low) / (high − low). R-095 changes only the short score to (high − low) / close. Within schedule and completed signal date convert stored prices to exact fractions before arithmetic. Sort ascending with ASCII ticker ties. Keep ceil(n/2) including singletons before checking next-open eligibility. No replacements or extra filters.

All 1,251 full and 682 reset short signal bars passed the range and positive-price checks. No missing, flat, malformed or tied short scores occurred. R-085 and R-094 ledgers matched byte for byte. A separate check computed high/close minus low/close and counted names ahead of each ticker. Every rank and [daily quota](quotas.csv) matched. A second OHLC loop verified every short exit and fee and both pooled drawdowns reconciled independently. No short skipped at the open.

## Short fills versus R-094

Neither means excluded by both rankings. Outcomes show the R-085 fills for each group. Days are summed calendar days. Borrow and net are summed trade percentage points before nominal weighting. Net includes borrow.

Period|Selection|Fills|Months|Profitable|Gaps|Days|Borrow|Net|Covers|Stops|Expiry
---|---|---|---|---|---|---|---|---|---|---|---
Full|common|595|47|278|38|5252|43.767|-326.340|264|285|46
Full|added|209|38|90|17|2182|18.183|-203.961|79|106|24
Full|displaced|209|38|100|10|1151|9.592|-87.506|98|104|7
Full|neither|238|41|111|18|1852|15.433|-126.511|106|120|12
Validation|common|166|11|89|13|1483|12.358|4.925|83|69|14
Validation|added|73|11|36|3|608|5.067|-28.308|34|36|3
Validation|displaced|73|11|31|3|278|2.317|-68.152|31|41|1
Validation|neither|77|10|47|0|499|4.158|81.573|47|28|2

Borrow rose from 6,403 to 7,434 days full (+8.592 pp) and 1,761 to 2,091 validation (+2.750 pp). Compared with R-085 this saved 3,003 and 777 days respectively. Round-trip charges were unchanged versus R-094 at 80.4 and 23.9 summed points. Of 804 full selections, 254 singletons averaged −0.361% and 550 on multi-signal dates averaged −0.798%. Validation had 51 singletons at −0.489% and 188 selections from 338 multi-signal keys at +0.008%. May 2025 had the most full replacements (18). February 2026 contributed +32.37 of the +39.84 validation net difference, with 13 replacements. November contributed −23.21 on 12 replacements.

## Date allocation versus selection

For attribution only, weight each R-085 short fill on a signal date by k/n, where k is retained fills and n is original fills that day. The weighted mean gives each date its realized retained count while averaging over all its names. Allocation is weighted minus original, selection is actual minus weighted. These retrospective weights never enter ranking or execution. Differences are percentage points. See [attribution](attribution.csv) for all periods and cohorts.

Period|Metric|Original fills|Retained|Original|Weighted|Actual|Allocation|Selection|Total change
---|---|---|---|---|---|---|---|---|---
Full|tp_pct|1251|804|43.725|43.882|42.662|0.157|-1.220|-1.063
Full|positive_pct|1251|804|46.283|46.203|45.771|-0.080|-0.432|-0.512
Full|mean_fill|1251|804|-0.595|-0.592|-0.660|0.003|-0.067|-0.065
Validation|tp_pct|389|239|50.129|49.351|48.954|-0.778|-0.397|-1.175
Validation|positive_pct|389|239|52.185|51.345|52.301|-0.840|0.956|0.116
Validation|mean_fill|389|239|-0.026|-0.102|-0.098|-0.077|0.005|-0.072

Versus R-085 the validation cover decline reflects both date allocation (−0.778 pp) and selection (−0.397 pp). R-094 and R-095 have identical daily fill counts, so their rate differences come entirely from within-date selection.

## Outcomes

carry = unfiltered R-076, filtered = R-085 safeguard, location = primary R-094, narrow = R-095. Rates use fills. TP combines W (fixed SMA20) and C (5% short cover). L is stop and E expiry. Retained and excluded use R-095 membership for all four arms. Monthly before and delta use R-094, while saved_days uses R-085.

Period|Side|Group|Arm|Keys|Fills|Short cover|SMA20|Stops|Expiry|TP %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|location|3704|2203|362|328|1132|381|31.321|16.432|14.889|44.757|0.614|0.365|5.901|8.037
Full|Both|all|narrow|3704|2203|343|328|1134|398|30.458|15.570|14.889|44.303|0.561|0.334|5.988|7.996
Full|SHORT|all|carry|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|filtered|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|location|1251|804|362|0|389|53|45.025|45.025|0.000|47.015|-0.515|-0.331|4.778|4.733
Full|SHORT|all|narrow|1251|804|343|0|391|70|42.662|42.662|0.000|45.771|-0.660|-0.424|5.668|5.750
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|location|1166|675|114|100|372|89|31.704|16.889|14.815|42.370|0.050|0.029|2.485|2.446
Validation|Both|all|narrow|1166|675|117|100|367|91|32.148|17.333|14.815|43.111|0.109|0.063|2.791|2.772
Validation|SHORT|all|carry|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|filtered|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|location|389|239|114|0|110|15|47.699|47.699|0.000|50.209|-0.265|-0.163|1.298|1.230
Validation|SHORT|all|narrow|389|239|117|0|105|17|48.954|48.954|0.000|52.301|-0.098|-0.060|0.638|0.683

## Paired differences

Narrow minus indicated control in percentage points with 95% intervals. Pooled rates declined versus both controls in full and versus R-085 in validation. Both pooled net denominators fell in full versus R-094. Validation pooled net per original key fell versus R-085 despite a small per-fill improvement. Versus R-076, pooled net/fill changed by −0.128 pp full and +0.115 pp validation. R-076 and R-085 have identical shorts.

Period|Side|Group|Versus|TP Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|location|-0.862 [-1.821, 0.087]|-0.862 [-1.821, 0.087]|0.000 [0.000, 0.000]|-0.454 [-1.312, 0.506]|-0.053 [-0.139, 0.041]|-0.031 [-0.085, 0.025]
Full|Both|all|filtered|-2.560 [-3.323, -1.518]|-5.072 [-5.713, -3.771]|2.511 [1.854, 2.941]|-0.489 [-1.438, 0.747]|0.175 [0.024, 0.340]|0.058 [-0.003, 0.130]
Full|Both|all|carry|0.880 [0.009, 1.946]|0.794 [0.028, 1.814]|0.086 [-0.579, 0.647]|0.975 [-0.612, 2.261]|-0.128 [-0.334, 0.076]|-0.355 [-0.845, 0.055]
Full|SHORT|all|location|-2.363 [-4.709, 0.248]|-2.363 [-4.709, 0.248]|0.000 [0.000, 0.000]|-1.244 [-3.542, 1.408]|-0.145 [-0.372, 0.117]|-0.093 [-0.246, 0.075]
Full|SHORT|all|filtered|-1.063 [-2.301, 0.824]|-1.063 [-2.301, 0.824]|0.000 [0.000, 0.000]|-0.512 [-1.851, 1.363]|-0.065 [-0.193, 0.138]|0.171 [-0.009, 0.353]
Full|SHORT|all|carry|-1.063 [-2.301, 0.824]|-1.063 [-2.301, 0.824]|0.000 [0.000, 0.000]|-0.512 [-1.851, 1.363]|-0.065 [-0.193, 0.138]|0.171 [-0.009, 0.353]
Validation|Both|all|location|0.444 [-0.712, 2.615]|0.444 [-0.712, 2.615]|0.000 [0.000, 0.000]|0.741 [-0.689, 2.725]|0.059 [-0.071, 0.264]|0.034 [-0.041, 0.156]
Validation|Both|all|filtered|-3.609 [-4.907, -1.394]|-6.303 [-7.692, -3.995]|2.694 [2.274, 3.178]|-1.616 [-3.294, 0.899]|0.003 [-0.185, 0.267]|-0.012 [-0.110, 0.114]
Validation|Both|all|carry|1.016 [-0.339, 2.336]|0.609 [-0.628, 2.466]|0.407 [-0.934, 0.844]|2.631 [0.590, 4.517]|0.115 [-0.119, 0.315]|0.070 [-0.223, 0.169]
Validation|SHORT|all|location|1.255 [-2.024, 7.200]|1.255 [-2.024, 7.200]|0.000 [0.000, 0.000]|2.092 [-1.923, 7.692]|0.167 [-0.198, 0.757]|0.102 [-0.120, 0.487]
Validation|SHORT|all|filtered|-1.175 [-3.951, 3.084]|-1.175 [-3.951, 3.084]|0.000 [0.000, 0.000]|0.116 [-2.529, 3.669]|-0.072 [-0.325, 0.316]|-0.034 [-0.332, 0.346]
Validation|SHORT|all|carry|-1.175 [-3.951, 3.084]|-1.175 [-3.951, 3.084]|0.000 [0.000, 0.000]|0.116 [-2.529, 3.669]|-0.072 [-0.325, 0.316]|-0.034 [-0.332, 0.346]

Versus R-094, full short signal and exit booked drawdowns worsened 18.64% and 21.48%. Validation pooled drawdowns worsened 12.32% and 13.31% and short p99 loss increased 19.38%. Versus R-085, validation pooled exit drawdown and short p95 loss increased 13.46% and 12.36%. Each breached 10%. Loss percentiles use the lower order statistic among absolute negative returns. Pooled adverse gaps versus R-094 rose from 170 to 177 full and stayed at 56 validation. Dual touches fell from four to three full and stayed zero in validation. Pooled peak slots stayed at 115 full and rose from 45 to 49 validation. Same-name overlaps rose from 100 to 107 and 29 to 30 respectively.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10095, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no narrow fills, so all 12,000 fill-based differences are undefined. All net/key differences were defined. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify selection changes and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-095 directory and [R-094 PR #95](https://github.com/meskalinas23/stock-screener/tree/2ee709f9ea89c5a37b3fe3bd522402f3d0c02d6d/research/R-094) at research/R-094 from immutable head `2ee709f9ea89c5a37b3fe3bd522402f3d0c02d6d` and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 54 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
45dab4f61d4f1f4f53f27f695b88c55a41c825c7436153cfc0c274202dbdd09c  full-ledger.csv
d0d32248955f1a2ec6c83bcd20d27f10e0fdd37a0d4a18197ae32841afc2ba0c  reset-ledger.csv
33b2a797b4054c4eab80bcdcf988677f75ad35682eb1daa581630bf191def126  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
59ef05849990512c857feaed38b3ab9b1cdcf6c6a88e2209b41491a269eb6c52  intervals.csv
ea3788f74c176e3be52129148ae1c3daf4b3069c64194973dd4d1bcf8280030f  local.sha256
d802279500c1132ce5441d201740edb9c44d0c75f00a9f6ed3914d0af2d0cb23  metrics.csv
9802b8bccb40e0da151b8a13d5b8f118f4a429be36f1c81992de25a9de302142  changes.csv
f899240c91ba8539a58aef36b9f1a15296472ae63f9f864b862ddb180bc42700  monthly.csv
e894b2fcf005f51012a0bce79594aa21fe3d5ff391bbd916b24623c6b22b25a6  attribution.csv
3c1853d7d83faf852e4145ad132d74dfc85af7d1d1abd8650d20c808abfc7e94  quotas.csv
85d68b3af9b25ba4dd6dabaf306ef382cbf4c8e93d4a3c81488f6a4ab90301a0  tables.md
```
