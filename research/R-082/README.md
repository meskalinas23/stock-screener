# R-082 • Require long signals to close at or above the previous low

**The filter failed the assigned tests.** Long SMA20-before-stop rates fell 0.580 percentage points in the full sample and 0.918 points in reused validation. Profitable share fell 4.320 and 2.198 points. Each measure required a 2-point increase in both samples. The filter retained 256 of 777 validation longs across 11 months, clearing the 100-trade and six-month requirements. Both validation rate intervals for longs include zero.

Pooled target rates rose in both samples as the mix shifted toward shorts. Pooled profitable share fell in the full sample and rose in validation, where unchanged shorts accounted for 389 of 645 remaining fills. Full pooled net per fill and per original key fell sharply. Validation pooled net per fill declined and net per original key improved slightly, both remaining negative. Smaller drawdowns came with fewer positions. No evidence for adoption.

## Outcomes

Carry denotes R-076. Filtered retains longs when the stock close on signal day t equals or exceeds its low on regular session t−1. Either counts full 5% covers plus fixed SMA20 hits before stops. Rates use fills. Positive means strictly positive after costs.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|2027|547|169|1079|232|35.323|26.986|8.337|42.921|0.011|0.006|8.773|8.772
Full|LONG|all|carry|2453|2451|0|548|1350|553|22.358|0.000|22.358|41.820|1.345|1.344|12.111|16.337
Full|LONG|all|filtered|2453|776|0|169|464|143|21.778|0.000|21.778|37.500|0.987|0.312|6.650|6.966
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|645|195|53|340|57|38.450|30.233|8.217|44.341|-0.009|-0.005|2.636|2.312
Validation|LONG|all|carry|777|777|0|168|491|118|21.622|0.000|21.622|34.620|0.003|0.003|3.532|4.129
Validation|LONG|all|filtered|777|256|0|53|166|37|20.703|0.000|20.703|32.422|0.017|0.005|2.400|2.350

## Filtered minus carry in pp with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|5.745 [3.680, 7.960]|12.210 [9.847, 14.635]|-6.465 [-8.223, -4.772]|-0.407 [-3.285, 1.789]|-0.679 [-1.153, -0.261]|-0.683 [-1.356, -0.139]
Full|LONG|all|carry|-0.580 [-4.248, 2.139]|0.000 [0.000, 0.000]|-0.580 [-4.248, 2.139]|-4.320 [-9.399, -0.870]|-0.358 [-1.077, 0.313]|-1.032 [-1.977, -0.217]
Validation|Both|all|carry|7.318 [5.101, 8.557]|13.509 [11.792, 16.278]|-6.191 [-10.164, -3.805]|3.861 [0.775, 5.231]|-0.002 [-0.548, 0.270]|0.002 [-0.593, 0.191]
Validation|LONG|all|carry|-0.918 [-7.823, 3.910]|0.000 [0.000, 0.000]|-0.918 [-7.823, 3.910]|-2.198 [-12.089, 4.768]|0.014 [-1.437, 1.066]|0.003 [-0.898, 0.282]

## Removed long trades

Period|Retained longs|Active months|Removed fills|Lost fills/month|Removed SMA / stop / expiry|Removed profitable|Removed net sum pp|Short borrow days both arms|Debit both arms pp
---|---|---|---|---|---|---|---|---|---
Full|776|44|1675|34.18|379 / 886 / 410|734|2531.088|10437|86.975
Validation|256|11|521|43.42|115 / 325 / 81|186|−2.159|2868|23.900

No short covers were removed or borrow saved. Up to 155 full and 56 validation longs remained in one signal month. April 2025 contributed −1686.139 pp of the full change, compared with +433.238 pp in March 2025. Validation ranged from −138.715 pp in July to +108.292 pp in October 2026. These are summed trade percentage points before nominal sizing.

Both pooled booked drawdowns and loss tails met the 10% relative deterioration limit. Conditional loss p95/p99 using lower order statistics moved from 6.729/12.522 to 6.551/11.761% full and 6.508/12.823 to 6.865/12.961% validation. Peak slots moved from 211 to 90 and 81 to 54. Same-name overlaps fell from 262 to 90 and 67 to 18. Adverse stop gaps fell from 281 to 150 and 88 to 46. Dual hits stayed at five and zero.

## Protocol and limits

All 2,453 full and 1,765 reset long keys (777 in reused validation) had both required prices on the frozen regular-session calendar. Equality qualifies. Neither schedule contained ties. Selection uses no intraday breach condition, momentum rule or next-open information. No tuning or short filters. The two original full-schedule skips remain skips, one in each mask subset. The 1,676 excluded full keys therefore removed 1,675 fills. Each rejected key earns zero with no replacement or re-entry. Every control fill was replayed and matched. A separate date-based check against the archived bars confirmed every inclusion and exclusion, all short returns, exit dates and debits, and pooled exit drawdowns.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. Both arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover both arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10082, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded SHORT also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify exclusions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-082 directory and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-075/audit.py research/R-013 research/R-071
(cd research/R-075 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-076/audit.py research/R-013 research/R-075
(cd research/R-076 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-082/audit.py research/R-013 research/R-076
(cd research/R-082 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.
