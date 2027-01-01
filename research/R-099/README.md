# R-099 delayed long target updates

**The hypothesis failed.** Starting updates in session 11 increased long target and profitable rates versus R-085 in both windows. Both gains exceeded two percentage points with positive paired lower bounds. The delayed rule changed 548 full exits across 46 signal months and 123 validation exits across 11 months versus R-085. However, validation long net per fill fell from +0.222% to −0.166%, and pooled net per fill fell from +0.105% to −0.100%. Net per original key also declined. Long net per fill trailed R-098 in both windows, although both timing difference intervals include zero. No evidence for promotion. Exploratory only, pending independent review.

## Entry and exit audit


Keep R-085 longs ranked by ascending signal (high − low) / close using exact fractions and ASCII ticker ties. Keep ceil(n/2) per date before observing the open, including singletons. All R-085 and R-098 ledgers matched byte for byte before the change. All entries, skips and shorts remain fixed, including 10,437 full and 2,868 validation short calendar days. No replacements, recycling or new signals.

Follow the long convention in [R-023](https://github.com/meskalinas23/stock-screener/tree/a9fe02bae99f1f2f66401f3604f975a5018d4336/research/R-023) at `a9fe02bae99f1f2f66401f3604f975a5018d4336`. Through sessions 1–10 counting entry as one retain signal SMA20. For sessions 11 through 20, replace the target before the open with the larger of actual entry and math.fsum of the preceding 20 completed adjusted closes divided by 20. The target can rise or fall. No current session price enters the update. A separate loop rebuilt each window using exact fractions before rounding the sum, verified long exit dates, prices through net returns and change flags, and reconstructed both pooled booked drawdowns.


## Outcomes

Carry is R-076, filtered is R-085, moving is R-098 (updates from session 2) and delayed is R-099. TP counts SMA20 (W), entry floor (F) and capped short cover (C). Each floor loses 0.10 pp after costs. Rates use fills. All early exits remain in the comparison.

Period|Side|Group|Arm|Keys|Fills|Floor|Short cover|SMA20|Stops|Expiry|TP %|Cover %|SMA20 %|Floor %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|0|547|548|1965|642|29.579|14.776|14.803|0.000|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|0|547|328|1358|417|33.019|20.642|12.377|0.000|44.792|0.386|0.276|5.866|7.944
Full|Both|all|moving|3704|2650|5|547|727|1272|99|48.264|20.642|27.434|0.189|49.321|0.280|0.200|3.992|3.996
Full|Both|all|delayed|3704|2650|5|547|707|1290|101|47.509|20.642|26.679|0.189|48.604|0.222|0.159|4.388|4.267
Full|LONG|all|carry|2453|2451|0|0|548|1350|553|22.358|0.000|22.358|0.000|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|0|328|743|328|23.445|0.000|23.445|0.000|43.460|1.263|0.720|6.334|8.205
Full|LONG|all|moving|2453|1399|5|0|727|657|10|52.323|0.000|51.966|0.357|52.037|1.062|0.606|2.974|3.816
Full|LONG|all|delayed|2453|1399|5|0|707|675|12|50.893|0.000|50.536|0.357|50.679|0.953|0.543|2.999|4.436
Validation|Both|all|carry|1166|1166|0|195|168|665|138|31.132|16.724|14.408|0.000|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|0|195|100|436|94|35.758|23.636|12.121|0.000|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|moving|1166|825|2|195|189|419|20|46.788|23.636|22.909|0.242|47.515|-0.045|-0.032|2.555|2.648
Validation|Both|all|delayed|1166|825|2|195|183|423|22|46.061|23.636|22.182|0.242|46.909|-0.100|-0.070|2.773|2.867
Validation|LONG|all|carry|777|777|0|0|168|491|118|21.622|0.000|21.622|0.000|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|0|100|262|74|22.936|0.000|22.936|0.000|38.073|0.222|0.124|2.194|2.699
Validation|LONG|all|moving|777|436|2|0|189|245|0|43.807|0.000|43.349|0.459|43.349|-0.062|-0.035|2.167|2.401
Validation|LONG|all|delayed|777|436|2|0|183|249|2|42.431|0.000|41.972|0.459|42.202|-0.166|-0.093|2.385|2.739

## Paired differences

Delayed minus each comparator, in percentage points with 95% intervals.

Period|Side|Group|Versus|TP Δ|Cover Δ|SMA20 Δ|Floor Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|filtered|14.491 [11.958, 18.362]|0.000 [0.000, 0.000]|14.302 [11.760, 18.163]|0.189 [0.059, 0.406]|3.811 [1.920, 6.619]|-0.164 [-0.368, 0.085]|-0.117 [-0.265, 0.058]
Full|Both|all|moving|-0.755 [-1.172, -0.378]|0.000 [0.000, 0.000]|-0.755 [-1.172, -0.378]|0.000 [0.000, 0.000]|-0.717 [-1.143, -0.341]|-0.058 [-0.132, 0.030]|-0.041 [-0.090, 0.022]
Full|Both|all|carry|17.931 [15.225, 21.956]|5.866 [5.038, 6.322]|11.876 [9.287, 16.306]|0.189 [0.059, 0.406]|5.276 [1.824, 9.036]|-0.468 [-0.947, 0.000]|-0.530 [-1.144, 0.000]
Full|LONG|all|filtered|27.448 [24.379, 32.090]|0.000 [0.000, 0.000]|27.091 [24.015, 31.623]|0.357 [0.100, 0.785]|7.219 [3.986, 10.788]|-0.311 [-0.713, 0.145]|-0.177 [-0.410, 0.083]
Full|LONG|all|moving|-1.430 [-1.997, -0.761]|0.000 [0.000, 0.000]|-1.430 [-1.997, -0.761]|0.000 [0.000, 0.000]|-1.358 [-1.947, -0.686]|-0.110 [-0.225, 0.059]|-0.063 [-0.127, 0.035]
Full|LONG|all|carry|28.535 [25.442, 33.017]|0.000 [0.000, 0.000]|28.178 [25.068, 32.519]|0.357 [0.100, 0.785]|8.859 [4.460, 12.794]|-0.393 [-0.989, 0.182]|-0.801 [-1.693, 0.001]
Validation|Both|all|filtered|10.303 [8.092, 14.198]|0.000 [0.000, 0.000]|10.061 [8.083, 13.726]|0.242 [0.000, 0.509]|2.182 [1.506, 2.985]|-0.205 [-0.360, -0.053]|-0.145 [-0.244, -0.039]
Validation|Both|all|moving|-0.727 [-0.971, -0.255]|0.000 [0.000, 0.000]|-0.727 [-0.971, -0.255]|0.000 [0.000, 0.000]|-0.606 [-0.952, -0.240]|-0.055 [-0.143, 0.018]|-0.039 [-0.105, 0.012]
Validation|Both|all|carry|14.929 [12.872, 18.051]|6.913 [6.254, 7.625]|7.774 [5.519, 11.201]|0.242 [0.000, 0.509]|6.429 [4.972, 7.300]|-0.093 [-0.366, 0.035]|-0.064 [-0.410, 0.088]
Validation|LONG|all|filtered|19.495 [15.611, 26.087]|0.000 [0.000, 0.000]|19.037 [15.611, 25.227]|0.459 [0.000, 0.946]|4.128 [2.581, 6.111]|-0.387 [-0.611, -0.110]|-0.217 [-0.340, -0.064]
Validation|LONG|all|moving|-1.376 [-1.977, -0.458]|0.000 [0.000, 0.000]|-1.376 [-1.977, -0.458]|0.000 [0.000, 0.000]|-1.147 [-1.972, -0.415]|-0.103 [-0.296, 0.030]|-0.058 [-0.169, 0.017]
Validation|LONG|all|carry|20.810 [16.715, 26.498]|0.000 [0.000, 0.000]|20.351 [16.715, 25.670]|0.459 [0.000, 0.946]|7.582 [5.650, 9.546]|-0.168 [-0.501, 0.117]|-0.096 [-0.606, 0.136]

## Long exit transitions

L denotes stop, E expiry and S exclusion or skip. Changed means a different date or price. Saved loss and forgone upside sum differences in negative and positive return components respectively in trade percentage points. A negative saved amount means larger losses. Net change equals saved loss less forgone upside.

Period|Versus|Old|New|Changed|Keys|Wins gained|Lost|Saved loss|Forgone upside|Net change
---|---|---|---|---|---|---|---|---|---|---
Full|filtered|E|E|0|12|0|0|0.00|0.00|0.00
Full|filtered|E|F|1|4|0|1|1.94|3.57|-1.63
Full|filtered|E|W|1|312|36|1|51.75|70.56|-18.81
Full|filtered|L|F|1|1|0|0|5.00|0.00|5.00
Full|filtered|L|L|0|675|0|0|0.00|0.00|0.00
Full|filtered|L|W|1|67|67|0|361.05|-307.27|668.32
Full|filtered|S|S|0|1054|0|0|0.00|0.00|0.00
Full|filtered|W|W|0|164|0|0|0.00|0.00|0.00
Full|filtered|W|W|1|164|0|0|0.00|1087.49|-1087.49
Full|moving|E|E|0|10|0|0|0.00|0.00|0.00
Full|moving|F|F|0|5|0|0|0.00|0.00|0.00
Full|moving|L|L|0|657|0|0|0.00|0.00|0.00
Full|moving|S|S|0|1054|0|0|0.00|0.00|0.00
Full|moving|W|E|1|2|0|1|-2.61|16.16|-18.77
Full|moving|W|L|1|18|0|18|-92.60|132.05|-224.65
Full|moving|W|W|0|296|0|0|0.00|0.00|0.00
Full|moving|W|W|1|411|0|0|0.00|-90.04|90.04
Validation|filtered|E|E|0|2|0|0|0.00|0.00|0.00
Validation|filtered|E|F|1|2|0|1|0.32|3.57|-3.25
Validation|filtered|E|W|1|70|6|0|6.13|-5.71|11.83
Validation|filtered|L|L|0|249|0|0|0.00|0.00|0.00
Validation|filtered|L|W|1|13|13|0|67.79|-63.16|130.95
Validation|filtered|S|S|0|341|0|0|0.00|0.00|0.00
Validation|filtered|W|W|0|62|0|0|0.00|0.00|0.00
Validation|filtered|W|W|1|38|0|0|0.00|308.44|-308.44
Validation|moving|F|F|0|2|0|0|0.00|0.00|0.00
Validation|moving|L|L|0|245|0|0|0.00|0.00|0.00
Validation|moving|S|S|0|341|0|0|0.00|0.00|0.00
Validation|moving|W|E|1|2|0|1|-2.61|16.16|-18.77
Validation|moving|W|L|1|4|0|4|-20.40|39.56|-59.96
Validation|moving|W|W|0|63|0|0|0.00|0.00|0.00
Validation|moving|W|W|1|120|0|0|0.00|-33.72|33.72

Against R-085, validation saved 74.23 pp of losses but gave up 243.14 pp of upside. Against R-098, four validation targets became stops and two became expiries. Losses grew by 23.01 pp and upside fell by 22.00 pp. March 2026 accounted for 22 changed exits and −97.51 pp versus R-085, while October added 34.47 pp. Full results swung from +372.83 pp in March 2025 to −319.27 pp in April (91 changes), grouped by signal month.

Pooled validation exit drawdown rose 17.34% relative to R-085, breaching the 10% limit. Other long and pooled drawdown and p95/p99 loss comparisons against R-085 stayed within tolerance in both windows. Full delayed exposure peaked at 115 slots, with 129 overlapping entries, 187 adverse gaps and seven ambiguous bars. Validation had 60 slots at peak, 36 overlaps, 56 adverse gaps and no ambiguous bars.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. R-076 and R-085 use fixed signal SMA20 on longs. All shorts cover at 95% of entry when signal SMA20 is strictly lower, otherwise at signal SMA20. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10099, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify transitions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-099 directory and [R-098 PR #99](https://github.com/meskalinas23/stock-screener/tree/b7ec4d04c811d14d5c2a8d1cdd1edb6833f84fb0/research/R-098) at research/R-098 from immutable head `b7ec4d04c811d14d5c2a8d1cdd1edb6833f84fb0` and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
python3 research/R-098/audit.py research/R-013 research/R-076 research/R-085
(cd research/R-098 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-099/audit.py research/R-013 research/R-076 research/R-085 research/R-098
(cd research/R-099 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 54 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
271c56d5b89b84df978db14f36c9a972cc3bcde747b46b66f50ea9d113ceb882  full-ledger.csv
7ee687a34f4d2463f38045ab3890d7645d36589272b6b4fe428f12efd607ad55  reset-ledger.csv
a5e1e033d14df4f29a1e0914ebea619207a6063a3a06cd24056842efa44cae7a  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
eeb44b84f97eb1a5a3ffb444c087a9e4fb8ed85a1ea46958b5729cd71631218e  intervals.csv
a55fa1f6c0961131259a97cb34cb2c658e6bbf75a04b1b77b8674fc1c8784085  local.sha256
96252c81c63a0469b3fa01c4e2ace41700bdbd3a2e80790a445762e33a1c740b  metrics.csv
93865bffb2f018f05752f04cc495e01e77b1ebb9a9e19695a2ce4790888ef971  changes.csv
ee1f54f6e8211e66694d356b17009ad87527fab06e0b7b87f41a1272094f679f  monthly.csv
65decedccc5aed599553e7cd634880f644763c1d8aae1e6ce189d931316725fa  tables.md
```
