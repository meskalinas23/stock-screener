# R-098 — Updating the long SMA20 target daily

**The rule clears the rate and sample thresholds but fails the net requirements.** In reused validation 17 stops and 74 expiries became target exits. Profitable longs rose from 166 to 189 of 436. However, the 98 original SMA20 winners whose exits changed earned 413.53 fewer trade percentage points in total. Average long net fell from +0.222% to −0.062% and pooled net also turned negative. Paired net intervals include zero. Exploratory evidence for independent review.

## Entry and exit audit

Keep R-085 longs ranked by ascending signal (high − low) / close using exact fractions and ASCII ticker ties. Keep ceil(n/2) per date before observing the open, including singletons. Both R-085 ledgers matched byte for byte before the change. All entries, skips and shorts remain fixed, including 10,437 full and 2,868 validation short calendar days. No replacements, recycling or new signals.

Follow the long convention in [R-023](https://github.com/meskalinas23/stock-screener/tree/a9fe02bae99f1f2f66401f3604f975a5018d4336/research/R-023) at `a9fe02bae99f1f2f66401f3604f975a5018d4336`. On entry day retain signal SMA20. For sessions 2 through 20, replace the target before the open with the larger of actual entry and math.fsum of the preceding 20 completed adjusted closes divided by 20. The target can rise or fall. No current session price enters the update. A separate loop rebuilt each window using exact fractions before rounding the sum, verified long exit dates, prices through net returns and change flags, and reconstructed both pooled booked drawdowns.

## Outcomes

carry = unfiltered R-076, filtered = primary R-085, moving = R-098. Rates use fills. TP counts W (SMA20), F (entry floor) and C (short cover). F is a target execution at entry and loses 0.10 pp after costs. There were five full and two validation floor exits. Only 726 of 727 full W exits were profitable after fees, versus 189 of 189 in validation. The metrics fields target_fill, avg_target and negative_hits refer to W only. Reward and risk ratios describe entry geometry.

Period|Side|Group|Arm|Keys|Fills|Floor|Short cover|SMA20|Stops|Expiry|TP %|Cover %|SMA20 %|Floor %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|0|547|548|1965|642|29.579|14.776|14.803|0.000|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|0|547|328|1358|417|33.019|20.642|12.377|0.000|44.792|0.386|0.276|5.866|7.944
Full|Both|all|moving|3704|2650|5|547|727|1272|99|48.264|20.642|27.434|0.189|49.321|0.280|0.200|3.992|3.996
Full|LONG|all|carry|2453|2451|0|0|548|1350|553|22.358|0.000|22.358|0.000|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|0|328|743|328|23.445|0.000|23.445|0.000|43.460|1.263|0.720|6.334|8.205
Full|LONG|all|moving|2453|1399|5|0|727|657|10|52.323|0.000|51.966|0.357|52.037|1.062|0.606|2.974|3.816
Validation|Both|all|carry|1166|1166|0|195|168|665|138|31.132|16.724|14.408|0.000|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|0|195|100|436|94|35.758|23.636|12.121|0.000|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|moving|1166|825|2|195|189|419|20|46.788|23.636|22.909|0.242|47.515|-0.045|-0.032|2.555|2.648
Validation|LONG|all|carry|777|777|0|0|168|491|118|21.622|0.000|21.622|0.000|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|0|100|262|74|22.936|0.000|22.936|0.000|38.073|0.222|0.124|2.194|2.699
Validation|LONG|all|moving|777|436|2|0|189|245|0|43.807|0.000|43.349|0.459|43.349|-0.062|-0.035|2.167|2.401

## Paired differences

Moving minus indicated control in percentage points with 95% intervals. Both long rates exceed +2 pp with positive lower bounds in both windows, even counting only SMA20 for the target comparison. Pooled rates improve. Net per fill and per original key fall for longs and pooled in both windows. Versus R-076 pooled net/fill changed by −0.410 pp full and −0.038 pp validation.

Period|Side|Group|Versus|TP Δ|Cover Δ|SMA20 Δ|Floor Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|filtered|15.245 [12.644, 19.449]|0.000 [0.000, 0.000]|15.057 [12.450, 19.278]|0.189 [0.059, 0.406]|4.528 [2.359, 7.755]|-0.106 [-0.355, 0.188]|-0.076 [-0.257, 0.129]
Full|Both|all|carry|18.686 [15.841, 23.011]|5.866 [5.040, 6.316]|12.631 [9.911, 17.356]|0.189 [0.059, 0.406]|5.993 [2.332, 10.098]|-0.410 [-0.926, 0.089]|-0.489 [-1.111, 0.049]
Full|LONG|all|filtered|28.878 [25.693, 33.370]|0.000 [0.000, 0.000]|28.520 [25.323, 32.951]|0.357 [0.099, 0.783]|8.578 [4.847, 12.626]|-0.201 [-0.692, 0.319]|-0.115 [-0.400, 0.179]
Full|LONG|all|carry|29.965 [26.757, 34.370]|0.000 [0.000, 0.000]|29.607 [26.362, 33.903]|0.357 [0.099, 0.783]|10.218 [5.444, 14.619]|-0.283 [-0.965, 0.346]|-0.738 [-1.677, 0.071]
Validation|Both|all|filtered|11.030 [8.718, 14.767]|0.000 [0.000, 0.000]|10.788 [8.714, 14.286]|0.242 [0.000, 0.510]|2.788 [1.823, 3.882]|-0.150 [-0.363, 0.065]|-0.106 [-0.246, 0.048]
Validation|Both|all|carry|15.656 [13.517, 18.605]|6.913 [6.267, 7.641]|8.501 [6.131, 11.756]|0.242 [0.000, 0.510]|7.035 [5.466, 8.047]|-0.038 [-0.350, 0.154]|-0.025 [-0.394, 0.158]
Validation|LONG|all|filtered|20.872 [16.706, 27.310]|0.000 [0.000, 0.000]|20.413 [16.706, 26.457]|0.459 [0.000, 0.943]|5.275 [3.117, 7.937]|-0.284 [-0.613, 0.134]|-0.159 [-0.341, 0.077]
Validation|LONG|all|carry|22.186 [17.835, 27.809]|0.000 [0.000, 0.000]|21.727 [17.835, 26.914]|0.459 [0.000, 0.943]|8.728 [6.326, 11.235]|-0.065 [-0.457, 0.360]|-0.038 [-0.570, 0.246]

## Long exit transitions versus R-085

L means stop, E expiry and S no fill including excluded keys. Changed means the date or price differs. There were 725 changes in 47 full signal months and 189 in 11 validation months, clearing 100 across six months. Saved loss is old absolute losses minus new absolute losses. Forgone upside is old positive returns minus new positive returns. Both sum trade percentage points before nominal weighting. Negative forgone upside means higher gains.

Period|Old|New|Changed|Keys|Wins gained|Lost|Saved loss|Forgone upside|Net change
---|---|---|---|---|---|---|---|---|---
Full|E|E|0|10|0|0|0.00|0.00|0.00
Full|E|F|1|4|0|1|1.94|3.57|-1.63
Full|E|W|1|314|37|1|54.36|-104.52|158.88
Full|L|F|1|1|0|0|5.00|0.00|5.00
Full|L|L|0|657|0|0|0.00|0.00|0.00
Full|L|W|1|85|85|0|453.65|-478.87|932.53
Full|S|S|0|1054|0|0|0.00|0.00|0.00
Full|W|W|0|7|0|0|0.00|0.00|0.00
Full|W|W|1|321|0|0|0.00|1376.01|-1376.01
Validation|E|F|1|2|0|1|0.32|3.57|-3.25
Validation|E|W|1|72|7|0|8.73|-87.21|95.94
Validation|L|L|0|245|0|0|0.00|0.00|0.00
Validation|L|W|1|17|17|0|88.19|-108.75|196.94
Validation|S|S|0|341|0|0|0.00|0.00|0.00
Validation|W|W|0|2|0|0|0.00|0.00|0.00
Validation|W|W|1|98|0|0|0.00|413.53|-413.53

Full losses fell 514.96 points but upside fell 796.18. Validation saved 97.24 against 221.14 forgone. Full monthly net differences ranged from −296.28 in April 2025 (127 changes) to +464.36 in March 2025. Validation ranged from −101.40 in March to +64.20 in October 2026. February had the most validation changes (32).

Pooled adverse gaps fell from 205 to 186 full and 59 to 56 validation. Dual touches rose from five to six full and stayed zero in validation. All booked drawdowns and loss tails met the 10% relative limit versus R-085. The largest increase was 8.42% for validation pooled exit drawdown. Loss percentiles use the lower order statistic among absolute negative returns. Pooled peak slots fell from 115 to 112 full and 60 to 59 validation. Same-name overlaps stayed at 129 and 36 respectively.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. Controls use fixed signal SMA20 on longs. All shorts cover at 95% of entry when signal SMA20 is strictly lower, otherwise at signal SMA20. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10098, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify transitions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-098 directory and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 36 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
4524d382d10c10f0a9b66728c6cdec917c5d3e24f1fa0d6bd41ca6b39b571b2f  full-ledger.csv
345b6ab21de0f15c7786059ac45858a5e194a27b9ea312f5ae698a6195f87767  reset-ledger.csv
5548dad5500a61f89a438c78a5981c5b76e85375fd8e19f0597a4f1a1cd0db4c  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
a2309f5aab46ae681c54ad7f7e2a346ef291a6247aa8af2c53f9eec7d67e7b0e  intervals.csv
0ac0180c9db3910260c393fc9a5b2eccb194a6582c4010c1b1c44fdd7372a65e  local.sha256
8d5bd8c04f4080eed33468c1e7f2e82b8d2845549eec8d125afd5872b55f21cc  metrics.csv
13baba0be0a8213d7e0da741793d4a5271a7f1b193b0587a16197aae5b60b372  changes.csv
b9d72eac557d5ceb222b75e2738329a4591a84e365d954936d4c1f29b6326093  monthly.csv
74da4d957c33e961f3ddf62eb3b5ba7bc9b794da5b45d113ad441944da4f50d2  tables.md
```
