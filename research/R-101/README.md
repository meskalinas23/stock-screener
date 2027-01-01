# R-101 long ranking by ten-session overnight downside semivariance

**The hypothesis failed.** Compared with R-085, full long SMA20 hits fell by 0.874 percentage points and reused validation stayed at 100 of 436. Profitable long rates fell in both periods. Neither rate met the two-point requirement or had a positive paired lower bound. Net per fill and per original key declined for longs and pooled trades in both windows, with paired intervals spanning zero. Validation pooled net per fill went from +0.105% to −0.005%. The sample and risk criteria passed. No evidence for promotion. Exploratory only.

## Outcomes

Carry is unfiltered R-076, filtered is R-085 and overnight is R-101. Either counts fixed SMA20 and capped short covers. Rates use fills.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|overnight|3704|2651|547|316|1366|422|32.554|20.634|11.920|44.549|0.302|0.216|6.139|8.490
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|328|743|328|23.445|0.000|23.445|43.460|1.263|0.720|6.334|8.205
Full|LONG|all|overnight|2453|1400|0|316|751|333|22.571|0.000|22.571|43.000|1.103|0.629|6.607|8.850
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|overnight|1166|825|195|100|439|91|35.758|23.636|12.121|44.000|-0.005|-0.004|1.906|2.271
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|100|262|74|22.936|0.000|22.936|38.073|0.222|0.124|2.194|2.699
Validation|LONG|all|overnight|777|436|0|100|265|71|22.936|0.000|22.936|36.697|0.013|0.007|1.477|1.975

For context, [R-100 PR #101](https://github.com/meskalinas23/stock-screener/pull/101) at `f786670df3ecdb87cf7ab9bd70297512c5aaab32` reported 25.161% full and 24.312% validation long target rates with +1.102% and −0.053% net per fill. That closer-target ranking also missed the joint criteria. R-085 remains the primary comparator.

## Paired differences in percentage points with 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|filtered|-0.465 [-1.968, 1.004]|-0.008 [-0.029, 0.000]|-0.457 [-1.964, 1.021]|-0.243 [-1.582, 1.198]|-0.084 [-0.338, 0.195]|-0.060 [-0.228, 0.144]
Full|Both|all|carry|2.975 [1.144, 4.570]|5.858 [5.042, 6.316]|-2.883 [-4.299, -1.375]|1.221 [-0.851, 2.832]|-0.388 [-0.833, 0.001]|-0.473 [-1.070, 0.005]
Full|LONG|all|filtered|-0.874 [-3.454, 1.999]|0.000 [0.000, 0.000]|-0.874 [-3.454, 1.999]|-0.460 [-2.853, 2.393]|-0.161 [-0.583, 0.392]|-0.091 [-0.328, 0.235]
Full|LONG|all|carry|0.213 [-1.882, 2.432]|0.000 [0.000, 0.000]|0.213 [-1.882, 2.432]|1.180 [-0.799, 2.856]|-0.243 [-0.708, 0.226]|-0.715 [-1.534, 0.009]
Validation|Both|all|filtered|0.000 [-0.888, 1.564]|0.000 [0.000, 0.000]|0.000 [-0.888, 1.564]|-0.727 [-2.920, 2.209]|-0.110 [-0.388, 0.233]|-0.078 [-0.272, 0.167]
Validation|Both|all|carry|4.626 [3.411, 5.870]|6.913 [6.262, 7.633]|-2.287 [-3.276, -1.089]|3.520 [1.101, 5.842]|0.002 [-0.281, 0.286]|0.003 [-0.367, 0.328]
Validation|LONG|all|filtered|0.000 [-1.527, 3.039]|0.000 [0.000, 0.000]|0.000 [-1.527, 3.039]|-1.376 [-5.412, 4.176]|-0.209 [-0.720, 0.446]|-0.117 [-0.405, 0.253]
Validation|LONG|all|carry|1.314 [-0.143, 3.507]|0.000 [0.000, 0.000]|1.314 [-0.143, 3.507]|2.077 [-0.974, 5.789]|0.010 [-0.323, 0.397]|0.005 [-0.563, 0.496]

## Selection and adverse gaps

For each long signal on session t, use the ten opens from t−9 through t and their immediately preceding closes. Average the squared negative parts of open / prior close − 1 over all ten observations. Every required adjusted price was positive and consecutive. A separate check decoded the archived bars and recomputed every score as squared positive prior-close shortfalls divided by squared prior closes, averaged over ten. All exact fractions matched.

Rank ascending within schedule and signal date, breaking ties by ASCII ticker. Keep ceil(n/2) including singletons before testing the next regular open. R-085 uses (high − low) / close. Independent counts of smaller score and ticker pairs confirmed ranks. [Daily quotas](daily.csv) show no ties. Both rules selected 1,400 of 2,453 full longs. R-085 selected one of two ineligible opens while R-101 selected neither, explaining the extra fill. No replacement. Reset selected 977 of 1,765 with no skips. Short paths and charges matched exactly.

Long group|Fills|SMA20|Profitable|Adverse gaps|Excess loss pp|Avg win %|Avg loss %|Net sum pp
---|---|---|---|---|---|---|---|---
Full common|945|214|407|86|212.98|9.279|−5.276|938.09
Full added|455|102|195|32|60.95|9.965|−5.145|605.60
Full displaced|454|114|201|36|64.83|10.591|−5.137|829.09
Validation common|277|69|108|25|72.91|8.809|−5.399|39.00
Validation added|159|31|52|11|18.03|9.842|−5.094|−33.32
Validation displaced|159|31|58|15|12.98|9.943|−5.138|57.69

Validation added 159 fills over 11 months. Both windows lost six profitable trades. Long stop gaps fell from 122 to 118 full and 40 to 36 in validation. Aggregate losses beyond the 5% stop before costs fell from 277.81 to 273.93 trade pp full but rose from 85.89 to 90.95 in validation. Fewer gaps did not ensure smaller losses. The worst validation long gap still cost 12.315 pp beyond the stop. [Changes](changes.csv) uses unfiltered outcomes for each group, including names neither rule chose. Retained and excluded use R-101 selection for every arm.

April 2025 contributed −309.43 pp on 69 additions, exceeding the full net decline of 223.48 pp. Validation ranged from −82.78 pp in March to +75.56 pp in October 2026. These are sums of trade returns. Full pooled R-101 had 201 gaps, five dual touches, 128 overlaps and 117 peak slots. Validation had 55 gaps, no dual touches, 31 overlaps and 59 peak slots. The largest relative deterioration among long and pooled booked drawdowns and p95/p99 losses was 7.87% for full long exit drawdown, below 10%. Independent date aggregation verified both drawdowns by side and arm for full, reset and validation.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10101, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no overnight fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify selection changes and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-101 directory and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 36 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
83c6a5dc29e6368f610b806c4449f2f400b8c0382408abffbda973b276415171  full-ledger.csv
23a2e4193f482f56f103a6c1c9b86367714e7992bfc496fc715f358cbbc284ed  reset-ledger.csv
72424856076fb315d61a9fef50312db523fdb4798cbbb5acff45afc798d93e52  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
3238658549e0cf0f71d7480cb4bfb5dd0b788ac54add4aefe6ff2892c2484e0c  intervals.csv
cc1e2829d7704992054c3ea979e54d535d7982721b1f6ff8a3ea1aea5852eeac  local.sha256
540f501c0dafc0397a1d9d5ed2759716b7fa26eb3298fb38058670218d726226  metrics.csv
11d6a5e4638d9a8a6abde98b3561ddc8acc4a01cecda3a6e1e3af3f4fcaabc1f  changes.csv
368ea5e958a6d4aedea51996f59ed5a76b71228a849559693d21f82ce0b801c8  monthly.csv
e386fc35722fff56265cabc9639ba4fda5fdf193f78bcb24356824d35d85a8de  daily.csv
96ed27603ce23bc511ed36f77edb8ee7163673e83ae80e556dac8ff26eb5bb71  tables.md
```
