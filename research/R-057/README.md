# R-057 · Existing acquisition log recovery

**Blocked. The additional decade remains unassessed.** The GitHub connector returned `Transport closed` for the existing log. The single [branch-only recovery job](https://github.com/meskalinas23/stock-screener/actions/runs/52802971133/job/163444949835) received HTTP 403 from the public job-log endpoint. The workflow declared only Actions read permission. Its Python request was anonymous, with no token or secret passed to the process. The 403 establishes denial of that anonymous read only. Recovery stopped there. No new quotes, acquisition rerun, raw logs, or permission changes.

## Evidence boundary

- In meskalinas23/stock-screener, querying push runs for acquisition commit `a9df05d1c761ec0964d2ce46c799bdcc94b6b8dc` returned run 52792355988. Its [snapshot job 163408591968](https://github.com/meskalinas23/stock-screener/actions/runs/52792355988/job/163408591968) succeeded. The artifact list was empty. [R-056 PR #57](https://github.com/meskalinas23/stock-screener/pull/57) head `0c86c01a1919835a6367c23f82408aec96b11171`, recorded base `985e025bc41e09bd606e001134793a260e791ccb`.
- Recovery workflow commit `d0f01e9f82092ea16e7d29832b9b98559a737850`, removed at `4d4d6a90b848f899e1a152af07b1318a28f564db`. Verified zero remaining diff at cleanup. [Recovery source](recover.py) is included for inspection only. Synthetic checks accepted a valid fixture and rejected offset corruption, a missing chunk and an incorrect end count. Do not repeat recovery.
- Missing evidence consists of END056 and the six original streams for versions, sessions, coverage, counts, rows and windows. No offsets, lengths, counts or SHA-256 values for that acquisition could be verified. The planned Yahoo adjusted daily data and 512-session warmup cannot be certified. The R-056 scanner drops noncontiguous windows extending 20 sessions after signals. This can select on future availability. Without counts and bars, the size and direction of that bias, leading versus internal missingness and annual coverage are unknown.
- No 2012-12-13 through 2022-12-12 results, separate halves, 63-session omission estimates or paired uncertainty can be inferred. The +2 percentage point hit threshold, profit and expectancy checks, drawdown and tail limits and later-half minimum of 100 fills across six months are all unevaluated. No promotion or independent evidence claim.

## Verified R-054 control only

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

[Retained keys](archived-keys.csv), [period and side tables](archived-tables.md), [metrics](archived-metrics.csv), [monthly contributions](archived-monthly.csv) and [paired intervals](archived-intervals.csv) reproduce the prior four-year study. All original output hashes matched, including the 21 continuous retained trades and eight reused 2026 validation trades. The 1,008-session continuous history starts 2022-12-13 and the 504-session reset starts 2024-12-16. Both end 2026-12-18. They overlap and must remain separate.

The frozen retest uses prior 19-session support or resistance, two prior touches within 1% at least three indices apart and a signal touch closing strictly back on the favorable side. Keep original gates and 25-session purges, next regular open, fixed 5% stop, signal SMA20, stop-first, adverse gaps at open, no target improvement, day 20 expiry and 0.10 percentage point cost. Skips and exclusions contribute zero per original opportunity. Booked drawdowns use 1% fixed nominal without cash or mark-to-market constraints. Monthly paired draws include empty months but cannot resolve cross-month dependence. Sparse validation, repeated testing, overlapping exposures, current-member survivorship, price revisions and idealized fills limit inference. No holdout use.

## Offline verification

Use frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` plus this PR's research/R-057 directory. Place unchanged [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` and [R-054](https://github.com/meskalinas23/stock-screener/tree/614a3b9ec6b66b3d8f538e7e9c3684b955ee6b91/research/R-054) at `614a3b9ec6b66b3d8f538e7e9c3684b955ee6b91` in sibling directories. From repository root with Python 3.12.16 run

```sh
python3 research/R-057/preflight.py research/R-013 research/R-054
(cd research/R-057 && sha256sum -c outputs.sha256)
```

Verified all 12 R-013 input hashes, 503 frozen names, 454 represented stocks, 88,512 bars, 6,151 keys and 42 control panels. SHA-256 frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`.
