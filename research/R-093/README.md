# R-093 — Ranking long signals by downside share

**The ranking fails the rate, validation expectancy and drawdown requirements.** Compared with R-092, reused validation gained three SMA20 exits but lost 18 profitable expiries. The profitable share fell from 38.073% to 34.633%. Average net per long fill fell from +0.225% to +0.164%. Full-period net improved, concentrated in April 2025. Exploratory evidence for independent review.

## Selection audit

Rank every long key separately within its schedule and completed signal date. Convert 11 stored closes ending on that date to exact fractions before computing ten simple returns. R-092 divides the sum of squared negative returns by ten. R-093 changes only the denominator to the sum of all ten squared returns, using 1/2 if all returns are zero. Sort ascending by score then ASCII ticker, keeping ceil(n/2) including singletons before checking next-open eligibility. No replacement, additional filter or exit change.

All 2,453 full and 1,765 reset windows contained 11 finite positive closes. No zero denominators occurred. Two full keys tied, neither at the selection boundary. Reset had no ties. The R-085 and R-092 ledgers matched byte for byte. A separate check walked backward, accumulated squared advances and declines separately and counted names ahead of each ticker. Every score, rank and quota matched. A second OHLC loop verified selected long exits and net. Both pooled booked drawdowns reconciled independently. All short outcomes and debits matched, including 10,437 full and 2,868 validation calendar days.

## Replacements versus R-092

R-076 outcomes grouped by membership in the two selections. Neither means excluded by both. Upside sums positive net returns and loss sums absolute negative returns, in trade percentage points before weighting.

Period|Long selection|Keys|Fills|Months|Profitable|Profitable expiries|Net sum|Upside|Loss|Stop %|SMA20|Stops|Expired
---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|common|863|863|47|362|155|901.33|3487.88|2586.56|53.88|207|465|191
Full|added|537|535|42|209|67|1028.24|2754.58|1726.35|58.88|142|315|78
Full|displaced|537|537|42|247|114|735.99|2253.53|1517.54|50.47|133|271|133
Full|neither|516|516|39|207|141|631.67|2250.80|1619.13|57.95|66|299|151
Validation|common|257|257|11|90|29|-32.94|835.39|868.33|62.26|61|160|36
Validation|added|179|179|11|61|13|104.39|721.89|617.50|64.25|48|115|16
Validation|displaced|179|179|11|76|31|131.00|694.44|563.45|55.31|45|99|35
Validation|neither|162|162|11|42|28|-200.35|425.98|626.32|72.22|14|117|31

Two added full keys skipped at the open. Full long stop frequency rose from 52.57% to 55.79%. Additions earned 501.06 more upside points than displaced trades but incurred 208.81 more losses. The 179 new validation fills across 11 months clear the 100-fill and six-month minimum. Validation stops rose from 59.40% to 63.07%. Replacements earned 721.89 points against 694.44 forgone, but incurred 617.50 losses against 563.45 avoided. Net difference was −26.61 points.

April 2025 contributed 85 of 535 full additions and +436.95 trade points versus R-092, more than the full +292.25 difference. February 2026 supplied the most validation additions (33). March and July 2026 contributed +65.38 and −73.08 respectively.

## Outcomes

carry = unfiltered R-076, filtered = safeguard R-085, downside = primary R-092, share = R-093. Rates use fills. TP combines W (fixed SMA20) and C (5% short cover). L is stop and E expiry. Retained and excluded use R-093 membership for all four arms.

Period|Side|Group|Arm|Keys|Fills|Short cover|SMA20|Stops|Expiry|TP %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|downside|3704|2651|547|340|1351|413|33.459|20.634|12.825|44.813|0.337|0.241|6.233|8.092
Full|Both|all|share|3704|2649|547|349|1395|358|33.824|20.649|13.175|43.413|0.447|0.320|5.640|7.858
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|328|743|328|23.445|0.000|23.445|43.460|1.263|0.720|6.334|8.205
Full|LONG|all|downside|2453|1400|0|340|736|324|24.286|0.000|24.286|43.500|1.170|0.667|6.697|8.413
Full|LONG|all|share|2453|1398|0|349|780|269|24.964|0.000|24.964|40.844|1.380|0.787|6.108|8.265
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|downside|1166|825|195|106|433|91|36.485|23.636|12.848|44.727|0.107|0.076|1.975|2.591
Validation|Both|all|share|1166|825|195|109|449|72|36.848|23.636|13.212|42.909|0.075|0.053|2.396|2.484
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|100|262|74|22.936|0.000|22.936|38.073|0.222|0.124|2.194|2.699
Validation|LONG|all|downside|777|436|0|106|259|71|24.312|0.000|24.312|38.073|0.225|0.126|1.545|2.178
Validation|LONG|all|share|777|436|0|109|275|52|25.000|0.000|25.000|34.633|0.164|0.092|2.266|2.339

## Paired differences

Share minus indicated control in percentage points with 95% intervals. Neither long rate achieved the required +2 pp with positive lower bounds in both windows versus R-092. Pooled profitable rates declined. Both net denominators improved for longs and pooled in full but fell below both ranked controls in validation, where paired net intervals include zero. Versus R-076, the validation long target rate rose 3.378 pp but profitable share rose only 0.013 pp.

Period|Side|Group|Versus|TP Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|downside|0.365 [-0.902, 1.639]|0.016 [0.000, 0.047]|0.349 [-0.925, 1.625]|-1.401 [-2.619, -0.413]|0.111 [-0.198, 0.461]|0.079 [-0.149, 0.308]
Full|Both|all|filtered|0.805 [-0.124, 1.714]|0.008 [0.000, 0.029]|0.797 [-0.132, 1.708]|-1.380 [-2.224, -0.641]|0.061 [-0.135, 0.263]|0.044 [-0.101, 0.178]
Full|Both|all|carry|4.245 [2.869, 5.425]|5.874 [5.075, 6.333]|-1.628 [-2.544, -0.322]|0.085 [-1.906, 1.406]|-0.242 [-0.509, 0.002]|-0.369 [-0.803, -0.012]
Full|LONG|all|downside|0.679 [-1.899, 2.733]|0.000 [0.000, 0.000]|0.679 [-1.899, 2.733]|-2.656 [-5.229, -0.702]|0.211 [-0.410, 0.765]|0.119 [-0.245, 0.424]
Full|LONG|all|filtered|1.519 [-0.271, 2.875]|0.000 [0.000, 0.000]|1.519 [-0.271, 2.875]|-2.616 [-4.254, -1.251]|0.117 [-0.278, 0.446]|0.066 [-0.165, 0.250]
Full|LONG|all|carry|2.606 [0.722, 4.077]|0.000 [0.000, 0.000]|2.606 [0.722, 4.077]|-0.976 [-3.301, 0.298]|0.035 [-0.298, 0.283]|-0.558 [-1.198, -0.016]
Validation|Both|all|downside|0.364 [-1.659, 1.671]|0.000 [0.000, 0.000]|0.364 [-1.659, 1.671]|-1.818 [-3.478, -0.955]|-0.032 [-0.328, 0.164]|-0.023 [-0.236, 0.112]
Validation|Both|all|filtered|1.091 [-0.336, 2.960]|0.000 [0.000, 0.000]|1.091 [-0.336, 2.960]|-1.818 [-3.104, -0.803]|-0.031 [-0.300, 0.216]|-0.022 [-0.216, 0.151]
Validation|Both|all|carry|5.716 [4.408, 6.671]|6.913 [6.271, 7.639]|-1.196 [-3.054, 0.334]|2.429 [1.051, 2.705]|0.081 [-0.157, 0.196]|0.059 [-0.303, 0.195]
Validation|LONG|all|downside|0.688 [-3.368, 2.870]|0.000 [0.000, 0.000]|0.688 [-3.368, 2.870]|-3.440 [-6.593, -1.732]|-0.061 [-0.645, 0.284]|-0.034 [-0.365, 0.158]
Validation|LONG|all|filtered|2.064 [-0.661, 5.333]|0.000 [0.000, 0.000]|2.064 [-0.661, 5.333]|-3.440 [-5.811, -1.542]|-0.058 [-0.588, 0.392]|-0.032 [-0.333, 0.222]
Validation|LONG|all|carry|3.378 [0.809, 5.677]|0.000 [0.000, 0.000]|3.378 [0.809, 5.677]|0.013 [-2.630, 1.932]|0.161 [-0.239, 0.492]|0.089 [-0.471, 0.289]

Validation signal-booked drawdown versus R-092 worsened 46.65% for longs and 21.34% pooled, breaching the 10% limit. All other full and validation long and pooled drawdown and loss-tail comparisons versus both ranked controls passed. Loss percentiles use the lower order statistic among absolute negative returns. Pooled adverse gaps fell from 207 to 191 full and 65 to 57 validation versus R-092. Dual touches stayed at five full and zero validation. Pooled peak slots fell from 113 to 108 full and 61 to 56 validation. Same-name overlaps changed from 125 to 134 and 34 to 32 respectively.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10093, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no share fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify selection changes and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-093 directory and [R-092 PR #93](https://github.com/meskalinas23/stock-screener/tree/38d2f74f3c0ebf680d242c72d9d4695a42c1c0ba/research/R-092) at research/R-092 from immutable head `38d2f74f3c0ebf680d242c72d9d4695a42c1c0ba` and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
python3 research/R-093/audit.py research/R-013 research/R-076 research/R-085 research/R-092
(cd research/R-093 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 54 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
3b6870e615122dade85342369f8d1a569a46a797899168acf737838f9f6f25b7  full-ledger.csv
cb34a132a8e0c7eb564e96a4b2a86b3c560fcc53e8adc33d5c3ae98ec0c5c61a  reset-ledger.csv
3336b8d8b989e96af142a133b12979d0efd50c6a9ebcf8bf4b4367a716de1739  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
2ce3b7789b0f55a285ea7a997d8e8ef54687e0e51d5a00f93f4aec073e7ae2f4  intervals.csv
1f1f7bdea32011e3461ab52ff519a055996cd3cbd0cd15996559be7400da8836  local.sha256
d20ac7aa4117a503316944e1469e0e0d52d2f72c585ea7f4b053f0e7518dbb30  metrics.csv
a1f7ba05d53ba80a86deb462a4a86a9a0c166725652b56c3486f804065535fb5  changes.csv
76a64ebfb7458684a37f0bde6e640ff972cf4503bc79c2314724762156ee6481  monthly.csv
f93a43edf15f543d7f9cdb9475bc4162013398fd32a048603fe15eabbd103d56  tables.md
```
