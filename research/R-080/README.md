# R-080 • Exclude shorts opening above the previous high on the signal day

**The filter failed the assigned tests.** Short target rates fell 1.268 percentage points over the full sample and 1.614 points in reused validation. Profitable share fell 1.182 and 1.195 points. Each measure required a 2-point increase in both samples. All four short intervals include zero. The filter retained 202 of 389 validation shorts across 11 months, clearing the sample requirement.

Pooled target rates and profitable share fell in both periods. Full pooled expectancy improved because the excluded shorts lost money in aggregate. Retained shorts lost more per fill. In validation the excluded trades were profitable in aggregate, and pooled net fell below control and remained negative on both denominators. The evidence does not support adoption.

## Outcomes

Carry denotes R-076. Filtered skips a short if the regular open on signal day t strictly exceeds the same stock’s high on session t−1. Either counts full 5% covers plus fixed SMA20 hits before stops. Rates use fills. Positive means strictly positive after costs.

Period|Side|Group|Arm|Keys|Fills|5% exits|SMA20|Stops|Expiry|Either %|Cover %|SMA20 %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|3704|3702|547|548|1965|642|29.579|14.776|14.803|43.328|0.690|0.689|11.643|15.942
Full|Both|all|filtered|3704|3094|273|548|1679|594|26.535|8.824|17.712|42.502|0.913|0.763|11.640|15.855
Full|SHORT|all|carry|1251|1251|547|0|615|89|43.725|43.725|0.000|46.283|-0.595|-0.595|8.678|8.719
Full|SHORT|all|filtered|1251|643|273|0|329|41|42.457|42.457|0.000|45.101|-0.733|-0.377|4.989|4.976
Validation|Both|all|carry|1166|1166|195|168|665|138|31.132|16.724|14.408|40.480|-0.007|-0.007|3.961|3.909
Validation|Both|all|filtered|1166|979|98|168|583|130|27.171|10.010|17.160|37.998|-0.037|-0.031|3.968|4.060
Validation|SHORT|all|carry|389|389|195|0|174|20|50.129|50.129|0.000|52.185|-0.026|-0.026|1.239|1.329
Validation|SHORT|all|filtered|389|202|98|0|92|12|48.515|48.515|0.000|50.990|-0.191|-0.099|0.846|0.793

## Filtered minus carry in pp with paired 95% intervals

Period|Side|Group|Versus|Either Δ|Cover Δ|SMA20 Δ|Positive Δ|Net/fill Δ|Net/key Δ
---|---|---|---|---|---|---|---|---|---
Full|Both|all|carry|-3.043 [-4.085, -1.954]|-5.952 [-7.210, -4.348]|2.909 [2.093, 3.606]|-0.826 [-1.782, 0.559]|0.224 [0.048, 0.436]|0.074 [0.003, 0.149]
Full|SHORT|all|carry|-1.268 [-3.015, 1.469]|-1.268 [-3.015, 1.469]|0.000 [0.000, 0.000]|-1.182 [-3.260, 2.348]|-0.138 [-0.366, 0.202]|0.218 [0.009, 0.418]
Validation|Both|all|carry|-3.961 [-5.232, -2.305]|-6.714 [-8.526, -4.494]|2.752 [2.148, 3.528]|-2.482 [-4.115, -0.585]|-0.030 [-0.169, 0.123]|-0.024 [-0.153, 0.070]
Validation|SHORT|all|carry|-1.614 [-4.533, 1.938]|-1.614 [-4.533, 1.938]|0.000 [0.000, 0.000]|-1.195 [-4.806, 3.249]|-0.165 [-0.546, 0.293]|-0.073 [-0.441, 0.247]

## Removed short trades

Period|Retained shorts|Active months|Excluded|Lost fills/month|Excluded cover / SMA / stop / expiry|Excluded profitable|Excluded net sum pp|Borrow days before → after|Debit saved pp
---|---|---|---|---|---|---|---|---|---
Full|643|46|608|12.41|274 / 0 / 286 / 48|289|−272.742|10437 → 4882|46.292
Validation|202|11|187|15.58|97 / 0 / 82 / 8|100|28.552|2868 → 1519|11.242

Excluded net already includes borrow. Removing those trades changes summed returns by the opposite amount. Up to 55 full and 31 validation shorts remained in one signal month. January 2023 contributed +119.283 pp of the full change. Validation ranged from −32.925 pp in June to +31.558 pp in April 2026. These sums precede nominal sizing.

Both pooled booked drawdowns and loss tails met the 10% relative deterioration limit. Conditional loss p95/p99 using lower order statistics moved from 6.729/12.522 to 6.865/12.710% full and 6.508/12.823 to 6.749/12.710% validation. Peak slots moved from 211 to 211 and 81 to 71. Same-name overlaps fell from 262 to 238 and 67 to 60. Adverse stop gaps fell from 281 to 244 and 88 to 81. Dual hits moved from five to three and zero to zero.

## Protocol and limits

All 1,251 full and 682 reset short signals (389 in reused validation) had both required bars on the frozen calendar. Two full and zero reset opens equaled the prior high. Equality retained both trades. The entry open at t+1 plays no role in selection. No wick rule, ten-day filter or tuning. The two original full-schedule skips remain skips. Excluded shorts receive zero per original key, with no replacement or re-entry. Every control fill was replayed and matched. A separate date-based check against the archived bars confirmed every inclusion and exclusion. All longs and retained outcomes were preserved.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. Both arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover both arms for all six panels, sides and subsets. Retained includes original skips. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

[Intervals](intervals.csv) use 12,000 paired noncircular 63-session moving-block draws per panel, seed 10080, common signal cohorts including empty sessions and a truncated final block. Each draw uses separate arm fill denominators and a common key count. All intact and retained draws were defined. Excluded samples have no filtered fills, so all 12,000 fill-based differences are undefined. Excluded LONG also has no keys. [Changes](changes.csv) and [monthly contributions](monthly.csv) quantify exclusions and concentration. Clustered signals, overlapping paths, few independent blocks, reused validation and repeated experiments limit inference. Historical membership and delistings are not reconstructed. Daily bars cannot verify intraday ordering, auction fills, slippage, locates, recalls or actual borrow rates. No new data, regime test, parameter search or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-080 directory and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-075/audit.py research/R-013 research/R-071
(cd research/R-075 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-076/audit.py research/R-013 research/R-075
(cd research/R-076 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-080/audit.py research/R-013 research/R-076
(cd research/R-080 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.
