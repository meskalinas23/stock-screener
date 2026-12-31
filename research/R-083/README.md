# R-083 • Limit long signal ranges to 5% of the close

**The filter failed the assigned tests.** Long SMA20-before-stop rates improved by 0.043 percentage points in the full sample and 0.898 points in reused validation. Both missed the 2-point requirement. Long profitable share fell 0.243 points full and gained 3.181 points in validation. Only the latter cleared 2 points. The filter retained 373 of 777 validation longs across 11 months, clearing the sample requirement.

Pooled target and profitable rates rose in both periods as the mix shifted toward shorts. Both pooled net measures stayed positive after filtering, but full net per fill fell from 0.690% to 0.033% and net per original key from 0.689% to 0.021%. Reused validation improved on both measures, with paired intervals spanning zero. Smaller drawdowns came with fewer positions. The results do not support adoption.

## Outcomes

Carry denotes R-076. Filtered retains longs when the completed signal high minus low is at most 5% of that session’s close. Either counts full 5% covers plus fixed SMA20 hits before stops. Rates use fills. Positive means strictly positive after costs.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2367|547|250|1221|349|33.671|23.109|10.562|44.064|0.033|0.021|6.396|6.575
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|1116|0|250|606|260|22.401|0.000|22.401|41.577|0.736|0.335|6.864|6.863
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|762|195|84|395|88|36.614|25.591|11.024|45.144|0.099|0.065|2.522|2.212
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|373|0|84|221|68|22.520|0.000|22.520|37.802|0.229|0.110|2.349|2.289

## Filtered minus carry in pp with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|4.093 [2.151, 5.520]|8.334 [6.270, 10.096]|-4.241 [-7.310, -1.515]|0.736 [-2.633, 3.124]|-0.657 [-1.570, -0.006]|-0.668 [-1.550, -0.007]
Full|LONG|all|carry|0.043 [-3.546, 3.351]|0.000 [0.000, 0.000]|0.043 [-3.546, 3.351]|-0.243 [-5.655, 3.654]|-0.609 [-1.826, 0.361]|-1.009 [-2.203, -0.011]
Validation|Both|all|carry|5.482 [2.975, 6.443]|8.867 [6.473, 11.234]|-3.385 [-6.175, -1.386]|4.664 [2.414, 5.896]|0.106 [-0.278, 0.257]|0.071 [-0.402, 0.249]
Validation|LONG|all|carry|0.898 [-3.202, 3.640]|0.000 [0.000, 0.000]|0.898 [-3.202, 3.640]|3.181 [0.498, 5.137]|0.226 [-0.499, 0.655]|0.107 [-0.606, 0.377]

## Removed long trades

Period|Retained longs|Active months|Removed fills|Lost fills/month|Removed SMA / stop / expiry|Removed profitable|Removed net sum pp|Short borrow days both arms|Debit both arms pp
---|---|---|---|---|---|---|---|---|---
Full|1116|47|1335|27.24|298 / 744 / 293|561|2475.646|10437|86.975
Validation|373|11|404|33.67|84 / 270 / 50|128|−83.244|2868|23.900

No short covers were removed or borrow saved. Up to 132 full and 78 validation longs remained in one signal month. April 2025 contributed −2225.401 pp of the full change, about 90% of the overall decline in summed returns. March 2025 contributed +317.025 pp. Validation ranged from −89.740 pp in July to +86.431 pp in November 2026. These are summed trade percentage points before nominal sizing.

Both pooled booked drawdowns and loss tails met the 10% relative deterioration limit. Conditional loss p95/p99 using lower order statistics moved from 6.729/12.522 to 6.796/11.607% full and 6.508/12.823 to 6.408/12.522% validation. Peak slots moved from 211 to 92 and 81 to 51. Same-name overlaps fell from 262 to 88 and 67 to 27. Adverse stop gaps fell from 281 to 187 and 88 to 51. Dual hits stayed at five and zero.

## Protocol and limits

All 2,453 full and 1,765 reset long keys (777 in reused validation) had valid signal highs, lows and closes. Exact rational arithmetic on stored prices tested 20 × (high − low) ≤ close. Equality qualifies. Neither schedule contained ties. Selection uses no prior low, overnight gap, entry price or threshold search. Both original full-schedule skips passed the range rule and remain skips. Each rejected key earns zero with no replacement or re-entry. Every control fill was replayed and matched. A separate date-based check using range divided by close confirmed every inclusion and exclusion. Checks also verified short returns, exit dates and debits, and pooled exit drawdowns.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. Both arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover both arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10083, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify exclusions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-083 directory and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-075/audit.py research/R-013 research/R-071
(cd research/R-075 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-076/audit.py research/R-013 research/R-075
(cd research/R-076 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-083/audit.py research/R-013 research/R-076
(cd research/R-083 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.
