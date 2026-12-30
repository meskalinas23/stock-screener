# R-058 · Same-date, same-side stock selection

**The joint hypothesis fails in reused validation.** R-054 hit target on 2 of 8 fills (25%), versus 23.90% expected under random selection. The 1.10 percentage point advantage missed the two-point threshold. Random picks tied or beat that hit rate in 64.49% of draws. Positive rate and net per fill improved in both periods. Eight validation fills across four months fall short of the prior 100-fill, six-month minimum. This diagnostic does not establish an independent edge.

## Selection and frequency

Period | Original keys | Pool fills | Selected | Choice | Forced | Active months | Fills/month
---|---:|---:|---:|---:|---:|---:|---:
Full | 3704 | 3702 | 21 | 13 | 8 | 15 | 0.429
Earlier | 1271 | 1269 | 11 | 5 | 6 | 9 | 0.440
Recent | 2433 | 2433 | 10 | 8 | 2 | 6 | 0.400
Reset | 2447 | 2447 | 10 | 8 | 2 | 6 | 0.400
Development | 1281 | 1281 | 2 | 1 | 1 | 2 | 0.154
Validation | 1166 | 1166 | 8 | 7 | 1 | 4 | 0.667

Each selected date and side contained one retained slot, so choice and forced counts also count strata. Full had 14 longs and seven shorts. Validation had five longs and three shorts, and both target hits were shorts. Development had no short selections. Its short net per original key is zero and fill rates are undefined.

## Selection results

Levels are percentages. Changes and paired intervals are percentage points. Draws ≥ actual includes ties. Net_original spreads total net over every original eligible key, including skipped and unselected opportunities at zero.

Period|Side|Measure|Actual|Exact random|Draw mean|95% draw range|Draws ≥ actual %|Δ vs exact|95% month interval|Undefined draws
---|---|---|---|---|---|---|---|---|---|---
Full|Both|target|33.3333|22.9067|22.9464|14.2857 to 33.3333|8.9417|10.4266|-1.6346 to 26.3834|0
Full|Both|positive|52.3810|40.0770|40.1167|28.5714 to 52.3810|5.4000|12.3039|-0.3106 to 24.4408|0
Full|Both|net_fill|3.3077|1.3739|1.3805|-0.3132 to 3.2663|2.0333|1.9338|0.2557 to 3.7892|0
Full|Both|net_original|0.0188|0.0078|0.0078|-0.0018 to 0.0185|2.0333|0.0110|0.0012 to 0.0227|0
Validation|Both|target|25.0000|23.8982|23.8854|0 to 50.0000|64.4917|1.1018|-12.5000 to 14.2857|87
Validation|Both|positive|50.0000|31.4704|31.5708|0 to 62.5000|18.9250|18.5296|0 to 25.0000|87
Validation|Both|net_fill|1.7403|-0.3044|-0.2959|-4.5687 to 4.0338|17.8583|2.0447|0 to 2.6377|87
Validation|Both|net_original|0.0119|-0.0021|-0.0020|-0.0313 to 0.0277|17.8583|0.0140|0 to 0.0273|0


Full net per fill exceeded the exact random expectation by 1.934 points and only 2.03% of random draws matched or beat it. The full hit-rate difference was 10.43 points, but its month interval spans zero. Full exits were seven targets, nine stops and five expiries. Four profitable expiries lifted positive fills to 11. Validation had two targets, four stops and two profitable expiries. Both samples peaked at three simultaneous slots with no same-stock overlaps or realized stop gaps. Sparse tail observations cannot establish protection against extreme losses.

## Offline reproduction

Start from original `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-058 directory. Place unchanged [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` and [R-054](https://github.com/meskalinas23/stock-screener/tree/614a3b9ec6b66b3d8f538e7e9c3684b955ee6b91/research/R-054) at `614a3b9ec6b66b3d8f538e7e9c3684b955ee6b91` as sibling inputs. From repository root with Python 3.12.16, standard library only, run

```sh
python3 research/R-058/audit.py research/R-013 research/R-054
(cd research/R-058 && sha256sum -c outputs.sha256)
```

Verified 12 R-013 input hashes, 88,512 bars across 454 of 503 frozen names, all 6,151 schedule keys, 42 original control panels and every R-054 output hash. SHA-256 frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`.

## Design and limitations

- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18. Earlier ends before 2024-12-16, when recent and the separate 504-session reset begin. Reset development ends in 2025 and validation reuses 2026. Preserve 25-session purges and both original full skips. Keep next regular open, fixed 5% stop, fixed signal SMA20, adverse gaps at open, stop priority, no improved target fills, day 20 close expiry and 0.10 pp round trip.
- [Full keys](Full.csv) and [reset keys](Reset.csv) show realized selection, probability and draw count. Sort by signal, side and ticker. Seed 10058, 12,000 joint draws per schedule in Full then Reset order, separate samples across strata, uniform without replacement including retained names. Forced picks stay fixed. Subperiods slice the same draws. No exit or return matching. [Draw hashes](draws.csv) cover sorted comma-separated zero-based indices with one newline per draw. [Strata](strata.csv) lists nonempty fill pools including zero quotas.
- Exact means weight each filled name by selected count divided by pool size, with fixed denominators. Simulated means for the four primary measures passed six Monte Carlo standard error checks with numerical tolerance. [Randomization summaries](summary.csv) give central 95% ranges conditional on the realized fill pools. Column ge counts the fraction at least as large even for risk metrics. [Month bootstrap](bootstrap.csv) resamples 12,000 common signal-month blocks including empty months, seed 10058, pairing actual with exact expected contributions. Zero denominators are omitted per metric, including 87 validation resamples without fills. [Monthly totals](monthly.csv), [panel counts](panels.csv) and [side comparisons](tables.md) include all six periods.
- W/L/E are target, stop and expiry. Average wins and losses use realized positive and negative returns. Loss magnitude percentiles use floor(p × (n−1)). Overlap and peak slots include both endpoints within each panel. Booked drawdowns apply 1% fixed initial nominal on signal or exit dates without cash limits, compounding or marking open positions.
- Conditioning on fills and observed selection dates isolates within-screener choice. It cannot measure timing skill, universe-wide performance or a tradable opening rule. Correlated names, overlapping schedules, cross-month dependence, repeated testing, current-member survivorship and adjusted price revisions constrain inference. Ideal fills ignore liquidity, incremental slippage, financing and short borrow availability and cost. No holdout accessed.
