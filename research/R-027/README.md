# R-027 · Fixed median of the last 20 closes

**The median missed the +2 percentage point target hurdle.** The hit rate fell 1.351 points (paired 95% interval −2.278 to −0.407). Full-sample net per eligible rose 0.041 points (−0.051 to +0.133), and the fraction profitable rose 0.081 points (−0.310 to +0.470). Neither booked drawdown worsened by over 10% in any reported panel. Both return measures weakened in reused 2026 validation, where net per eligible fell from −0.133% to −0.201%. The unchanged 3,702 fills support a matched comparison, though clustering limits precision. No evidence for promotion.

## Archived SMA20 → fixed median with fallback

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 17.855|38.142 → 38.223|0.521 → 0.562|0.521 → 0.562|11.288 → 11.021|15.350 → 15.206
Full|LONG|2453|2451 → 2451|22.358 → 20.889|41.820 → 41.860|1.345 → 1.401|1.344 → 1.400|12.111 → 11.884|16.337 → 16.211
Full|SHORT|1251|1251 → 1251|13.030 → 11.910|30.935 → 31.095|-1.093 → -1.081|-1.093 → -1.081|14.404 → 13.902|14.822 → 14.334
Earlier|Both|1271|1269 → 1269|16.076 → 15.445|39.953 → 40.110|0.297 → 0.334|0.296 → 0.333|6.126 → 5.731|6.048 → 6.186
Recent|Both|2433|2433 → 2433|20.838 → 19.112|37.197 → 37.238|0.638 → 0.681|0.638 → 0.681|11.288 → 11.021|15.350 → 15.206
Reset|Both|2447|2447 → 2447|20.760 → 19.085|37.229 → 37.270|0.631 → 0.680|0.631 → 0.680|11.288 → 11.021|15.350 → 15.206
Development|Both|1281|1281 → 1281|21.155 → 19.516|39.500 → 39.969|1.326 → 1.481|1.326 → 1.481|11.288 → 11.021|15.350 → 15.206
Validation|Both|1166|1166 → 1166|20.326 → 18.611|34.734 → 34.305|-0.133 → -0.201|-0.133 → -0.201|4.928 → 4.995|4.624 → 4.923

## What changed

Full schedule | Archived | Median rule
---|---:|---:
Targets / stops / expirations |711 / 2118 / 873|661 / 2116 / 925
Profitable expirations |701|754
Average gross target distance |14.481%|15.485%
Mean net on target |13.367%|13.548%
Mean sessions held |10.13|10.32
Adverse gaps / dual touches |305 / 0|302 / 0
Same-stock overlaps / peak slots |275 / 211|281 / 221
95th / 99th percentile loss magnitude among losses |6.749% / 12.522%|6.729% / 12.522%
Worst expiry / worst trade |−4.594% / −30.238%|−4.594% / −30.238%

The target moved farther on 2,857 fills and nearer on 844. The sole fallback in both schedules was QCOM long on 2026-06-24, with a median of 216.899 below the next open of 217.037. It kept 218.946. No rounding or equality fallback occurred. The reset schedule had 1,899 farther and 547 nearer. Neither schedule had any nonpositive target wins in either arm.

On the full schedule, 745 payouts and 118 exit classifications changed. The median converted 13 stops and 21 expirations to targets but lost 84 targets to 11 stops and 73 expirations. More time in positions and larger rewards on hits help explain how a lower hit rate can coexist with a small increase in average return.

## Offline reproduction

Start at frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` with the R-027 evidence directory from this PR. Use the unmodified research/R-013 directory from [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` as the input. From the repository root with that directory copied to ./research/R-013, run under Python 3.12.16, standard library only.

```sh
python3 research/R-027/audit.py research/R-013
(cd research/R-027 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets and all 6,151 schedule keys, 88,512 distinct bars for 454 of 503 frozen names, and complete finite positive windows. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Control dates, statuses, returns and 42 reference panels reconciled. Independent first-crossing checks reproduced test exits. Two runs matched [output hashes](outputs.sha256).

## Timing and interpretation

- Continuous history starts 2022-12-13 (1,008 sessions). Recent and separately reset history start 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development ends in 2025, with 2026 reused for validation. Keep 25-session split and end purges, archived eligibility and historical reward/risk gates. Two original continuous skips remain zero. No new signals can enter after earlier exits.
- In full-*.csv and reset-*.csv, indices are zero-based into frozen sessions, start through signal inclusive. Sort by adjusted close then session index. Compute the midpoint of ranks 10 and 11 with math.fsum divided by two. Require both exact rational and executable midpoint strictly favorable at the actual next open. Otherwise keep the archived mean. No entry retest. Use the fixed target and 5% fill-based stop from entry day through session 20. Stop wins simultaneous touches including favorable opening gaps, adverse stop gaps pay the open, target fills receive no improvement, remaining positions exit at day 20 close. Deduct 0.10 percentage points per round trip.
- [All panels](tables.md), [metrics](metrics.csv), [migrations](distribution.csv), [changes](changes.csv) and [paired intervals](intervals.csv). W/L/E mean target/stop/expiry, decided equals W/(W+L), positive means net above zero. Loss quantiles use floor(p × (n−1)). Overlap counts entries through the previous same-stock exit inclusive across the schedule. Peak slots include both endpoints within each panel. Drawdowns book net on signal or exit date at 1% fixed initial nominal per fill, without compounding or marking open positions. Peak exposure exceeds initial capital. These are accounting proxies only.
- Paired percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10027. Monthly blocks preserve within-month clustering but miss cross-month dependence. Schedules overlap. Repeated historical comparisons, current-member survivorship, adjusted-data revisions and inherited gates limit inference. Ideal auction execution and immediate protective orders may be unattainable. Daily bars obscure sequencing, fixed-level fills ignore liquidity, and incremental slippage, borrow and financing are omitted. Future holdout untouched.
