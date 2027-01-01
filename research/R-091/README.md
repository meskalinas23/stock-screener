# R-091 — Ranking long signals by close location

**The ranking fails the prespecified rate and net requirements.** In reused validation it swapped 163 longs across 11 months. The new group had 44 profitable fills versus 63 displaced, with 31 versus 36 SMA20 exits. Average long net fell from +0.222% to −0.119%. Pooled net also turned negative. The paired interval for the change in profitable share is below zero, while validation target and net intervals include zero. Exploratory evidence for independent review.

## Selection audit

On each schedule separately, rank every long key on each completed signal date. R-085 uses ascending (high − low) / close. R-091 uses descending (close − low) / (high − low), neutral 1/2 if high equals low, then ascending ASCII ticker. Calculate exact fractions from stored binary floats before subtraction. Keep ceil(n/2), including singletons, before checking next-open eligibility. No replacement, extra threshold or change to exits. No missing, malformed, flat or tied long ranking bars among 2,453 full and 1,765 reset observations. The two archive discrepancies noted below did not affect scores.

The R-085 ledgers matched byte for byte. A separate check counted how many names had a smaller normalized distance to the high or won an ASCII tie. Every rank and daily quota matched. A second OHLC loop verified selected long exits and net, and pooled exit drawdowns reconciled independently. All short outcomes and debits matched, including 10,437 full and 2,868 validation calendar days. Overlaps can change when a prior long changes.

Period|Long selection|Keys|Fills|Months|Profitable|Net sum (pp)|SMA20|Stops|Expired
---|---|---|---|---|---|---|---|---|---
Full|common|880|879|47|382|1106.59|202|463|214
Full|added|520|519|42|180|647.92|107|325|87
Full|displaced|520|520|42|226|660.59|126|280|114
Full|neither|533|533|41|237|882.13|113|282|138
Validation|common|273|273|11|103|38.86|64|163|46
Validation|added|163|163|11|44|-90.56|31|114|18
Validation|displaced|163|163|11|63|57.83|36|99|28
Validation|neither|178|178|11|59|-4.03|37|115|26

These are R-076 outcomes grouped by membership in the two selections. Neither means excluded by both. One common and one added full key skipped at the open, so equal quotas yielded one fewer fill. The 163 new validation fills exceed the required 100 across at least six months. April 2025 contributed 91 of 519 full additions and +201.41 trade percentage points versus R-085. Validation monthly differences ranged from −86.85 in November to +42.62 in October 2026. March accounted for 28 of 163 additions.

## Outcomes

carry = unfiltered R-076, filtered = primary R-085, location = R-091. Rates use fills. TP combines W (fixed SMA20) and C (5% short cover). L is stop and E expiry. Retained and excluded use R-091 membership for all three arms.

Period|Side|Group|Arm|Keys|Fills|Short cover|SMA20|Stops|Expiry|TP %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|location|3704|2649|547|309|1403|390|32.314|20.649|11.665|43.073|0.381|0.273|5.461|8.225
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|328|743|328|23.445|0.000|23.445|43.460|1.263|0.720|6.334|8.205
Full|LONG|all|location|2453|1398|0|309|788|301|22.103|0.000|22.103|40.200|1.255|0.715|5.974|8.558
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|location|1166|825|195|95|451|84|35.152|23.636|11.515|42.424|-0.075|-0.053|2.496|2.684
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|100|262|74|22.936|0.000|22.936|38.073|0.222|0.124|2.194|2.699
Validation|LONG|all|location|777|436|0|95|277|64|21.789|0.000|21.789|33.716|-0.119|-0.067|2.301|2.792

## Paired differences

Location minus indicated control in percentage points with 95% intervals. Neither long rate clears the required +2 pp with a positive lower bound in both windows. Pooled rates also fell. Versus R-076 the validation long target rate was 0.167 pp higher but profitable share was 0.905 pp lower.

Period|Side|Group|Versus|TP Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|filtered|-0.705 [-1.345, -0.087]|0.008 [0.000, 0.029]|-0.713 [-1.352, -0.100]|-1.720 [-2.371, -0.990]|-0.005 [-0.178, 0.203]|-0.003 [-0.132, 0.137]
Full|Both|all|carry|2.735 [1.682, 3.701]|5.874 [5.052, 6.325]|-3.138 [-3.675, -2.254]|-0.255 [-2.071, 1.117]|-0.308 [-0.532, -0.085]|-0.416 [-0.817, -0.075]
Full|LONG|all|filtered|-1.342 [-2.723, -0.165]|0.000 [0.000, 0.000]|-1.342 [-2.723, -0.165]|-3.259 [-4.620, -1.822]|-0.008 [-0.360, 0.343]|-0.005 [-0.212, 0.190]
Full|LONG|all|carry|-0.255 [-1.592, 0.900]|0.000 [0.000, 0.000]|-0.255 [-1.592, 0.900]|-1.619 [-3.703, -0.318]|-0.090 [-0.400, 0.181]|-0.629 [-1.205, -0.115]
Validation|Both|all|filtered|-0.606 [-1.444, 1.020]|0.000 [0.000, 0.000]|-0.606 [-1.444, 1.020]|-2.303 [-3.047, -0.738]|-0.180 [-0.282, 0.122]|-0.127 [-0.196, 0.088]
Validation|Both|all|carry|4.019 [3.133, 5.019]|6.913 [6.259, 7.640]|-2.893 [-3.645, -2.237]|1.944 [1.116, 3.012]|-0.068 [-0.164, 0.098]|-0.046 [-0.234, 0.092]
Validation|LONG|all|filtered|-1.147 [-2.760, 2.005]|0.000 [0.000, 0.000]|-1.147 [-2.760, 2.005]|-4.358 [-5.315, -1.441]|-0.340 [-0.519, 0.236]|-0.191 [-0.290, 0.136]
Validation|LONG|all|carry|0.167 [-1.404, 2.306]|0.000 [0.000, 0.000]|0.167 [-1.404, 2.306]|-0.905 [-2.083, 1.680]|-0.121 [-0.312, 0.306]|-0.069 [-0.355, 0.140]

The largest relative deterioration across long and pooled booked drawdowns and loss percentiles versus R-085 was +9.86% for validation pooled exit drawdown, within the 10% limit. Loss percentiles use the lower order statistic among absolute negative returns. Pooled adverse gaps fell from 205 to 196 full and 59 to 56 validation. Dual touches stayed at five full and zero validation. Pooled peak slots fell from 115 to 107 full and 60 to 58 validation. Same-name overlaps changed from 129 to 134 and 36 to 33 respectively.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10091, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no location fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify selection changes and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-091 directory and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
python3 research/R-091/audit.py research/R-013 research/R-076 research/R-085
(cd research/R-091 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 36 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
535ceb4de5c033a80090dad1e1575668d8e42c85c5c57228a32c5a91a34a1839  full-ledger.csv
05aa32a509f318f3d3fa1753d30425bb463fae31fd6fdd1159c09bbba76e4776  reset-ledger.csv
3b1ff604e5812309a3527d131a0d5ea9a750cb3340e5c92bd034f1cf286e93c2  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
14357b3dfaccfb873048f01cc986e237af1d02052b519b1dd0eed17589aadee3  intervals.csv
0efd826871c56b0af201dc4a791f57b8e05671855210b5d583d5bbd0e0978958  local.sha256
a544874bc555565a7b3b938f1045764955165895aebbd16e8c949d6bd97850b6  metrics.csv
d0084332255dadd08e04ba216e6c7de1b5af8e2debfce9a287cb5cb27ed22cff  changes.csv
dea2b00b3529596e0364d962831f905fdbf49c93da92b66739bfaca5766efbf5  monthly.csv
5602d10fe93fa60f4fda3615b8864cc0d814590f3928e50dae6e7890ada47ea8  tables.md
```
