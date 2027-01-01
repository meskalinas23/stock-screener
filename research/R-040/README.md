# R-040 · Five-session limit at signal close

**The entry change fails the target-rate requirement.** Full target hits per fill improved by 0.044 percentage points. Even the 95% interval's upper endpoint was below +2. Mean net per eligible signal rose by 0.322 points, but the target count fell from 711 to 652 and hits per eligible signal fell from 19.195% to 17.603%. Reused 2026 validation lost 1.288 points of target rate, with only 0.029% net per eligible and an interval for the change spanning zero. Short trades remained negative overall. No promotion or tuning.

## Next open → five-session limit

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3387|19.206 → 19.250|38.142 → 39.652|0.521 → 0.921|0.521 → 0.843|11.288 → 10.536|15.350 → 12.759
Full|LONG|2453|2451 → 2230|22.358 → 22.691|41.820 → 43.767|1.345 → 1.863|1.344 → 1.694|12.111 → 11.598|16.337 → 13.799
Full|SHORT|1251|1251 → 1157|13.030 → 12.619|30.935 → 31.720|-1.093 → -0.893|-1.093 → -0.826|14.404 → 11.540|14.822 → 11.860
Earlier|Both|1271|1269 → 1156|16.076 → 15.484|39.953 → 40.138|0.297 → 0.500|0.296 → 0.455|6.126 → 4.063|6.048 → 4.709
Recent|Both|2433|2433 → 2231|20.838 → 21.201|37.197 → 39.399|0.638 → 1.140|0.638 → 1.045|11.288 → 10.536|15.350 → 12.759
Reset|Both|2447|2447 → 2246|20.760 → 21.149|37.229 → 39.492|0.631 → 1.137|0.631 → 1.043|11.288 → 10.536|15.350 → 12.759
Development|Both|1281|1281 → 1206|21.155 → 22.968|39.500 → 43.284|1.326 → 2.089|1.326 → 1.967|11.288 → 10.536|15.350 → 12.759
Validation|Both|1166|1166 → 1040|20.326 → 19.038|34.734 → 35.096|-0.133 → 0.032|-0.133 → 0.029|4.928 → 3.570|4.624 → 4.673

## five-session limit minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|0.044 [-1.523, 1.829]|1.510 [-0.574, 3.933]|0.400 [0.026, 0.837]|0.322 [0.045, 0.649]
Earlier|Both|25|-0.591 [-1.554, 0.303]|0.186 [-1.154, 1.455]|0.203 [-0.074, 0.492]|0.158 [-0.058, 0.345]
Recent|Both|25|0.363 [-1.997, 2.771]|2.202 [-0.870, 5.489]|0.502 [-0.046, 1.084]|0.407 [-0.008, 0.857]
Reset|Both|25|0.389 [-1.971, 2.779]|2.263 [-0.808, 5.507]|0.506 [-0.038, 1.083]|0.413 [0.000, 0.859]
Development|Both|13|1.813 [-1.948, 4.650]|3.783 [-1.227, 7.793]|0.764 [-0.156, 1.479]|0.641 [-0.089, 1.246]
Validation|Both|12|-1.287 [-2.726, 0.348]|0.362 [-1.619, 2.502]|0.165 [-0.093, 0.467]|0.161 [-0.104, 0.468]

## Where the difference came from

- Across 3,387 matched entries, 1,625 improved, 1,762 were unchanged and none worsened. Average improvement was 0.681%. Matched outcomes contributed +0.703 points per original eligible signal, including 78 stops converted to targets. The 315 missed trades included 135 targets, 90 stops and 90 time exits. Forgoing them cost 0.381 points per eligible signal.
- Sessions one through five produced 3,049, 178, 80, 48 and 32 fills. Mean delay was 0.180 sessions. Fills/month fell from 75.55 to 69.12. Mean inclusive holding time rose from 10.13 to 10.54 sessions. Same-stock overlaps fell from 275 to 269 but peak concurrent positions rose from 211 to 248.
- Of 1,838 opening and 1,549 intraday fills, 186 and 99 respectively stopped that day. There were 28 opens exactly at the limit and two intraday fills that only touched it. No fill-day dual touches or exact stop/target equalities. Two intraday entries had unconfirmed favorable touches and received no same-day target credit. Full fills assume immediate execution even at equality, ignoring tick size, queue priority, partial fills and available size.
- Adverse gaps fell from 305 to 279, with summed excess losses falling from 678.75 to 594.08 percentage points across trades. The 95th percentile loss declined from 6.749% to 6.609%, but the 99th rose from 12.522% to 12.590%. Worst loss remained 30.238%.
- Full positive rate and both return measures improved and neither drawdown proxy worsened by over 10% in any panel. Across 42 overlapping panels, 37 missed the target hurdle, eight had lower positive rates, three lower mean per fill and four lower mean per eligible. Full and validation retained 3,387 and 1,040 fills, but clustering reduces independent evidence and partial-year slices are small.

## Reproduction

Start at frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` with the R-040 evidence directory from this PR. Use the unmodified research/R-013 directory from [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` as the input. From the repository root with that directory copied to ./research/R-013, run under Python 3.12.16, standard library only.

```sh
python3 research/R-040/audit.py research/R-013
(cd research/R-040 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled on shared fields excluding loss quantiles, which are computed here separately. First-touch checks verified entry timing. Recomputed net returns, holding periods and expiry dates agreed with both ledgers. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- In full-0 through full-4 and reset-0 through reset-3 CSVs, S denotes inherited cancellation at the first open at or beyond target. U denotes an order unfilled after five sessions. Both contribute zero per eligible. Otherwise the signal-close limit buys at a lower or equal open, else at the limit if the low reaches it. Reverse for shorts. No other pending target cancellation, replacement or re-gating. [Execution details](distribution.csv) summarize the ledgers.
- Use the fixed signal SMA20 and a stop 5% from actual fill, unchanged nominal size and 0.10 percentage points round trip. Compare archived binary64 prices inclusively. At opening fills and on later days, stop first with adverse gaps at actual regular open and targets at exact level. On intraday fill day use the stop price if touched, ignoring the pre-entry open for gaps. Otherwise require a confirming close for target credit. No extended hours. Exit remaining trades at the original t+20 close regardless of delay.
- [All panels](tables.md), [metrics](metrics.csv), [migrations](migrations.csv), [changes](changes.csv) and [paired intervals](intervals.csv). W/L/E mean target/stop/expiry, decided equals W/(W+L), positive means net above zero. Loss quantiles use floor(p × (n−1)). Overlap counts entries through the previous same-stock exit inclusive across the schedule. Peak slots include both endpoints within each panel. Drawdowns book net on signal or exit date at 1% fixed initial nominal per fill, without compounding or marking open positions. Peak exposure exceeds initial capital. These are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10040. Monthly blocks preserve within-month clustering but miss cross-month dependence. Schedules overlap. Repeated historical comparisons, current-member survivorship, adjusted-data revisions and inherited gates limit inference. Ideal auction execution and immediate protective orders may be unattainable. Daily bars obscure sequencing, fixed-level fills ignore liquidity, and incremental slippage, borrow and financing are omitted. Future holdout untouched.
