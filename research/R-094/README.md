# R-094 — Prioritizing shorts that closed near their daily low

**The ranking fails the rate, net and risk requirements.** In reused validation the cover rate fell from 50.129% to 47.699% and the profitable share fell from 52.185% to 50.209%. The 150 excluded shorts gained 53.26 trade percentage points after costs while the 239 retained shorts lost 63.23. Average net per retained short remained negative in both windows. Exploratory evidence for independent review.

## Selection audit

Reproduce R-085 long selection by ascending signal range divided by close. Preserve every selected long, skip and exit. Within each schedule and completed signal date rank all short keys by ascending (close − low) / (high − low), using exact fractions of stored prices, 1/2 for flat bars and ascending ASCII ticker for ties. Keep ceil(n/2), including singletons, before checking next-open eligibility. No substitutions or further filters.

All 1,251 full and 682 reset short signal bars passed the range checks. No missing, flat, malformed or tied short scores occurred. Both R-085 ledgers matched byte for byte before short filtering. A separate check used one minus normalized distance to the high and counted names ahead of each ticker. All ranks and quotas matched. A second OHLC loop verified every short exit and fee and both pooled drawdowns reconciled independently. No short skipped at the open.

## Short fills and borrowing

The sample clears 150 retained and 75 excluded validation fills across at least six months each. Excluded rows show their R-085 outcomes. Days are calendar days summed across positions. Borrow and net are summed trade percentage points before nominal weighting. Net already includes borrow.

Period|Selection|Fills|Months|Profitable|Days|Borrow|Net|Covers|Stops|Expiry
---|---|---|---|---|---|---|---|---|---|---
Full|Retained|804|47|378|6403|53.358|-413.846|362|389|53
Full|Excluded|447|42|201|4034|33.617|-330.472|185|226|36
Validation|Retained|239|11|120|1761|14.675|-63.228|114|110|15
Validation|Excluded|150|11|83|1107|9.225|53.265|81|64|5

Borrow saved was 4,034 days (33.617 pp) full and 1,107 days (9.225 pp) validation. Of 804 full selections, 254 singletons averaged −0.361% and 550 on multi-signal dates averaged −0.586%. Validation had 51 singletons at −0.489% and 188 selections from 338 multi-signal keys at −0.204%. The largest full monthly exclusion was 43 in May 2025. Validation monthly net differences ranged from −28.00 trade points in February to +16.42 in January 2026. November had the most exclusions (28).

## Date allocation versus selection

For attribution only, weight each R-085 short fill on a signal date by k/n, where k is retained fills and n is original fills that day. The weighted mean gives each date its realized retained count while averaging over all its names. Allocation is weighted minus original, selection is actual minus weighted. These retrospective weights never enter ranking or execution. Differences are percentage points. See [attribution](attribution.csv) for all periods and cohorts.

Period|Metric|Original fills|Retained|Original|Weighted|Actual|Allocation|Selection|Total change
---|---|---|---|---|---|---|---|---|---
Full|tp_pct|1251|804|43.725|43.882|45.025|0.157|1.143|1.300
Full|positive_pct|1251|804|46.283|46.203|47.015|-0.080|0.812|0.732
Full|mean_fill|1251|804|-0.595|-0.592|-0.515|0.003|0.077|0.080
Validation|tp_pct|389|239|50.129|49.351|47.699|-0.778|-1.652|-2.430
Validation|positive_pct|389|239|52.185|51.345|50.209|-0.840|-1.136|-1.976
Validation|mean_fill|389|239|-0.026|-0.102|-0.265|-0.077|-0.162|-0.239

Within-date selection contributed −1.652 pp of the validation cover decline and date allocation contributed −0.778 pp. Full-period gains in both short rates were below two points and their paired intervals include zero.

## Outcomes

carry = unfiltered R-076, filtered = primary R-085, location = R-094. Rates use fills. TP combines W (fixed SMA20) and C (5% short cover). L is stop and E expiry. Retained and excluded use R-094 membership for all three arms. In changes.csv common denotes retained R-085 fills, displaced denotes newly excluded shorts and neither covers existing long exclusions.

Period|Side|Group|Arm|Keys|Fills|Short cover|SMA20|Stops|Expiry|TP %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|location|3704|2203|362|328|1132|381|31.321|16.432|14.889|44.757|0.614|0.365|5.901|8.037
Full|SHORT|all|carry|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|filtered|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|location|1251|804|362|0|389|53|45.025|45.025|0.000|47.015|-0.515|-0.331|4.778|4.733
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|location|1166|675|114|100|372|89|31.704|16.889|14.815|42.370|0.050|0.029|2.485|2.446
Validation|SHORT|all|carry|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|filtered|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|location|389|239|114|0|110|15|47.699|47.699|0.000|50.209|-0.265|-0.163|1.298|1.230

## Paired differences

Location minus indicated control in percentage points with 95% intervals. Pooled rates fell versus R-085 in both windows. Both pooled net denominators improved in full and declined in validation. Versus R-076, pooled validation net/fill improved 0.056 pp with an interval spanning zero. R-076 and R-085 have identical short outcomes.

Period|Side|Group|Versus|TP Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|filtered|-1.698 [-2.701, -0.312]|-4.209 [-5.149, -2.598]|2.511 [1.862, 2.936]|-0.035 [-1.172, 1.410]|0.228 [0.065, 0.412]|0.089 [0.015, 0.176]
Full|Both|all|carry|1.742 [0.911, 2.802]|1.656 [0.906, 2.762]|0.086 [-0.576, 0.634]|1.429 [0.132, 2.361]|-0.075 [-0.263, 0.107]|-0.324 [-0.819, 0.074]
Full|SHORT|all|filtered|1.300 [-0.494, 3.832]|1.300 [-0.494, 3.832]|0.000 [0.000, 0.000]|0.732 [-0.853, 2.828]|0.080 [-0.083, 0.311]|0.264 [0.049, 0.477]
Full|SHORT|all|carry|1.300 [-0.494, 3.832]|1.300 [-0.494, 3.832]|0.000 [0.000, 0.000]|0.732 [-0.853, 2.828]|0.080 [-0.083, 0.311]|0.264 [0.049, 0.477]
Validation|Both|all|filtered|-4.054 [-4.676, -3.479]|-6.747 [-7.616, -5.868]|2.694 [2.270, 3.179]|-2.357 [-2.931, -1.556]|-0.056 [-0.140, 0.039]|-0.046 [-0.121, -0.005]
Validation|Both|all|carry|0.572 [-1.050, 1.149]|0.165 [-0.479, 0.715]|0.407 [-0.957, 0.862]|1.890 [0.369, 2.804]|0.056 [-0.185, 0.211]|0.035 [-0.312, 0.188]
Validation|SHORT|all|filtered|-2.430 [-4.675, -1.480]|-2.430 [-4.675, -1.480]|0.000 [0.000, 0.000]|-1.976 [-4.406, -0.319]|-0.239 [-0.478, -0.091]|-0.137 [-0.377, -0.014]
Validation|SHORT|all|carry|-2.430 [-4.675, -1.480]|-2.430 [-4.675, -1.480]|0.000 [0.000, 0.000]|-1.976 [-4.406, -0.319]|-0.239 [-0.478, -0.091]|-0.137 [-0.377, -0.014]

Validation short p95 loss rose from 6.109% to 6.865%, a 12.36% relative increase exceeding 10%. Other full and validation short and pooled drawdown and tail comparisons passed versus R-085. Loss percentiles use the lower order statistic among absolute negative returns. Pooled adverse gaps fell from 205 to 170 full and 59 to 56 validation. Dual touches fell from five to four full and stayed zero in validation. Pooled peak slots stayed at 115 full and fell from 60 to 45 validation. Same-name overlaps fell from 129 to 100 and 36 to 29 respectively.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10094, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no location fills, so all 12,000 fill-based differences are undefined. All net/key differences were defined. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify selection changes and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-094 directory and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 36 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
3d93499c7225b4cc35d3edd30099e2372afe782fbcbe6eb8b31028925c31f47e  full-ledger.csv
0c371dba194c96d63bfa5f3a974996775da5a3eb0b8be03ec56cc6a078abc019  reset-ledger.csv
4794cb2aca86dba5e87b6429ad457fab80f1b5a2892d0a81156581def1339c8b  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
87947ccecccad22ac44373ca8e9beaceda88a65ce3db0de06a5e98ba5e8c19b9  intervals.csv
a6bf7b2093f11b2f0c17e326b24cee3e2e9e279eb4ceb80c4c26a977c8b8c201  local.sha256
8f153d9fd65cbeed671bcbc79137b8a4ecfbb319c00b51939055a56fb6b6256c  metrics.csv
cd5a89e8891f2e7e1c8338d9d6b65e29f29adbb657422a4157081aa4d6a8e920  changes.csv
8730469518370116bfa471f5453896d7f2be841ae1ca1cbc6b91c9f4d21261d3  monthly.csv
9eaefa50fb8cd8cf8f8f85c8c8def58c480a3ec5a88bea517e1c17f96e124822  attribution.csv
b8cf73041f22503a89d72429fa9a51e385b9cd12d2e58726c4adf186b446843d  tables.md
```
