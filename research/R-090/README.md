# R-090 — Exiting after a failed 5% advance

**The rule fails the target and expectancy requirements.** It gained 56 profitable validation longs and lost four, raising the profitable share from 38.073% to 50.000%. But it displaced 61 of 100 SMA20 exits. Average net per long fill fell from +0.222% to +0.013% and pooled net turned slightly negative. The validation net difference interval includes zero. Exploratory evidence for independent review only.

The daily R-085 rule ranks original longs by ascending signal (high − low) / close using exact fractions of archived floats, breaking ties by ASCII ticker. Keep the first ceil(n/2) before observing the open. No reranking, substitution, recycling or new entries. Both R-085 ledgers matched byte for byte before the change. Shorts, skips and entry prices stay fixed, including 10,437 full and 2,868 validation short calendar days. A second OHLC loop using a running high and pending order verified every filled long trigger, exit date and net and reconstructed pooled exit drawdowns.

## Exit sequence

On a filled long, check the original stop, signal SMA20 and session 20 expiry first. If still open, remember the first high at or above 105% of entry. At the first close strictly below that level on or after the touch, schedule an exit for the following regular open. At that open a price at or below the stop fills there, a price at or above SMA20 fills at SMA20, otherwise sell at the open before checking intraday extremes. No triggering-close fill or expiry extension. The rule needs only completed bars to submit the market exit. Actual auction execution and conditional order priority remain assumptions.

Period|Triggers|Trigger months|Touch and fade same day|Next-open exits|Stop gaps|SMA20 gaps|Market exits
---|---|---|---|---|---|---|---
Full|615|48|385|615|4|0|611
Reused validation|174|12|110|174|1|0|173

The sample clears 100 triggers and six months. Validation signals span 11 months, with one November signal triggering in December. March 2026 contributed −86.87 trade percentage points of net difference and October +79.43. Full monthly extremes were April 2025 (−690.43) and March 2025 (+360.69). Concentration makes a single average sensitive to the calendar.

## Outcomes

carry = unfiltered R-076, filtered = primary R-085, fade = R-090. Rates use fills. TP counts only W (fixed SMA20) and C (short 5% cover). F market exits never count as targets. [R-089](https://github.com/meskalinas23/stock-screener/tree/177ab8f55aa67f118e3fa284b5e4e184571414ac/research/R-089) at `177ab8f55aa67f118e3fa284b5e4e184571414ac` is summary context only. Its hard cap left two full SMA20 exits versus 119 here and 328 for R-085. No cap was tested here.

Period|Side|Group|Arm|Keys|Fills|Market|Short cover|SMA20|Stops|Expiry|TP %|Cover %|SMA20 %|Market %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|0|547|548|1965|642|29.579|14.776|14.803|0.000|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|0|547|328|1358|417|33.019|20.642|12.377|0.000|44.792|0.386|0.276|5.866|7.944
Full|Both|all|fade|3704|2650|611|547|119|1201|172|25.132|20.642|4.491|23.057|50.792|0.047|0.034|5.140|4.918
Full|LONG|all|carry|2453|2451|0|0|548|1350|553|22.358|0.000|22.358|0.000|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|0|328|743|328|23.445|0.000|23.445|0.000|43.460|1.263|0.720|6.334|8.205
Full|LONG|all|fade|2453|1399|611|0|119|586|83|8.506|0.000|8.506|43.674|54.825|0.621|0.354|2.908|3.206
Validation|Both|all|carry|1166|1166|0|195|168|665|138|31.132|16.724|14.408|0.000|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|0|195|100|436|94|35.758|23.636|12.121|0.000|44.727|0.105|0.074|2.581|2.443
Validation|Both|all|fade|1166|825|173|195|39|381|37|28.364|23.636|4.727|20.970|51.030|-0.005|-0.004|1.542|1.602
Validation|LONG|all|carry|777|777|0|0|168|491|118|21.622|0.000|21.622|0.000|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|0|100|262|74|22.936|0.000|22.936|0.000|38.073|0.222|0.124|2.194|2.699
Validation|LONG|all|fade|777|436|173|0|39|207|17|8.945|0.000|8.945|39.679|50.000|0.013|0.007|1.285|1.541

## Paired differences

Fade minus indicated control, percentage points with 95% intervals. Both long profitable-share gains exceed 2 pp with positive lower bounds. Long and pooled target rates and both net denominators fall in both windows. Both booked drawdowns improve. The largest relative increase in loss tails was 9.06% (validation long p95), within 10%. Loss percentiles use the lower order statistic among absolute negative returns. Pooled adverse gaps fell from 205 to 175 full and 59 to 50 validation. Dual touches stayed at five full and zero validation, all stop first. No full long dual touches remained. Pooled peak slots fell from 115 to 98 full and 60 to 59 validation.

Period|Side|Group|Versus|TP Δ|Cover Δ|SMA20 Δ|Market Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|filtered|-7.887 [-10.550, -5.600]|0.000 [0.000, 0.000]|-7.887 [-10.550, -5.600]|23.057 [18.138, 29.488]|6.000 [3.578, 8.874]|-0.339 [-0.694, -0.015]|-0.242 [-0.482, -0.011]
Full|Both|all|carry|-4.447 [-7.347, -2.026]|5.866 [5.053, 6.322]|-10.312 [-12.879, -7.605]|23.057 [18.138, 29.488]|7.465 [3.309, 11.401]|-0.643 [-1.281, -0.066]|-0.656 [-1.375, -0.032]
Full|LONG|all|filtered|-14.939 [-17.739, -11.792]|0.000 [0.000, 0.000]|-14.939 [-17.739, -11.792]|43.674 [39.271, 47.491]|11.365 [7.512, 14.537]|-0.642 [-1.254, -0.030]|-0.366 [-0.716, -0.017]
Full|LONG|all|carry|-13.852 [-16.513, -10.664]|0.000 [0.000, 0.000]|-13.852 [-16.513, -10.664]|43.674 [39.271, 47.491]|13.005 [7.857, 16.622]|-0.724 [-1.531, 0.030]|-0.990 [-2.027, -0.049]
Validation|Both|all|filtered|-7.394 [-9.456, -6.190]|0.000 [0.000, 0.000]|-7.394 [-9.456, -6.190]|20.970 [19.276, 23.510]|6.303 [3.713, 8.042]|-0.110 [-0.465, 0.197]|-0.078 [-0.318, 0.142]
Validation|Both|all|carry|-2.768 [-5.434, -1.660]|6.913 [6.266, 7.640]|-9.681 [-12.463, -8.527]|20.970 [19.276, 23.510]|10.550 [6.871, 12.446]|0.002 [-0.449, 0.306]|0.003 [-0.481, 0.331]
Validation|LONG|all|filtered|-13.991 [-17.840, -11.966]|0.000 [0.000, 0.000]|-13.991 [-17.840, -11.966]|39.679 [37.104, 42.955]|11.927 [6.542, 15.893]|-0.209 [-0.812, 0.387]|-0.117 [-0.453, 0.218]
Validation|LONG|all|carry|-12.677 [-16.942, -11.070]|0.000 [0.000, 0.000]|-12.677 [-16.942, -11.070]|39.679 [37.104, 42.955]|15.380 [10.305, 18.767]|0.010 [-0.552, 0.441]|0.005 [-0.725, 0.506]

## Long outcomes versus R-085

L means stop, E expiry and S no fill including excluded keys. Saved and forgone sum positive and absolute negative net differences in trade percentage points before nominal weighting. In validation, displaced SMA20 winners cost 524.73 points and former expiries lost a net 45.73, exceeding 479.43 saved on former stops.

Period|Old|New|Triggered|Keys|Wins gained|Lost|Saved|Forgone
---|---|---|---|---|---|---|---|---
Full|E|E|0|83|0|0|0.00|0.00
Full|E|F|1|245|27|5|291.27|634.70
Full|L|F|1|157|139|0|1333.22|0.00
Full|L|L|0|582|0|0|0.00|0.00
Full|L|L|1|4|0|0|0.00|0.00
Full|S|S|0|1054|0|0|0.00|0.00
Full|W|F|1|209|0|2|0.00|1887.97
Full|W|W|0|119|0|0|0.00|0.00
Validation|E|E|0|17|0|0|0.00|0.00
Validation|E|F|1|57|6|3|77.58|123.31
Validation|L|F|1|55|50|0|479.43|0.00
Validation|L|L|0|206|0|0|0.00|0.00
Validation|L|L|1|1|0|0|0.00|0.00
Validation|S|S|0|341|0|0|0.00|0.00
Validation|W|F|1|61|0|1|0.00|524.73
Validation|W|W|0|39|0|0|0.00|0.00

[Changes](changes.csv) also sums next open less trigger close as a percentage of entry. Monthly rows use signal months except trigger_dates, which counts by trigger month.

## Bias and accounting

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10090, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify transitions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-090 directory and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
python3 research/R-090/audit.py research/R-013 research/R-076 research/R-085
(cd research/R-090 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 36 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

```text
af07cea941cf23e5f2dbdab2998a58f9f1024a3240f586f089d788de0d1baf2a  full-ledger.csv
b35f1c7fed4435a0ee6e5ff15b101319e40584383b019388940828b7527f930c  reset-ledger.csv
8cb926bfda1e5f7c81ea0a75e4125ab84c50f84199c9c3911831c8506f0d0772  audit.py
e480abe02abeb83bf5904dee9ea6bdc154489bc9f87f14d640b35246adc47fa1  inputs.sha256
86e541e45016374206b700d353917497f637d98aa21d0e936de0fe93fb36b8e8  intervals.csv
cfa224f2a6c406016c00a8464fdc6a7a913370f24219d4a77efdbfcce0fa0846  local.sha256
ca901f33311392d4629ad2a9fc054e0bb3577cb4fe6ea34ecbf581d34b01ecaf  metrics.csv
29ff5a05193ea98f349b5f216da7731e90440fd50fc14ab90dc5e5ba86cd43a2  changes.csv
687f6477dfcc24f1e10d2a37ef3bd8e070ed6911001967cf6a350778ba2ca116  monthly.csv
39afafcd530ca5683549ab2e7106bd280ce41330303c19f23244e433c83ba172  tables.md
```
