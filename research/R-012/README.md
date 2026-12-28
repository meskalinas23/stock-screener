# R-012 · Mandatory directional Bollinger Band breach

**Fails the prespecified criteria.** Full target/fill changed by −0.779 pp (paired 95% interval −2.263 to +0.407), missing the +2 pp requirement. Positive/fill improved by 2.484 pp and mean/fill rose, but net per original eligible fell 0.044 pp. Reused validation lost 3.587 pp in target/fill (−5.160 to −1.821), positive/fill fell 1.401 pp and exit drawdown increased 22.45% relative, breaching the 10% limit. No support for promotion.

### Original → mandatory breach

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3703|3701 → 2360|19.211 → 18.432|38.152 → 40.636|0.522 → 0.751|0.522 → 0.478|11.291 → 5.242|15.352 → 9.083
Earlier|Both|1271|1269 → 828|16.076 → 15.942|39.953 → 42.995|0.296 → 0.334|0.295 → 0.218|6.142 → 4.201|6.064 → 4.512
Recent|Both|2432|2432 → 1532|20.847 → 19.778|37.212 → 39.360|0.640 → 0.975|0.640 → 0.614|11.291 → 5.242|15.352 → 9.083
Reset|Both|2446|2446 → 1536|20.769 → 19.661|37.244 → 39.323|0.633 → 0.953|0.633 → 0.599|11.291 → 5.242|15.352 → 9.083
Development|Both|1280|1280 → 843|21.172 → 22.064|39.531 → 44.247|1.330 → 2.275|1.330 → 1.498|11.291 → 5.242|15.352 → 9.083
Validation|Both|1166|1166 → 693|20.326 → 16.739|34.734 → 33.333|-0.133 → -0.655|-0.133 → -0.389|4.928 → 4.659|4.624 → 5.662

Full targets/stops/expiries changed from 711/2117/873 to 435/1277/648. Profitable expiries account for 524 of 959 positive retained fills. Despite the inherited 2:1 gate, the breach removed 1341 of 3701 fills (36.2%), including 276 targets and 177 profitable expiries. Their contribution was +0.044 pp per original opportunity. Long target/fill fell from 22.36% to 21.86%, short from 13.04% to 12.29%. Both sides improved mean/fill but shorts still averaged −0.981%. The development improvement in target/fill did not persist.

## Reproduction

Strategy baseline `21d99432958f836a54cce92f23eb98af24da1427`. Evidence from [R-010 job 52337159385 archive](https://github.com/meskalinas23/stock-screener/tree/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010) at `7324b43356c94e70cf088bb323b78cf8b0d07b00`. From the R-012 branch root with that commit already available locally, run offline with Python 3.12 standard library (tested 3.12.16).

```bash
set -eu
src=$(mktemp -d)
git archive 7324b43356c94e70cf088bb323b78cf8b0d07b00 research/R-010 | tar -x -C "$src"
python3.12 research/R-012/audit.py "$src/research/R-010"
```

[Input SHA-256 manifest](inputs.sha256) covers the six source files. Decoded rows `87f0bc57b0554e3736261741999458086f7193490b8d5d69f715d03a3bdbbf9d`, windows `c02c2d3590c4b5ffffe55a18af7c2361bb028cb6cd97901fbdd5f183adbf2f65`. Checked offsets, lengths, digests, session coverage, 275423 unique closes for 454 stocks and all 6149 schedule keys against original dates, prices, exits, outcomes and net returns. Missing or invalid prices abort the audit. None occurred. Only refreshed original outcomes enter the calculation.

## Timing and controls

Frozen 503 stocks, 1520 sessions through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent and separate reset start 2024-12-16 (504). Reset development ends in 2025. Validation uses 2026. Each schedule excludes 41 split and 68 end cases plus 84 unresolved. Checked 25-session purge across year boundary into 2026 and at cutoff. Schedules share observations and must stay separate.

For each key use the 20 consecutive adjusted closes from start through signal inclusive. Compute M with compensated summation, SD as the square root of centered sum of squares divided by 19, matching the sample definition in R-010 replay.py. Long requires close below M−2SD, short above M+2SD. Directional z is (M−close)/SD for longs and its negative for shorts. No rounding or tuning. The mask uses only prices available at signal close.

Every M equaled the original SMA20 target. Independent exact rational raw moments on archived binary values confirmed every strict comparison by checking sign and squared distance against four times variance. Closest distance to 2 was 0.000396 SD. No equalities, zero variances, missing or invalid windows. Full pass/fail 2360/1343 including two original skips (LLY and CNC) among failures. Reset 1536/910. No replacement or rescheduling. Original OR triggers, 2:1 eligibility, historical gate and same-close scheduling remain fixed. Passing fills inherit next open, signal SMA20 target, 5% stop with adverse opening gaps, stop-first ambiguous bars, 20-session expiry and 0.10% round trip. Skips contribute zero per original eligible.

[Full](full.csv) and [reset](reset.csv) show both arms per key. W/L/E/S mean target, stop, expiry and skip. [Metrics](metrics.csv) includes excluded fills as blocked with original denominators, decided rate W/(W+L), net sign including expiries, inclusive holding sessions, same-stock overlaps against earlier fills in that schedule and peak simultaneous slots counting entries before daily exits. Full overlaps fell 275 → 93, peak 211 → 197. Fills/month fell 75.53 → 48.16. Signal/exit drawdowns sum daily net at 1% initial capital per fill from a zero starting P&L. Full DD fell 11.291 → 5.242% and 15.352 → 9.083%, within the 10% relative deterioration limit. Neither proxy models funded mark-to-market exposure.

[Panels](tables.md), [changes](changes.csv), [movement counts and quantiles](distribution.csv) and [intervals](intervals.csv) include side breakdowns. Paired percentile intervals use 12000 draws with replacement of common signal months (seed 10012), including empty and partial months. Undefined ratios are omitted with valid draw counts recorded. Annual panels group by signal year. Month blocks preserve within-month clustering but miss longer dependence and cross-month overlap.

Present-member survivorship, revised adjusted prices, historical gate abstention on expiries, hypothetical auction liquidity, unverified daily OHLC touches, correlated stock exposure and omitted additional slippage, financing and borrow constrain inference. Multiple trials reuse these periods. No independent holdout was accessed. Research only, leave unmerged.
