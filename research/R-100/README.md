# R-100 long ranking by distance to the fixed target

**The hypothesis failed.** Versus R-085, long target rates gained 1.716 pp full and 1.376 pp in reused validation. Both paired lower bounds were positive but both gains missed 2 pp. Profitable rates declined for longs and pooled trades in both windows. Validation long net per fill fell from +0.222% to −0.053% and pooled net from +0.105% to −0.040%. Returns per original key also fell. Paired net differences against R-085 include zero. Validation long p95 loss rose from 6.749% to 7.882% (+16.79% relative), breaching the 10% limit. Other long and pooled drawdown and tail comparisons against R-085 stayed within tolerance. Exploratory only. No evidence for promotion.

## Outcomes

Carry is unfiltered R-076, filtered is R-085 and near is R-100. Either counts fixed SMA20 and capped short covers. Rates use fills.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|Both|all|near|3704|2650|547|352|1357|394|33.925|20.642|13.283|44.679|0.301|0.215|6.430|8.153
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|328|743|328|23.445|0.000|23.445|43.460|1.263|0.720|6.334|8.205
Full|LONG|all|near|2453|1399|0|352|742|305|25.161|0.000|25.161|43.245|1.102|0.628|6.899|8.513
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|near|1166|825|195|106|438|86|36.485|23.636|12.848|44.121|-0.040|-0.028|1.701|2.302
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|100|262|74|22.936|0.000|22.936|38.073|0.222|0.124|2.194|2.699
Validation|LONG|all|near|777|436|0|106|264|66|24.312|0.000|24.312|36.927|-0.053|-0.030|1.599|2.165

## Paired differences in percentage points with 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|filtered|0.906 [0.304, 1.334]|0.000 [0.000, 0.000]|0.906 [0.304, 1.334]|-0.113 [-1.010, 0.907]|-0.085 [-0.255, 0.091]|-0.061 [-0.173, 0.068]
Full|Both|all|carry|4.346 [3.147, 5.249]|5.866 [5.053, 6.324]|-1.520 [-2.312, -0.576]|1.351 [-0.483, 2.724]|-0.389 [-0.777, -0.037]|-0.474 [-1.037, -0.018]
Full|LONG|all|filtered|1.716 [0.611, 2.429]|0.000 [0.000, 0.000]|1.716 [0.611, 2.429]|-0.214 [-1.769, 1.801]|-0.161 [-0.437, 0.187]|-0.092 [-0.243, 0.111]
Full|LONG|all|carry|2.803 [1.481, 3.588]|0.000 [0.000, 0.000]|2.803 [1.481, 3.588]|1.426 [0.097, 2.416]|-0.243 [-0.604, 0.114]|-0.716 [-1.495, -0.029]
Validation|Both|all|filtered|0.727 [0.110, 1.865]|0.000 [0.000, 0.000]|0.727 [0.110, 1.865]|-0.606 [-2.130, 0.753]|-0.145 [-0.410, 0.149]|-0.103 [-0.280, 0.107]
Validation|Both|all|carry|5.353 [4.236, 6.309]|6.913 [6.270, 7.629]|-1.560 [-2.754, -0.581]|3.641 [1.373, 4.785]|-0.033 [-0.385, 0.248]|-0.022 [-0.424, 0.294]
Validation|LONG|all|filtered|1.376 [0.187, 3.665]|0.000 [0.000, 0.000]|1.376 [0.187, 3.665]|-1.147 [-3.886, 1.453]|-0.275 [-0.720, 0.289]|-0.154 [-0.402, 0.164]
Validation|LONG|all|carry|2.690 [1.397, 4.439]|0.000 [0.000, 0.000]|2.690 [1.397, 4.439]|2.306 [0.324, 3.609]|-0.056 [-0.431, 0.326]|-0.033 [-0.642, 0.449]

## Long selection

Rank within schedule and completed signal day by ascending fixed signal SMA20 divided by signal close minus one. Compare with ascending (high − low) / close. Use exact fractions of stored numbers, ASCII ticker for ties and ceil(n/2) including singletons before testing eligibility at the next open. All long targets exceeded positive signal closes. Every rank also matched an independent count of smaller score and ticker pairs. [Daily quotas](daily.csv) show no ties or boundary splits. Of 2,453 full long keys each rule selected 1,400. Both skipped one selected and one excluded opportunity at the open. No replacement. Reset selected 977 of 1,765 with no skips. All short paths and fees matched, including 10,437 full and 2,868 validation borrow days.

Group|Fills|Target hits|Profitable|Mean distance at open %|Mean win %|Mean loss %|Sum net pp
---|---|---|---|---|---|---|---
Full common|1000|248|441|12.739|9.175|−5.226|1124.76
Full added|399|104|164|12.329|9.977|−5.190|416.60
Full displaced|399|80|167|17.140|11.133|−5.245|642.41
Validation common|292|72|118|12.142|8.364|−5.344|57.20
Validation added|144|34|43|11.965|10.448|−5.244|−80.36
Validation displaced|144|28|48|17.547|11.272|−5.224|39.49

The sample passed with 144 added validation fills over 11 months. Six extra hits coincided with five fewer profitable trades and smaller average winners. Full gained 24 hits but lost three profitable trades. April 2025 alone contributed −225.88 pp on 57 swaps, close to the entire full difference of −225.82 pp. Validation ranged from −86.18 pp in March to +81.99 pp in October 2026. These are sums of trade returns. [Changes](changes.csv) measures each selection group using R-076 outcomes, including the shadow outcomes of names selected by neither rule. Retained and excluded use the near mask for every arm.

The full near arm had 201 adverse gaps, five dual touches, 117 overlapping entries and 109 peak slots. Validation had 62 gaps, no dual touches, 29 overlaps and 59 peak slots. Independent date aggregation confirmed both drawdowns for each arm and side on full, reset and validation.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10100, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no near fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify exclusions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-100 directory and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
python3 research/R-100/audit.py research/R-013 research/R-076 research/R-085
(cd research/R-100 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 36 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
591d9901148fb8370d59991c913b5c1e16838d37ed56b23f118be537b7e60143  full-ledger.csv
42c6e78108575bf55453f0364b6a7a35afb91113c857c45f2b9d20ca9cf8c59e  reset-ledger.csv
582e5d06edd114ffc4855c228ccf41d26fc89dd948525f3d4df320aeb4be83fe  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
0153b77638e28f51bc782c554c6e522e709f41ef7e086d6ce3c9d5b475a2f8d1  intervals.csv
438c651ba6d99050f9330d5e0770e08fc7eb54e88827f4b3a0f717bf84244544  local.sha256
a3f768dc4996304ed4d01258670f9e4bd27ef26b9caaef0b70856e2941b3a157  metrics.csv
d01c958016a08ab68f31150e9b4427f672e32f2878ae8729b4d4eeec56db129d  changes.csv
7ed94470415d3242c57de039a24fa04807cbd21d99739d4fd6a2838539b424a7  monthly.csv
dfea2e24fa643d62b8dda81cdcd6c0df9c576ff82ee876ef65fd7d924878ab80  daily.csv
3b07432b39fe2fc0a6041cc79ebe35dd549b4c2750683d36f12dad39df5fa96a  tables.md
```
