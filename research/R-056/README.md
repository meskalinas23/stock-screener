# R-056 · Historical retest replication

**Blocked at evidence retrieval. The 2012–2022 hypothesis remains unassessed.** GitHub reports that the [single acquisition job](https://github.com/meskalinas23/stock-screener/actions/runs/52792355988/job/163408591968) completed successfully. The connected GitHub job-log tool repeatedly returned `Transport closed` before delivering any payload. Its interface has no range parameter. The generic GitHub fetch tool does not support the job log endpoint. The job used only standard output, and the run lists no stored artifacts. Job success alone cannot establish usable coverage, versions, counts or returns.

No duplicate download was launched. The missing input is the existing job's complete text log with the six offset-indexed, digest-protected streams and END056 marker. Do not rerun the acquisition. Without that log I could not verify historical coverage, recover the added keys, run the historical analysis or report decade, half, annual, monthly, interval or 63-session sensitivity estimates. No conclusions about a trading edge follow.

## Verified archived control only

## Results by signal period

Period|Side|Group|Keys|Fills|Active months|Target %|Positive %|Net/fill %|Net/original %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|base|3704|3702|47|19.206|38.142|0.521|0.521|11.288|15.350
Full|Both|retained|21|21|15|33.333|52.381|3.308|0.019|0.102|0.153
Full|Both|excluded|3683|3681|47|19.125|38.060|0.505|0.502|11.376|15.438
Reset|Both|base|2447|2447|23|20.760|37.229|0.631|0.631|11.288|15.350
Reset|Both|retained|10|10|6|30.000|50.000|1.760|0.007|0.102|0.153
Reset|Both|excluded|2437|2437|23|20.722|37.177|0.626|0.624|11.376|15.438
Validation|Both|base|1166|1166|11|20.326|34.734|-0.133|-0.133|4.928|4.624
Validation|Both|retained|8|8|4|25.000|50.000|1.740|0.012|0.102|0.102
Validation|Both|excluded|1158|1158|11|20.294|34.629|-0.146|-0.145|4.877|4.735

The frozen R-054 replay matched every output hash, including all per-key files. The continuous schedule retained 21 fills across 15 active months, the separately reset schedule retained ten and its reused validation subset retained eight across four months. These schedules overlap. The eight validation fills fall below 100 fills across six months. [Archived keys](archived-keys.csv), [all panels](archived-tables.md), [metrics](archived-metrics.csv), [months](archived-monthly.csv) and [intervals](archived-intervals.csv) concern only the prior study. They cannot substitute for earlier history.

## Reproduction and provenance

Original baseline `21d99432958f836a54cce92f23eb98af24da1427`. Use unchanged [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` and [R-054](https://github.com/meskalinas23/stock-screener/tree/614a3b9ec6b66b3d8f538e7e9c3684b955ee6b91/research/R-054) at `614a3b9ec6b66b3d8f538e7e9c3684b955ee6b91` as sibling input directories. In a clean copy of this PR with those inputs, from the repository root under Python 3.12.16 run

```sh
python3 research/R-056/preflight.py research/R-013 research/R-054
(cd research/R-056 && sha256sum -c outputs.sha256)
```

Verified 12 R-013 file hashes, offsets, 88,512 stock bars across 454 of 503 frozen names, 6,151 schedule keys and 42 baseline panels. SHA-256 frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, decoded OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. The archived 1,008-session history starts 2022-12-13, reset starts 2024-12-16 and both end 2026-12-18. No complete earlier cache was available in the frozen inputs.

The temporary branch-only Ubuntu workflow at `a9df05d1c761ec0964d2ce46c799bdcc94b6b8dc` ran [the acquisition source](acquire.py) inline with empty permissions, no secrets, checkout, uploads or branch writes. Removed at `cba3eb3aecf939f96e90f03a149177ef17f23a8a` and verified zero remaining diff at cleanup. Requested Yahoo Finance adjusted daily bars via yfinance 1.9.0 with pandas 3.1.2, XNYS sessions via exchange-calendars and at most three attempts per frozen name. The request ended exclusively on 2022-12-13. No new later prices, market filters or holdout.

With the original job log available, the intended offline recovery commands in a fresh directory are

```sh
python3 research/R-056/extract.py /path/to/163408591968.log
python3 research/R-056/analyze.py research/R-013
```

These scripts passed compilation. The extractor accepted complete synthetic streams and rejected a truncated stream. Historical end-to-end execution remains unverified.

## Frozen method and limitations

- Continuous 2012-12-13 through 2022-12-12, plus two separate schedules split at 2017-12-13. Each starts with 512 prior sessions and purges its last 25 sessions. Maintain original signal gates and occupancy. No pooling. Leading unavailable observations may reflect later listings or provider gaps. Do not backfill. Missing bars can affect indicator timing. The acquisition excludes incomplete 40-session windows, so any such exclusions would need review before interpreting results.
- Freeze the prior 19-session low for longs or high for shorts. Require two prior touches within 1% separated by at least three session indices, earliest qualifying pair, and signal extreme within 1% with the close strictly back on the favorable side. Keep next regular open, fixed 5% stop and signal SMA20, stop priority, adverse gaps at open, no target improvement, day 20 close expiry and 0.10 percentage point cost. Original skips and excluded keys contribute zero per original opportunity.
- The analysis code compares target and positive rates and both net denominators using 12,000 paired calendar-month draws including empty months. Zero denominators are omitted per statistic with valid draw counts. The 63-session omission diagnostic removes signal cohorts in order, including the remainder, without regenerating trades. Overlapping positions and shocks across blocks weaken independence. Signal and exit booked drawdowns at fixed 1% nominal ignore cash limits, compounding and open marks. Current-name survivorship, adjusted-price revisions, idealized auction and level fills, daily sequencing, omitted slippage, financing and borrow costs, sparse tails and repeated testing all limit inference.
- Required in the decade and later half are at least two percentage points more target hits per fill, no reduction in positive rate or either net measure, and no more than 10% relative deterioration in either booked drawdown or p95/p99 loss magnitude. The later half must have at least 100 fills over six active months. All these historical checks remain pending.
