# R-085 • Retain the narrowest half of each date’s long signals

**The ranking missed the required improvements.** Long SMA20-before-stop rates rose 1.087 percentage points full and 1.314 points in reused validation. Both missed 2 points. Long profitable share gained 1.640 and 3.453 points. The full profitable-share and validation target intervals crossed zero. The ranking retained 397 validation fills on multi-signal days, spread across 141 dates and 11 months, clearing the 100-fill and six-month minimum.

Pooled target and profitable rates improved in both samples. Pooled net stayed positive after ranking but declined over the full sample from 0.690% to 0.386% per fill and 0.689% to 0.276% per original key. Validation gains on both net measures have intervals spanning zero. No evidence for adoption.

## Outcomes

Carry denotes R-076. Filtered ranks exact stored (high − low) / close on the completed signal session in ascending order. Either counts full 5% covers plus fixed SMA20 hits before stops. Rates use fills. Positive means strictly positive after costs.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|328|743|328|23.445|0.000|23.445|43.460|1.263|0.720|6.334|8.205
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|100|262|74|22.936|0.000|22.936|38.073|0.222|0.124|2.194|2.699

## Filtered minus carry in pp with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3.440 [2.413, 4.341]|5.866 [5.044, 6.328]|-2.425 [-3.090, -1.536]|1.465 [-0.552, 2.933]|-0.304 [-0.622, -0.014]|-0.413 [-0.919, -0.004]
Full|LONG|all|carry|1.087 [0.087, 1.882]|0.000 [0.000, 0.000]|1.087 [0.087, 1.882]|1.640 [-0.513, 2.867]|-0.082 [-0.366, 0.168]|-0.624 [-1.346, -0.007]
Validation|Both|all|carry|4.626 [3.061, 5.161]|6.913 [6.265, 7.634]|-2.287 [-3.656, -1.829]|4.247 [2.555, 5.202]|0.112 [-0.145, 0.238]|0.081 [-0.246, 0.217]
Validation|LONG|all|carry|1.314 [-0.439, 1.909]|0.000 [0.000, 0.000]|1.314 [-0.439, 1.909]|3.453 [1.206, 4.917]|0.219 [-0.113, 0.463]|0.122 [-0.378, 0.328]

## Long attribution

Period|Metric|Control|Expected|Filtered|Allocation|Selection|Total change
---|---|---|---|---|---|---|---
Full|target_fill|22.358|21.466|23.445|-0.892|1.979|1.087
Full|positive_pct|41.820|41.714|43.460|-0.106|1.746|1.640
Full|mean_fill|1.345|1.236|1.263|-0.109|0.027|-0.082
Full|mean_eligible|1.344|0.705|0.720|-0.639|0.016|-0.624
Validation|target_fill|21.622|21.494|22.936|-0.128|1.442|1.314
Validation|positive_pct|34.620|35.180|38.073|0.560|2.893|3.453
Validation|mean_fill|0.003|0.029|0.222|0.026|0.193|0.219
Validation|mean_eligible|0.003|0.016|0.124|0.014|0.108|0.122

[Daily counts](daily.csv) distinguish signal counts from fills. Following [R-084](https://github.com/meskalinas23/stock-screener/tree/dfec90b05e338d4c983a1174f77720cd5bf88904/research/R-084), realized selected fills divided by control fills weight each date’s control target count, profitable count and net sum. Zero-fill dates contribute zero. Allocation equals that expectation minus all longs, selection equals filtered minus expectation. Both use the same selected fill count for matched rates and the original keys for net per key. This retrospective decomposition never determines eligibility. [Attribution](attribution.csv) includes all six periods and separate singleton and multi-signal comparisons.

Period|Singleton dates|Multi dates|Retained multi fills|Removed fills/month|Removed SMA / stop / expiry|Removed profitable|Removed net sum pp|Short days both arms
---|---|---|---|---|---|---|---|---
Full|207|357|1192|21.47|220 / 607 / 225|417|1530.046|10437
Validation|39|141|397|28.42|68 / 229 / 44|103|−94.587|2868

All singleton fills remained. Short debits stayed at 86.975 and 23.900 summed trade points. Up to 192 full and 70 validation longs remained in one month. April 2025 contributed −1246.311 pp of the full change against +393.102 pp in March 2025. Validation ranged from −33.468 pp in June to +80.604 pp in October 2026. These sums precede nominal sizing.

Both pooled booked drawdowns and conditional loss tails passed the 10% relative limit. Lower order p95/p99 losses moved from 6.729/12.522 to 6.749/12.513% full and 6.508/12.823 to 6.683/12.710% validation. Peak slots fell from 211 to 115 and 81 to 60. Same-name overlaps fell from 262 to 129 and 67 to 36. Adverse stop gaps fell from 281 to 205 and 88 to 59. Dual hits stayed at five and zero.

## Selection and exclusion audit

All 2,453 full and 1,765 reset long keys had valid prices. Rank independently within each schedule and day by exact rational range fraction then ASCII ticker, retaining ceil(n/2). No ties. Every decision was fixed before reading the control fill ledger. Both future full skips entered the ranking, one passed and one failed. Both remain zero with no replacements. All rejected keys earn zero. No absolute cutoff, tuning or new opportunities. Separately counting smaller fractions and ticker tie breaks verified every rank. Checks also confirmed all short returns, debits, exit dates and pooled exit drawdowns.

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. Both arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover both arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10085, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify exclusions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-085 directory and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.
