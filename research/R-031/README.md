# R-031 · Cost-adjusted breakeven after a 5% favorable move

**The stop reduced losses and full-period drawdown, but cut average net return per opportunity from 0.521% to 0.263%.** The paired change was −0.258 percentage points (95% interval −0.809 to +0.249). Fewer trades lost money, yet the profitable share fell 9.941 points. Target hits fell 3.431 points. No promotion supported.

Of 3,702 fills, 439 former losses became flat. Of the original profitable trades, 333 became flat and 35 became losses. The benefit from avoiding initial stops did not cover the cost of exiting future winners and expirations early. No new target hits were possible or observed. Target rate and net per opportunity fell in every main chronological cohort, including reused 2026 validation. The sample covers 1,808 activations, but correlated exposures and only 12 validation months limit precision.

## Original stop → next-session breakeven

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 15.775|38.142 → 28.201|0.521 → 0.263|0.521 → 0.263|11.288 → 7.461|15.350 → 11.260
Full|LONG|2453|2451 → 2451|22.358 → 18.401|41.820 → 30.763|1.345 → 0.880|1.344 → 0.879|12.111 → 8.156|16.337 → 11.933
Full|SHORT|1251|1251 → 1251|13.030 → 10.631|30.935 → 23.181|-1.093 → -0.944|-1.093 → -0.944|14.404 → 12.203|14.822 → 12.324
Earlier|Both|1271|1269 → 1269|16.076 → 14.027|39.953 → 31.442|0.297 → 0.050|0.296 → 0.050|6.126 → 7.189|6.048 → 6.836
Recent|Both|2433|2433 → 2433|20.838 → 16.687|37.197 → 26.510|0.638 → 0.375|0.638 → 0.375|11.288 → 7.461|15.350 → 11.260
Reset|Both|2447|2447 → 2447|20.760 → 16.633|37.229 → 26.400|0.631 → 0.363|0.631 → 0.363|11.288 → 7.461|15.350 → 11.260
Development|Both|1281|1281 → 1281|21.155 → 17.408|39.500 → 28.337|1.326 → 0.923|1.326 → 0.923|11.288 → 7.461|15.350 → 11.260
Validation|Both|1166|1166 → 1166|20.326 → 15.780|34.734 → 24.271|-0.133 → -0.252|-0.133 → -0.252|4.928 → 3.778|4.624 → 4.093

## next-session breakeven minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Flat Δ|Negative Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---|---|---
Full|Both|49|-3.431 [-4.686, -2.214]|-9.941 [-12.722, -7.410]|20.854 [18.099, 23.161]|-10.913 [-14.072, -8.245]|-0.258 [-0.810, 0.249]|-0.258 [-0.809, 0.249]
Earlier|Both|25|-2.049 [-2.845, -1.269]|-8.511 [-10.599, -6.552]|15.839 [13.567, 17.918]|-7.329 [-8.887, -5.645]|-0.246 [-0.460, -0.024]|-0.246 [-0.460, -0.024]
Recent|Both|25|-4.151 [-5.764, -2.485]|-10.686 [-14.519, -7.100]|23.469 [20.244, 25.923]|-12.783 [-17.288, -8.997]|-0.264 [-1.059, 0.503]|-0.264 [-1.059, 0.503]
Reset|Both|25|-4.128 [-5.742, -2.471]|-10.830 [-14.604, -7.261]|23.498 [20.326, 25.929]|-12.669 [-17.141, -8.854]|-0.268 [-1.059, 0.494]|-0.268 [-1.059, 0.494]
Development|Both|13|-3.747 [-6.385, -1.011]|-11.163 [-17.110, -4.790]|23.731 [17.532, 27.137]|-12.568 [-20.189, -7.169]|-0.402 [-1.617, 0.972]|-0.402 [-1.617, 0.972]
Validation|Both|12|-4.545 [-5.626, -3.237]|-10.463 [-12.146, -8.214]|23.242 [19.714, 25.983]|-12.779 [-16.728, -8.467]|-0.120 [-0.463, 0.315]|-0.120 [-0.463, 0.315]

## Full schedule

Measure | Original | Next-session rule
---|---:|---:
Targets / initial stops / adjusted stops / expirations |711 / 2118 / 0 / 873|584 / 1651 / 924 / 543
Positive / flat / negative |1412 / 0 / 2290|1044 / 772 / 1886
Negative share |61.858%|50.945%
Average negative return |−5.138%|−4.984%
95th / 99th percentile loss among losses |6.749% / 12.522%|6.584% / 12.710%
Worst net |−30.238%|−30.238%
Initial / adjusted stop gaps |305 / 0|215 / 152
Dual touches |0|2
Average sessions held |10.13|8.60
Same-stock overlaps / peak slots |275 / 211|219 / 194

Original exit replaced by adjusted stop | Count | Net change per original eligible (pp)
---|---:|---:
Initial stop |467|+0.61334
Target |127|−0.51069
Expiry |330|−0.36023

The full-period loss count fell by 404 and mean loss magnitude by 0.154 points. Tail risk remained. Relative drawdown increases above 10% occurred in the earlier cohort (signal +17.34%, exit +13.03%), continuous 2023 (signal +11.56%) and continuous 2024 (exit +10.55%). These are overlapping panels.

## Trigger timing and gaps

First trigger session | All touches | Survived to activate
---|---:|---:
Total |1900|1808
Range reached proposed stop |537|507
Close adverse to proposed stop |27|21
Open strictly beyond trigger |287|243
Initial stop also reached |12|0
Target also reached |68|0
Both existing levels reached |0|0

Flags overlap. Of 1,894 fills without activation, 1,802 never touched the trigger and 92 exited on first touch, including 12 expirations. Day one accounted for 415 touches and 395 activations. Its range necessarily includes entry, so a range crossing alone cannot establish a reversal after the trigger. Even the 21 surviving adverse closes received no same-day stop. Daily bars cannot reconstruct order placement or the full price path. Next-session activation defines a proxy and gives no guaranteed performance bound.

**152 of 924 adjusted stops lost money**, averaging −2.306% on those gaps. The other 772 were flat. Only regular sessions count. Once active, an adverse gap exits at the first regular open, even beyond the original stop. There is no assumed overnight execution or guaranteed breakeven fill.

## Offline reproduction

Start at frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` with the R-031 evidence directory from this PR. Use the unmodified research/R-013 directory from [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` as the input. From the repository root with that directory copied to ./research/R-013, run under Python 3.12.16, standard library only.

```sh
python3 research/R-031/audit.py research/R-013
(cd research/R-031 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled. Independent first-crossing checks reproduced test exits. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- At next open E with sign s (+1 long, −1 short), initial stop is E × (1 − 0.05s). The entry session counts as day one. Compare the favorable high or low to exact E × (1 + 0.05s) using rational binary64 inputs. Independently check gross return against 1/20. No floating classification differences. Ledger boundary is the signed margin on first touch or best margin through exit if untouched. Only a surviving first touch permanently changes the stop to E × (1 + 0.001s) from the next session.
- Check active stop first, including dual touches and favorable opening gaps, then fixed original signal SMA20 at its level, then day 20 close. Deduct 0.10 percentage points round trip. No re-entry. Check candidate exits independently against the first adjusted-stop crossing through the original exit. [Ledgers and tables](tables.md) summarize both arms. The full and reset CSV ledgers contain session dates, prices, flags and outcomes.
- [Metrics](metrics.csv), [changes](changes.csv), [trigger counts](distribution.csv), [first-touch days](timing.csv), [migrations](migrations.csv) and [paired intervals](intervals.csv). W/L/E denote target, any stop and expiry. Detail separates initial L from adjusted B. P/F/N denote net above +1e−9 pp, within ±1e−9 pp or below −1e−9 pp. Migration pairs read original then test. S denotes a skipped open. The three migration classifications describe the same trades. Loss quantiles index sorted magnitudes at floor(p × (n−1)). Overlaps include entries on an earlier same-stock exit day within each schedule. Peak slots include both endpoints. Booked drawdown records net on signal or exit at fixed 1% initial nominal per fill without compounding or marking open positions. Peak exposure exceeds capital, so these are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10031. Correlation across months, overlapping schedules, repeated comparisons on reused history, current-member survivorship, adjusted revisions and inherited gates limit inference. Ideal auction and immediate stop placement, fixed-level liquidity, unavailable intraday and extended-hours paths and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
