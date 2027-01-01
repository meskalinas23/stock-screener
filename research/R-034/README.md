# R-034 · Delaying the breakeven trigger from +5% to +7%

**The later trigger recovered some profits but breached both drawdown limits.** On 3,702 matched fills, +7% restored 68 target hits and raised net return per original opportunity by 0.131 percentage points versus +5%. The 95% paired interval for that return change spans zero (−0.058 to +0.309). Loss frequency rose 4.862 points. Signal and exit drawdown rose 23.20% and 15.87% relatively, above the 10% guard.

The original unadjusted stop still had the highest target rate and net expectancy. Relative to that reference, +7% lost 59 targets (−1.594 points, interval −2.300 to −0.885) and 0.127 points of net per opportunity (−0.517 to +0.205). No promotion supported. This comparison cannot identify an optimal threshold.

## Full continuous schedule

Measure | No adjustment | +5% | +7%
---|---:|---:|---:
Targets / initial stops / adjusted stops / expiries |711 / 2118 / 0 / 873|584 / 1651 / 924 / 543|652 / 1857 / 498 / 695
Target hit rate |19.206%|15.775%|17.612%
Positive / flat / negative |1412 / 0 / 2290|1044 / 772 / 1886|1220 / 416 / 2066
Negative share |61.858%|50.945%|55.808%
Average loss |−5.138%|−4.984%|−5.060%
95th / 99th percentile loss among losses |6.749% / 12.522%|6.584% / 12.710%|6.559% / 12.522%
Worst net |−30.238%|−30.238%|−30.238%
Net per original eligible |0.521%|0.263%|0.394%
Signal / exit drawdown |11.288% / 15.350%|7.461% / 11.260%|9.192% / 13.047%
Mean sessions held |10.13|8.60|9.42
Same-stock overlaps / peak slots |275 / 211|219 / 194|243 / 196

## +5% → +7%

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|15.775 → 17.612|28.201 → 32.955|0.263 → 0.395|0.263 → 0.394|7.461 → 9.192|11.260 → 13.047
Full|LONG|2453|2451 → 2451|18.401 → 20.481|30.763 → 35.985|0.880 → 1.123|0.879 → 1.122|8.156 → 9.975|11.933 → 13.845
Full|SHORT|1251|1251 → 1251|10.631 → 11.990|23.181 → 27.018|-0.944 → -1.033|-0.944 → -1.033|12.203 → 13.536|12.324 → 13.944
Earlier|Both|1271|1269 → 1269|14.027 → 15.051|31.442 → 35.461|0.050 → 0.211|0.050 → 0.211|7.189 → 6.760|6.836 → 6.405
Recent|Both|2433|2433 → 2433|16.687 → 18.948|26.510 → 31.648|0.375 → 0.490|0.375 → 0.490|7.461 → 9.192|11.260 → 13.047
Reset|Both|2447|2447 → 2447|16.633 → 18.880|26.400 → 31.671|0.363 → 0.484|0.363 → 0.484|7.461 → 9.192|11.260 → 13.047
Development|Both|1281|1281 → 1281|17.408 → 19.438|28.337 → 33.255|0.923 → 1.035|0.923 → 1.035|7.461 → 9.192|11.260 → 13.047
Validation|Both|1166|1166 → 1166|15.780 → 18.268|24.271 → 29.931|-0.252 → -0.122|-0.252 → -0.122|3.778 → 3.802|4.093 → 4.218

## Paired changes, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Flat Δ|Negative Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---|---|---
Full|Both|49|1.837 [1.242, 2.441]|4.754 [3.572, 5.820]|-9.616 [-10.632, -8.386]|4.862 [3.739, 6.105]|0.131 [-0.058, 0.309]|0.131 [-0.058, 0.309]
Earlier|Both|25|1.024 [0.446, 1.572]|4.019 [2.630, 5.398]|-7.329 [-8.878, -5.724]|3.310 [2.356, 4.200]|0.160 [-0.030, 0.352]|0.160 [-0.030, 0.351]
Recent|Both|25|2.261 [1.484, 3.020]|5.138 [3.565, 6.540]|-10.810 [-11.922, -9.476]|5.672 [4.103, 7.488]|0.116 [-0.157, 0.369]|0.116 [-0.157, 0.369]
Reset|Both|25|2.248 [1.474, 3.005]|5.272 [3.654, 6.729]|-10.870 [-11.974, -9.564]|5.599 [3.996, 7.430]|0.121 [-0.153, 0.372]|0.121 [-0.153, 0.372]
Development|Both|13|2.030 [0.597, 3.289]|4.918 [1.958, 7.384]|-10.929 [-12.357, -8.657]|6.011 [3.628, 9.143]|0.112 [-0.403, 0.513]|0.112 [-0.403, 0.513]
Validation|Both|12|2.487 [2.009, 2.974]|5.660 [4.569, 6.846]|-10.806 [-12.563, -9.145]|5.146 [3.287, 6.873]|0.131 [-0.020, 0.278]|0.131 [-0.020, 0.278]

## Protection surrendered

All 584 +5% targets survived at +7%. Every +7% hit was an original hit on the same date. Of the 772 flat +5% results, 415 stayed flat, 157 became profitable and 200 lost money. Among +5% losses, 19 turned profitable and one became flat. No profitable +5% trade was lost. Compared with no adjustment, +7% turned 241 losses flat but converted 175 profits to flat and 17 to losses.

Outcome at +7% after a +5% adjusted stop | Count | Δ per original eligible (pp)
---|---:|---:
Target |68|+0.26195
Expiry |152|+0.13813
Initial stop |206|−0.26590
Adjusted stop |498|−0.00321

Target, profitable share and net estimates improved versus +5% across all main cohorts, but validation still averaged −0.122%. The 1,389 activations include 420 in reused validation. There are enough events to describe the tradeoff, though clustering, 12 validation months and repeated tests limit precision.

**Risk breaches.** Against +5%, both proxies worsened over 10% for combined, long and short panels in full, recent, reset, development and both 2025 series. Validation and both 2026 short panels also breached both limits. The largest increases were 24.75% signal booking in development and 2025 shorts and 27.07% exit booking in 2026 shorts. Against no adjustment, the earlier combined signal proxy rose 10.34% and continuous 2024 combined exit proxy rose 14.07%. See [primary changes](changes.csv) and [safety changes](safety-changes.csv) for every panel.

## Timing and gaps

First trigger session | +5% all / survived | +7% all / survived
---|---:|---:
Touched |1900 / 1808|1516 / 1389
Range reached proposed stop |537 / 507|299 / 273
Close adverse to proposed stop |27 / 21|11 / 8
Open strictly beyond trigger |287 / 243|219 / 164
Initial stop also touched |12 / 0|8 / 0
Target also touched |68 / 0|108 / 0
Both existing levels touched |0 / 0|0 / 0

Flags overlap. No active adjusted stop crossed or equaled the target. Daily bars cannot order a trigger and reversal. Even adverse closes among survivors received no same-day stop. Next-session activation is a proxy without a guaranteed conservative bound. At +7%, 82 of 498 adjusted stops gapped through the level and lost 2.628% on average, versus 152 of 924 losing 2.306% at +5%. All other adjusted stops were flat. Only regular opening prices apply to gaps. No extended-hours execution assumed.

## Offline reproduction

Assigned baseline [R-031](https://github.com/meskalinas23/stock-screener/tree/898f105314be34ffed9e82139999bb9836be12f8/research/R-031) at `898f105314be34ffed9e82139999bb9836be12f8` supplies [control inputs](controls.sha256). Its directory is inherited unchanged and may appear in the comparison against main. Only research/R-034 was added. Original comparison `21d99432958f836a54cce92f23eb98af24da1427`. Supply research/R-013 from `a5fb9f818bfdde91d6137008bd3b856b6383fc91` alongside this PR checkout. Run from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-034/audit.py research/R-013 research/R-031
(cd research/R-034 && sha256sum -c outputs.sha256)
```

[R-013 input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled. Independent first-crossing checks reproduced test exits. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- At next open E with sign s (+1 long, −1 short), initial stop is E × (1 − 0.05s). The entry session counts as day one. Compare the favorable high or low to exact E × (1 + s × p), p = 0.05 or 0.07, using rational binary64 inputs. Independently check gross return against the exact decimal p. No floating classification differences. Ledger boundary is the signed margin on first touch or best margin through exit if untouched. Only a surviving first touch permanently changes the stop to E × (1 + 0.001s) from the next session.
- Check active stop first, including dual touches and favorable opening gaps, then fixed original signal SMA20 at its level, then day 20 close. Deduct 0.10 percentage points round trip. No re-entry. Check candidate exits independently against the first adjusted-stop crossing through the original exit. [Ledgers and tables](tables.md) summarize both arms. The full and reset CSV ledgers contain session dates, prices, flags and outcomes.
- [Metrics](metrics.csv), [changes](changes.csv), [trigger counts](distribution.csv), [first-touch days](timing.csv), [migrations](migrations.csv) and [paired intervals](intervals.csv). W/L/E denote target, any stop and expiry. Detail separates initial L from adjusted B. P/F/N denote net above +1e−9 pp, within ±1e−9 pp or below −1e−9 pp. Migration pairs read comparator then candidate. S denotes a skipped open. The three migration classifications describe the same trades. Loss quantiles index sorted magnitudes at floor(p × (n−1)). Overlaps include entries on an earlier same-stock exit day within each schedule. Peak slots include both endpoints. Booked drawdown records net on signal or exit at fixed 1% initial nominal per fill without compounding or marking open positions. Peak exposure exceeds capital, so these are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10034. Correlation across months, overlapping schedules, repeated comparisons on reused history, current-member survivorship, adjusted revisions and inherited gates limit inference. Ideal auction and immediate stop placement, fixed-level liquidity, unavailable intraday and extended-hours paths and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.

## Evidence guide

The [primary panels](tables.md), [metrics](metrics.csv), [timing](timing.csv), [trigger counts](distribution.csv), [migrations](migrations.csv) and [intervals](intervals.csv) use +5% as base and +7% as test. The [safety panels](safety-tables.md) and safety-prefixed files compare +7% with no adjustment. The five-prefixed files reproduce the +5% rule and [original control metrics](five-metrics.csv) before +7% evaluation. All archived ledger fields and the metrics file matched. Timing files describe their candidate. Ledger base fields are unadjusted, five and seven fields describe each threshold versus unadjusted, and seven_minus_five is the primary net difference.

[full-0.csv](full-0.csv) · [full-1.csv](full-1.csv) · [full-2.csv](full-2.csv) · [full-3.csv](full-3.csv) · [full-4.csv](full-4.csv)

[reset-0.csv](reset-0.csv) · [reset-1.csv](reset-1.csv) · [reset-2.csv](reset-2.csv)
