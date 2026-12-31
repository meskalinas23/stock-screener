# R-081 • Require positive prior ten-session returns for longs

**The filter failed the assigned tests.** Long SMA20-before-stop rates fell 11.832 percentage points in the full sample and 11.944 points in reused validation. Profitable share fell 4.100 and 15.265 points. Each measure required a 2-point increase in both samples. Only 31 of 777 validation longs survived across 11 months, below the minimum of 100. Three hit the target and six were profitable. Average net per retained validation long was −2.907%.

Pooled target and profitable rates rose in both periods as the mix shifted toward shorts. Unchanged shorts accounted for 389 of 420 filtered validation fills. Pooled net per fill and per original key fell below control and were negative in both periods. The smaller drawdowns came with far fewer positions. No evidence for adoption.

## Outcomes

Carry denotes R-076. Filtered retains longs only when the stock close at t−1 is strictly above its close at t−11. Either counts full 5% covers plus fixed SMA20 hits before stops. Rates use fills. Positive means strictly positive after costs.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|1365|547|12|676|130|40.952|40.073|0.879|45.568|-0.587|-0.216|8.543|8.541
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|114|0|12|61|41|10.526|0.000|10.526|37.719|-0.504|-0.023|1.490|1.442
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|420|195|3|198|24|47.143|46.429|0.714|49.762|-0.238|-0.086|1.388|1.477
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|31|0|3|24|4|9.677|0.000|9.677|19.355|-2.907|-0.116|1.013|0.923

## Filtered minus carry in pp with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|11.374 [7.280, 15.917]|25.297 [20.343, 30.255]|-13.924 [-17.553, -10.373]|2.240 [-3.619, 7.528]|-1.277 [-2.371, -0.378]|-0.906 [-1.901, -0.116]
Full|LONG|all|carry|-11.832 [-18.831, -3.940]|0.000 [0.000, 0.000]|-11.832 [-18.831, -3.940]|-4.100 [-15.008, 6.844]|-1.849 [-3.585, -0.044]|-1.368 [-2.783, -0.179]
Validation|Both|all|carry|16.011 [11.747, 18.755]|29.705 [26.932, 33.928]|-13.694 [-17.667, -12.426]|9.282 [2.462, 12.452]|-0.232 [-1.080, 0.228]|-0.079 [-0.796, 0.350]
Validation|LONG|all|carry|-11.944 [-26.164, -3.567]|0.000 [0.000, 0.000]|-11.944 [-26.164, -3.567]|-15.265 [-33.040, -8.348]|-2.910 [-5.480, -1.703]|-0.119 [-1.234, 0.526]

## Removed long trades

Period|Retained longs|Active months|Removed fills|Lost fills/month|Removed SMA / stop / expiry|Removed profitable|Removed net sum pp|Short borrow days both arms|Debit both arms pp
---|---|---|---|---|---|---|---|---|---
Full|114|40|2337|47.69|536 / 1289 / 512|982|3354.683|10437|86.975
Validation|31|11|746|62.17|165 / 467 / 114|263|92.225|2868|23.900

No short covers were removed or borrow saved. Up to 13 full and seven validation longs remained in one signal month. April 2025 contributed −2547.656 pp of the full change, compared with +809.893 pp in March 2025. Validation ranged from −143.348 pp in July to +217.418 pp in October 2026. These are summed trade percentage points before nominal sizing.

Both pooled booked drawdowns and loss tails met the 10% relative deterioration limit. Conditional loss p95/p99 using lower order statistics moved from 6.729/12.522 to 6.300/10.909% full and 6.508/12.823 to 6.109/10.741% validation. Peak slots moved from 211 to 62 and 81 to 41. Same-name overlaps fell from 262 to 45 and 67 to 11. Adverse stop gaps fell from 281 to 92 and 88 to 23. Dual hits stayed at five and zero.

## Protocol and limits

All 2,453 full and 1,765 reset long keys (777 in reused validation) had both required closes on the frozen regular-session calendar. One full and zero reset ties occurred. Equality fails the filter. Neither the signal-day return nor entry price informs selection. No tuning or short filters. Both original full-schedule skips failed the mask and remain zero-return skips, giving 2,339 excluded keys and 2,337 removed fills. Each rejected key earns zero with no replacement or re-entry. Every control fill was replayed and matched. A separate date-based check against the archived bars confirmed every inclusion and exclusion, all short returns, exit dates and debits, and pooled exit drawdowns.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. Both arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover both arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10081, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify exclusions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-081 directory and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-075/audit.py research/R-013 research/R-071
(cd research/R-075 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-076/audit.py research/R-013 research/R-075
(cd research/R-076 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-081/audit.py research/R-013 research/R-076
(cd research/R-081 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.
