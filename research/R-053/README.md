# R-053 · Fixed signal SMA10 target

**The joint hypothesis fails.** Target hits increased 11.78 percentage points and profitable fills increased 4.62 points. Mean net fell 0.0353 points per fill and 0.0353 per original eligible signal. Both net intervals span zero. Development improved but reused 2026 deteriorated. This exploratory comparison gives insufficient evidence to replace the original target.

## Archived SMA20 → fixed SMA10 with fallback

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 30.983|38.142 → 42.761|0.521 → 0.486|0.521 → 0.486|11.288 → 6.016|15.350 → 10.208
Full|LONG|2453|2451 → 2451|22.358 → 35.088|41.820 → 46.471|1.345 → 1.229|1.344 → 1.228|12.111 → 6.932|16.337 → 11.132
Full|SHORT|1251|1251 → 1251|13.030 → 22.942|30.935 → 35.492|-1.093 → -0.971|-1.093 → -0.971|14.404 → 12.856|14.822 → 13.180
Earlier|Both|1271|1269 → 1269|16.076 → 28.684|39.953 → 43.735|0.297 → 0.199|0.296 → 0.199|6.126 → 5.531|6.048 → 5.916
Recent|Both|2433|2433 → 2433|20.838 → 32.182|37.197 → 42.252|0.638 → 0.636|0.638 → 0.636|11.288 → 6.016|15.350 → 10.208
Reset|Both|2447|2447 → 2447|20.760 → 32.162|37.229 → 42.256|0.631 → 0.630|0.631 → 0.630|11.288 → 6.016|15.350 → 10.208
Development|Both|1281|1281 → 1281|21.155 → 32.397|39.500 → 44.418|1.326 → 1.394|1.326 → 1.394|11.288 → 6.016|15.350 → 10.208
Validation|Both|1166|1166 → 1166|20.326 → 31.904|34.734 → 39.880|-0.133 → -0.210|-0.133 → -0.210|4.928 → 3.623|4.624 → 4.151

## fixed SMA10 with fallback minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|11.777 [9.881, 13.880]|4.619 [2.742, 7.082]|-0.035 [-0.351, 0.366]|-0.035 [-0.351, 0.366]
Earlier|Both|25|12.608 [9.822, 15.583]|3.783 [2.636, 4.878]|-0.098 [-0.354, 0.139]|-0.098 [-0.353, 0.139]
Recent|Both|25|11.344 [8.824, 14.181]|5.055 [2.262, 8.653]|-0.003 [-0.463, 0.586]|-0.003 [-0.463, 0.586]
Reset|Both|25|11.402 [8.864, 14.256]|5.027 [2.248, 8.604]|-0.001 [-0.457, 0.584]|-0.001 [-0.457, 0.584]
Development|Both|13|11.241 [6.737, 16.479]|4.918 [0.889, 11.429]|0.069 [-0.620, 1.096]|0.069 [-0.620, 1.096]
Validation|Both|12|11.578 [9.475, 13.532]|5.146 [2.922, 7.635]|-0.078 [-0.485, 0.392]|-0.078 [-0.485, 0.392]

## Where the change came from

Original exit | SMA10 target | Stop | Expiry
---|---:|---:|---:
Target | 704 | 4 | 3
Stop | 148 | 1970 | 0
Expiry | 295 | 0 | 578

- Full schedule had 3,382 nearer, 300 farther and 20 unchanged targets. Average gross distance fell from 14.48% to 10.54%. All target hits earned positive net in both schedules. The 443 new hits added 2,593.81 summed return points, outweighed by 2,634.50 lost across 704 shared hits and 90.08 lost on seven former hits. These sums ignore sizing.
- Fills stayed at 75.55 per full calendar month on average including two empty months. Mean holding fell from 10.13 to 8.62 sessions. [Monthly counts and returns](monthly.csv) show April 2025 alone accounted for 384 fills (10.4%) and 2,190.73 test return points, exceeding the full 1,798.64. Many positions share dates and shocks.
- Adverse gaps fell from 305 to 270 with test mean −7.30%. Seven ambiguous test exits (five in reset) used stop priority. Full test dual losses averaged 5.11%, worst 5.18%. Daily data cannot resolve the intraday order. Full loss p95 improved from 6.75% to 6.56%, p99 stayed 12.52%, worst loss stayed 30.24%. Reset p99 rose 11.39% to 11.61% and validation p99 rose 12.80% to 12.96%. No uniform tail improvement.
- Across 42 panels the hit and positive-rate checks passed wherever defined. Both net guards failed in 21 panels. Signal DD exceeded the 10% relative deterioration limit in Full2022 LONG (+23.45%) and Reset2024 LONG (+54.09%), both small partial years. Neither aggregate DD worsened. Full same-stock overlaps rose 275 to 276 even as peak slots fell 211 to 209.

## Offline reproduction

Start at frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` with the R-053 evidence directory from this PR. Use the unmodified research/R-013 directory from [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` as the input. From the repository root with that directory copied to ./research/R-013, run under Python 3.12.16, standard library only.

```sh
python3 research/R-053/audit.py research/R-013
(cd research/R-053 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled. Independent first-crossing checks reproduced test exits. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- The full-0 through full-5 and reset-0 through reset-3 CSVs contain the original keys and paired outcomes. For each signal use the same adjusted closes as SMA20, t−9 through t inclusive. Sum binary64 values as rational numbers, divide by ten and round once to nearest binary64, ties to even. An independent common-denominator integer sum verified every candidate. No rounding changed the entry-side or candidate touch comparisons. Use unrounded price precision throughout without tick adjustment. Signed changes use +1 long and −1 short.
- Freeze SMA10 only if strictly above the actual next regular open for a filled long or below for a filled short. Otherwise keep SMA20. All 20 full and 15 reset fallbacks were adverse. Reset had 2,215 nearer and 217 farther targets. No cap, new gate, moving level or breakeven rule.
- Use the fixed target and 5% fill-based stop from entry day through session 20. Stop wins simultaneous touches including favorable opening gaps, adverse stop gaps pay the regular open without extended-hours execution, target fills receive no improvement, remaining positions exit at day 20 close. Deduct 0.10 percentage points per round trip.
- [All panels](tables.md), [metrics](metrics.csv), [migrations](distribution.csv), [changes](changes.csv) and [paired intervals](intervals.csv). W/L/E mean target/stop/expiry, decided equals W/(W+L), positive means net above zero. Loss quantiles use floor(p × (n−1)). Overlap counts entries through the previous same-stock exit inclusive across the schedule. Peak slots include both endpoints within each panel. Drawdowns book net on signal or exit date at 1% fixed initial nominal per fill, without cash constraints, compounding or marking open positions. Peak exposure exceeds initial capital. These are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10053. Blank ratios indicate undefined denominators. Resamples with zero denominator are omitted for that ratio. All reported intervals retained 12,000 draws. Monthly blocks preserve within-month clustering but miss cross-month dependence. Schedules overlap. Repeated historical comparisons, current-member survivorship, adjusted-data revisions and inherited gates limit inference. Ideal auction execution and immediate protective orders may be unattainable. Daily bars obscure sequencing, fixed-level fills ignore liquidity, and incremental slippage, borrow and financing are omitted. Future holdout untouched.
