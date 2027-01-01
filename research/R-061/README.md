# R-061 · Long-only eligibility under a 100-position cap

**The joint hypothesis fails.** Long-only increased full net per original eligible signal from 0.2785% to 0.6468%. Signal-booked drawdown worsened 11.45% relative and exit-booked drawdown worsened 11.85%, both above the 10% limit. In reused 2026 validation, target hits improved only 1.296 percentage points against a required two, and the profitable fraction fell 0.114 points. Validation net per original signal was barely positive at 0.0018%. No promotion.

## Combined results

Both arms apply the same cap. W/L/E are targets, stops and expiries. Keys include all original opportunities. Excluded, skipped and overflow keys contribute zero.

Period|Side|Arm|Keys|Fills|W/L/E|Hit %|Positive %|Net/fill %|Net/key %|Signal DD %|Exit DD %|Loss p95 %|Loss p99 %
---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|both|3704|3466|637/1997/832|18.3785|37.4495|0.2976|0.2785|9.0713|10.1583|6.8148|12.7100
Full|Both|long_only|3704|2219|475/1232/512|21.4060|41.0996|1.0797|0.6468|10.1103|11.3618|6.9931|12.9614
Earlier|Both|both|1271|1269|204/672/393|16.0757|39.9527|0.2968|0.2963|6.1262|6.0482|6.8653|14.4748
Earlier|Both|long_only|1271|696|150/319/227|21.5517|48.1322|1.7720|0.9704|2.4864|3.9745|7.5549|16.2511
Recent|Both|both|2433|2197|433/1325/439|19.7087|36.0036|0.2980|0.2691|9.0713|10.1583|6.7617|11.6066
Recent|Both|long_only|2433|1523|325/913/285|21.3395|37.8858|0.7633|0.4778|10.1103|11.3618|6.7617|11.7607
Reset|Both|both|2447|2211|434/1333/444|19.6291|36.0470|0.2919|0.2637|9.0713|10.1583|6.7617|11.6066
Reset|Both|long_only|2447|1533|327/920/286|21.3307|37.8343|0.7559|0.4736|10.1103|11.3618|6.7617|11.7607
Development|Both|both|1281|1045|197/608/240|18.8517|37.5120|0.7655|0.6245|9.0713|10.1583|6.8708|9.4339
Development|Both|long_only|1281|756|159/429/168|21.0317|41.1376|1.5300|0.9029|10.1103|11.3618|6.7617|9.9478
Validation|Both|both|1166|1166|237/725/204|20.3259|34.7341|-0.1326|-0.1326|4.9283|4.6237|6.6829|12.7977
Validation|Both|long_only|1166|777|168/491/118|21.6216|34.6203|0.0027|0.0018|3.5316|4.1294|6.6829|12.5216

## Long-only minus both sides

Changes below are percentage points with paired 95% moving-block intervals. Retention is a percentage of comparator fills.

Measure | Full | Reused validation
---|---:|---:
Target/fill | +3.028 [1.122, 5.176] | +1.296 [0.398, 3.466]
Profitable/fill | +3.650 [0.643, 8.130] | −0.114 [−1.414, 4.008]
Net/fill | +0.782 [0.260, 1.438] | +0.135 [−0.066, 0.623]
Net/original key | +0.368 [0.105, 0.630] | +0.134 [−0.048, 0.335]
Retention % | 64.02 [55.86, 73.52] | 66.64 [60.94, 73.01]

Both point estimates pass 60% retention. Full loss magnitudes at p95 and p99 rose 2.62% and 1.98% relative, within limits. Validation drawdowns improved, p95 stayed flat and p99 improved. See [all checks and admission changes](changes.csv), [side tables](tables.md), [metrics](metrics.csv) and [paired intervals](intervals.csv).

## What changed

- Full admissions fell from 3,466 to 2,219. Removing 1,251 short fills eliminated −1,367.82 summed return points. Six newly admitted longs added 6.41 points. Two formerly admitted longs were displaced as later occupancy changed, losing 9.70 points. The gain came from dropping historical shorts. Reset admissions fell from 2,211 to 1,533 with 682 short removals and the same six additions and two displacements. In validation neither arm overflowed. Only the 389 shorts were removed.
- Full monthly frequency fell from 70.73 to 45.29 fills, overlaps from 212 to 154 and peak slots stayed at 100. Adverse gap counts fell from 297 to 191 but worst net loss remained 30.24%. No dual touches occurred. April 2025 signals contributed 0.3891 points of the long-only full 0.6468% net per key. [Monthly contributions](monthly.csv) divide cohort net sums by the complete panel denominator.
- Across [946 rolling omissions](omissions.csv) the minimum remaining net per eligible was −0.0349% for both sides and +0.2818% long-only. Both minima occurred when omitting April 4 through July 7, 2025 by inclusive signal date. The comparator had 18 nonpositive omissions and long-only had zero. All trades and admissions were frozen first. No vacancies were refilled and no trades truncated. Adjacent windows share 62 sessions, so this is a concentration diagnostic only.

## Offline reproduction

Use original baseline `21d99432958f836a54cce92f23eb98af24da1427` plus this PR's research/R-061 directory. Place unchanged [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` and [R-050](https://github.com/meskalinas23/stock-screener/tree/9fd9c71b7c7fc13d182d73e592147e2e1281eb0b/research/R-050) at `9fd9c71b7c7fc13d182d73e592147e2e1281eb0b` in sibling directories. Run from repository root with Python 3.12.16 and NumPy 2.3.5.

```sh
python3 research/R-061/audit.py research/R-013 research/R-050
(cd research/R-061 && sha256sum -c outputs.sha256)
```

Verified R-050 manifest and code before execution, every regenerated output hash, 12 R-013 inputs, 503 frozen names, 454 represented stocks, 88,512 bars and 42 original control panels. SHA-256 frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Two runs matched [output hashes](outputs.sha256). Independently reconstructed daily slot counts and checked all combined omission means against filtered ledgers.

## Timing and limitations

- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18. Recent and separately reset histories begin 2024-12-16. Earlier ends before that date. Reset development ends in 2025. Validation reuses 2026. Schedules overlap. Maintain original gates, 25-session purges, 3,702 full fills plus two original skips before admission and 2,447 reset fills before admission.
- [Full](full.csv) and [reset](reset.csv) record separate decisions and occupancy before each candidate. Release exits strictly before the auction, exclude shorts before test admission and use ASCII ticker, side, signal priority without outcome ranking. Overflow is permanently discarded. [Daily ledgers](daily.csv) include same-day exits in occupied slots. Fixed 5% stop first, adverse gaps at actual regular open, fixed signal SMA20 with no target improvement, next regular open entry, day 20 close expiry and 0.10 pp cost.
- Positive means realized net above zero. Loss magnitudes use floor(p × (n−1)). Same-stock overlaps include prior exits on entry day across the schedule. Panel peaks include both endpoints. Booked drawdowns use fixed 1% initial nominal without compounding, cash constraints or marking open positions.
- NumPy seed 10061, 12,000 paired resamples of contiguous 63-session signal blocks with replacement including empty sessions. Truncate the final sampled block to panel length, keeping every signal day's outcomes together. Fixed admissions preserve historical path decisions. Endpoint dates receive less weight. Cross-block shocks and occupancy dependence may be missed. Blank ratios are undefined, including all long-only short fill rates. Short net per original short key is zero.
- Selection followed prior side findings. Current-name survivorship, adjusted prices, repeated testing and reused validation limit inference. Daily bars obscure sequencing. Perfect auction and stop execution, liquidity, extra slippage, borrow availability and financing are unresolved. No holdout accessed.
