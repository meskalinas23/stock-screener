# R-033 · Halfway target with a next-session breakeven stop

**The stop reduced the share of losses but more than halved average net return per original opportunity.** Across 3,702 fills, the paired change was −0.221 percentage points (95% interval −0.459 to −0.024). The target rate fell 4.376 points and the realized profitable share fell 5.862 points. Full exit drawdown improved slightly, but both drawdowns breached the 10% relative limit in earlier history and reused validation. No promotion supported.

The rule turned 149 losses flat, but also turned 201 profits flat and 16 profits into losses. Target probability and expectancy declined across the main chronological cohorts. The 954 activations support a descriptive comparison, though only 278 occurred in reused validation. Its return interval includes zero, and trades within the same month may be highly correlated.

## Halfway control → next-session breakeven

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|43.598 → 39.222|48.217 → 42.355|0.426 → 0.205|0.426 → 0.205|5.138 → 5.170|6.338 → 6.167
Full|LONG|2453|2451 → 2451|47.042 → 41.452|51.448 → 44.349|0.950 → 0.597|0.949 → 0.596|5.337 → 5.388|6.854 → 6.447
Full|SHORT|1251|1251 → 1251|36.851 → 34.852|41.886 → 38.449|-0.600 → -0.562|-0.600 → -0.562|8.606 → 8.226|8.738 → 8.358
Earlier|Both|1271|1269 → 1269|41.214 → 38.377|48.069 → 43.105|0.227 → 0.001|0.227 → 0.001|4.315 → 5.128|4.261 → 5.074
Recent|Both|2433|2433 → 2433|44.842 → 39.663|48.294 → 41.965|0.530 → 0.312|0.530 → 0.312|5.138 → 5.170|6.338 → 6.167
Reset|Both|2447|2447 → 2447|44.871 → 39.681|48.263 → 41.929|0.527 → 0.307|0.527 → 0.307|5.138 → 5.170|6.338 → 6.167
Development|Both|1281|1281 → 1281|47.151 → 40.593|50.429 → 42.779|0.987 → 0.633|0.987 → 0.633|5.138 → 5.170|6.338 → 6.167
Validation|Both|1166|1166 → 1166|42.367 → 38.679|45.883 → 40.995|0.023 → -0.052|0.023 → -0.052|2.097 → 2.715|2.742 → 3.067

## next-session breakeven minus halfway control, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Flat Δ|Negative Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---|---|---
Full|Both|49|-4.376 [-6.813, -2.518]|-5.862 [-8.212, -3.987]|9.454 [7.177, 11.928]|-3.593 [-4.464, -2.643]|-0.221 [-0.459, -0.024]|-0.221 [-0.459, -0.024]
Earlier|Both|25|-2.837 [-3.814, -1.778]|-4.965 [-6.587, -3.366]|6.619 [4.486, 8.844]|-1.655 [-2.541, -0.684]|-0.227 [-0.349, -0.103]|-0.226 [-0.349, -0.103]
Recent|Both|25|-5.179 [-8.339, -2.472]|-6.330 [-9.423, -3.762]|10.933 [8.017, 13.895]|-4.603 [-5.703, -3.487]|-0.218 [-0.545, 0.071]|-0.218 [-0.545, 0.071]
Reset|Both|25|-5.190 [-8.328, -2.497]|-6.334 [-9.416, -3.778]|10.870 [7.956, 13.855]|-4.536 [-5.656, -3.384]|-0.220 [-0.545, 0.068]|-0.220 [-0.545, 0.068]
Development|Both|13|-6.557 [-11.411, -1.639]|-7.650 [-12.425, -2.938]|11.788 [6.298, 16.353]|-4.137 [-5.695, -2.430]|-0.353 [-0.859, 0.165]|-0.353 [-0.859, 0.165]
Validation|Both|12|-3.688 [-5.042, -2.419]|-4.889 [-6.046, -3.762]|9.863 [7.912, 11.804]|-4.974 [-6.486, -3.236]|-0.074 [-0.218, 0.078]|-0.074 [-0.218, 0.078]

## Full schedule

Measure | Halfway control | With adjusted stop
---|---:|---:
Targets / initial stops / adjusted stops / expirations |1614 / 1816 / 0 / 272|1452 / 1640 / 411 / 199
Positive / flat / negative |1785 / 0 / 1917|1568 / 350 / 1784
Negative share |51.783%|48.190%
Mean negative return |−5.208%|−5.109%
Negative / flat target exits |0 / 0|0 / 0
95th / 99th percentile loss among losses |6.609% / 12.513%|6.559% / 12.522%
Worst net |−30.238%|−30.238%
Initial / adjusted stop gaps |247 / 0|213 / 61
Dual touches |5|21
Mean sessions held |6.63|6.16
Same-stock overlaps / peak slots |241 / 173|191 / 172

Exit replaced by adjusted stop | Count | Δ per original eligible (pp)
---|---:|---:
Initial stop |176|+0.23202
Target |162|−0.40363
Expiry |73|−0.04941

The rule retained 1,452 target exits at identical prices and dates. It created none. Earlier stops surrendered more on former target hits than they saved on former initial stops.

**Relative drawdown breaches** (signal / exit) were earlier +18.84% / +19.08%, continuous 2023 +18.84% / +19.92%, continuous 2024 shorts +11.33% / +11.48%, 2026 overall +29.47% / +11.83% and 2026 longs +25.59% / +16.35%. The 2026 panels repeat in continuous, reset and validation.

## Trigger and execution

First trigger session | All touches | Survived to activate
---|---:|---:
Total |1834|954
Range reached proposed stop |534|314
Close adverse to proposed stop |27|12
Open strictly beyond trigger |272|85
Initial stop also touched |12|0
Target also touched |865|0
Both existing levels touched |2|0

Flags overlap. A daily range does not establish which level was crossed first. Even the 12 surviving adverse closes received no same-day stop. Next-session activation is a proxy without a guaranteed conservative bound. Of 411 adjusted stops, 350 were flat and 61 lost money on adverse gaps averaging −2.045%. Only regular opening prices apply to such gaps. No extended-hours fills assumed. Neither schedule had any active stop crossing or equaling its target.

## Snapshot reconciliation

Both arms use the same R-013 bars. For each original next-open fill E and original signal SMA20 T, freeze E + 0.5 × (T − E) through exit. The ledger column target is T, halfway is the operative level, old fields are historical R-006 and base fields are the reconstruction. [Drift by panel](drift.csv) compares all 42 historical panels. Keys, opening dates, fill eligibility, halfway formula, exit statuses and exit dates reconciled on both schedules.

Schedule | Changed entry prices | Changed half targets | Net differences above 1e−9 pp | Largest absolute difference (pp)
---|---:|---:|---:|---:
Full |1257|2032|1201|0.00005571
Reset |700|1263|708|0.00004032

Reconstructed mean net per fill differed by +0.000000085 pp full and +0.000000117 pp reset. Historical price revisions therefore have little impact on this comparison.

## Offline reproduction

Branch baseline [R-006](https://github.com/meskalinas23/stock-screener/tree/6bf42c6f715408e74619a710cb9066c7f2950f4e/research/R-006) at `6bf42c6f715408e74619a710cb9066c7f2950f4e` supplies [historical inputs](historical.sha256). Its directory is inherited unchanged and may appear in the comparison against main. Only research/R-033 was added. Original frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. Stop definition [R-031](https://github.com/meskalinas23/stock-screener/pull/32) at `898f105314be34ffed9e82139999bb9836be12f8`. With this PR checked out, supply research/R-013 from `a5fb9f818bfdde91d6137008bd3b856b6383fc91` and run from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-033/audit.py research/R-013 research/R-006
(cd research/R-033 && sha256sum -c outputs.sha256)
```

[R-013 input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled. Independent first-crossing checks reproduced test exits. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- At next open E with sign s (+1 long, −1 short), initial stop is E × (1 − 0.05s). The entry session counts as day one. Compare the favorable high or low to exact E × (1 + 0.05s) using rational binary64 inputs. Independently check gross return against 1/20. No floating classification differences. Ledger boundary is the signed margin on first touch or best margin through exit if untouched. Only a surviving first touch permanently changes the stop to E × (1 + 0.001s) from the next session.
- Check active stop first, including dual touches and favorable opening gaps, then the fixed halfway target at its level, then day 20 close. Deduct 0.10 percentage points round trip. No re-entry. Check candidate exits independently against the first adjusted-stop crossing through the halfway control exit. [Ledgers and tables](tables.md) summarize both arms. The full and reset CSV ledgers contain session dates, prices, flags and outcomes.
- [Metrics](metrics.csv), [changes](changes.csv), [trigger counts](distribution.csv), [first-touch days](timing.csv), [migrations](migrations.csv) and [paired intervals](intervals.csv). W/L/E denote target, any stop and expiry. Detail separates initial L from adjusted B. P/F/N denote net above +1e−9 pp, within ±1e−9 pp or below −1e−9 pp. Migration pairs read halfway control then test. S denotes a skipped open. The three migration classifications describe the same trades. Loss quantiles index sorted magnitudes at floor(p × (n−1)). Overlaps include entries on an earlier same-stock exit day within each schedule. Peak slots include both endpoints. Booked drawdown records net on signal or exit at fixed 1% initial nominal per fill without compounding or marking open positions. Peak exposure exceeds capital, so these are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10033. Correlation across months, overlapping schedules, repeated comparisons on reused history, current-member survivorship, adjusted revisions and inherited gates limit inference. Ideal auction and immediate stop placement, fixed-level liquidity, unavailable intraday and extended-hours paths and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
