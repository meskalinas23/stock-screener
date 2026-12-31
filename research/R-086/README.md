# R-086 • Normalize daily long ranges by each stock’s prior median

**The ranking failed the assigned tests.** Versus R-085 the long SMA20 hit rate rose 1.644 percentage points full and fell 0.229 in reused validation. Profitable share fell 1.001 and 1.376 points. Neither rate achieved a 2-point gain with positive lower bounds in both periods. Only 83 validation longs entered the selection across 11 months, below the required 100.

Pooled profitable share fell in both periods and pooled target rate fell in validation. Pooled returns were positive and improved versus R-085, but the paired return intervals include zero. Full net per fill and per original key remained below unfiltered R-076. Both validation drawdowns breached the risk limit. The evidence does not support adoption.

## Outcomes

Carry is unfiltered R-076, raw is primary control R-085 and filtered is normalized R-086. Either counts full 5% covers plus fixed SMA20 hits before stops. Rates use fills. Positive means strictly positive after costs.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2650|547|351|1381|371|33.887|20.642|13.245|44.264|0.530|0.379|5.869|7.981
Full|Both|all|raw|3704|2650|547|328|1358|417|33.019|20.642|12.377|44.792|0.386|0.276|5.866|7.944
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1399|0|351|766|282|25.089|0.000|25.089|42.459|1.535|0.876|6.337|8.242
Full|LONG|all|raw|2453|1399|0|328|743|328|23.445|0.000|23.445|43.460|1.263|0.720|6.334|8.205
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|825|195|99|442|89|35.636|23.636|12.000|44.000|0.128|0.091|3.071|3.128
Validation|Both|all|raw|1166|825|195|100|436|94|35.758|23.636|12.121|44.727|0.105|0.074|2.581|2.443
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|436|0|99|268|69|22.706|0.000|22.706|36.697|0.265|0.149|2.760|3.319
Validation|LONG|all|raw|777|436|0|100|262|74|22.936|0.000|22.936|38.073|0.222|0.124|2.194|2.699

## Normalized minus raw in pp with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|raw|0.868 [0.000, 1.900]|0.000 [0.000, 0.000]|0.868 [0.000, 1.900]|-0.528 [-1.110, 0.135]|0.144 [-0.041, 0.354]|0.103 [-0.030, 0.241]
Full|LONG|all|raw|1.644 [0.000, 3.215]|0.000 [0.000, 0.000]|1.644 [0.000, 3.215]|-1.001 [-2.143, 0.266]|0.272 [-0.083, 0.608]|0.155 [-0.049, 0.343]
Validation|Both|all|raw|-0.121 [-1.499, 1.380]|0.000 [0.000, 0.000]|-0.121 [-1.499, 1.380]|-0.727 [-1.816, 0.757]|0.023 [-0.206, 0.271]|0.016 [-0.147, 0.190]
Validation|LONG|all|raw|-0.229 [-2.906, 2.523]|0.000 [0.000, 0.000]|-0.229 [-2.906, 2.523]|-1.376 [-3.472, 1.392]|0.043 [-0.392, 0.498]|0.024 [-0.222, 0.279]

## Long allocation and selection

Period|Metric|R-076|Expected|Raw|Normalized|Allocation vs R-076|Selection vs expected|Change vs raw
---|---|---|---|---|---|---|---|---
Full|target_fill|22.358|21.466|23.445|25.089|-0.892|3.623|1.644
Full|positive_pct|41.820|41.714|43.460|42.459|-0.106|0.745|-1.001
Full|mean_fill|1.345|1.236|1.263|1.535|-0.109|0.299|0.272
Full|mean_eligible|1.344|0.705|0.720|0.876|-0.639|0.171|0.155
Validation|target_fill|21.622|21.494|22.936|22.706|-0.128|1.213|-0.229
Validation|positive_pct|34.620|35.180|38.073|36.697|0.560|1.517|-1.376
Validation|mean_fill|0.003|0.029|0.222|0.265|0.026|0.236|0.043
Validation|mean_eligible|0.003|0.016|0.124|0.149|0.014|0.132|0.024

[Daily counts](daily.csv) distinguish signal counts from fills. Following [R-084](https://github.com/meskalinas23/stock-screener/tree/dfec90b05e338d4c983a1174f77720cd5bf88904/research/R-084), weight each date’s unfiltered target count, profitable count and net sum by retained fills divided by control fills. Zero-fill dates contribute zero. Allocation equals expected minus unfiltered, selection equals normalized minus expected. Realized daily counts matched R-085 exactly, so changes versus raw come entirely from stock selection. These weights are retrospective and never affect eligibility. [Attribution](attribution.csv) covers all periods, singletons and multi-signal dates.

## Long swaps

Period|Group|Fills|SMA20|Stops|Expiry|Profitable %|Net/fill %
---|---|---|---|---|---|---|---
Full|Common|1125|274|597|254|43.556|1.334
Full|Added|274|77|169|28|37.956|2.360
Full|Displaced|274|54|146|74|43.066|0.970
Validation|Common|353|81|211|61|38.244|0.257
Validation|Added|83|18|57|8|30.120|0.298
Validation|Displaced|83|19|51|13|37.349|0.070

The full swaps span 34 months. April 2025 contributed +268.680 summed trade points versus raw. Validation ranged from −46.194 in October to +41.522 in March 2026. All shorts were unchanged, including 10,437 full and 2,868 validation borrow days costing 86.975 and 23.900 summed trade points. In [monthly totals](monthly.csv), after minus raw_net gives the primary difference. The delta column and [exclusions](changes.csv) reference unfiltered R-076.

Pooled validation signal and exit drawdowns worsened 18.98% and 28.04% relative to raw. Full drawdowns and conditional loss tails passed the 10% limit. Lower order p95/p99 losses moved from 6.749/12.513 to 6.796/12.522% full and 6.683/12.710 to 6.683/12.823% validation. Peak slots moved from 115 to 110 and 60 to 60. Same-name overlaps moved from 129 to 136 and 36 to 34. Adverse stop gaps fell from 205 to 203 and 59 to 55. Dual hits stayed at five and zero.

## Selection and exclusion audit

Every long key had all eleven required bars and a positive denominator. Compute each range as (high − low) / close using exact rational representations of stored prices. Divide the completed signal fraction by the exact average of the fifth and sixth sorted fractions from sessions t−10 through t−1. Sort ascending within schedule and signal date, then by ASCII ticker. Keep ceil(n/2), including singletons. No ties. Ranks were fixed before inspecting entry outcomes. Both future skips participated, one retained and one excluded in both rankings. Skips and rejected keys earn zero without replacement. Independent median and pairwise rank checks verified every decision, and both runs matched. The common, in, out and neither subsets describe membership in both, normalized only, raw only and neither ranking. Fill-based differences are undefined when either arm has no fills.

R-013 reports 3,897 full and 2,640 reset gate passes. Subtracting 193 per schedule reconciles exactly to 3,704 and 2,447 keys. Every included key clears the split and end embargoes. In the inherited [R-010 scan](https://github.com/meskalinas23/stock-screener/blob/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010/replay.py), an unresolved same-close trial requires fewer than 20 future bars with no earlier stop or target. This classification uses future information but falls inside the 25-session end exclusion under the recorded contiguous coverage. The split and end rules remove whole date windows. The archive cannot independently recover every rejected candidate or historical eligibility from sparse bars. Original gate, volume, warm-up and same-close occupancy remain inherited. A changed live schedule could admit other stocks and alter ranks. Results are conditional on frozen keys.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. All arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover all arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10086, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify exclusions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-086 directory and [R-085 PR #86](https://github.com/meskalinas23/stock-screener/tree/353d9f8e241c702c6c231c1e2b12a5faed7e04c4/research/R-085) at research/R-085 from immutable head `353d9f8e241c702c6c231c1e2b12a5faed7e04c4` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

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
python3 research/R-086/audit.py research/R-013 research/R-076 research/R-085
(cd research/R-086 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 36 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.
