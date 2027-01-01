# R-011 · Same-day stock reversal

The filter fails the predeclared test. Full target/fill fell 3.404 percentage points (paired 95% interval −7.902 to +1.136), below the required +2 pp. Positive fills fell 9.699 pp. Both mean returns deteriorated. Smaller booked drawdowns came with 84% fewer fills. The reused validation gain of 0.626 pp missed the threshold and profitable frequency fell. No evidence for promotion.

Period | Control → retained fills | Target/fill % | Net positive % | Net/fill % | Net/original eligible %
---|---|---|---|---|---
Full |3701 → 601|19.211 → 15.807|38.152 → 28.453|0.522 → −0.748|0.522 → −0.121
Earlier |1269 → 204|16.076 → 12.255|39.953 → 31.373|0.296 → −0.557|0.295 → −0.089
Recent |2432 → 397|20.847 → 17.632|37.212 → 26.952|0.640 → −0.846|0.640 → −0.138
Reset |2446 → 404|20.769 → 17.574|37.244 → 27.228|0.633 → −0.782|0.633 → −0.129
Development |1280 → 194|21.172 → 13.918|39.531 → 23.196|1.330 → −1.499|1.330 → −0.227
Validation |1166 → 210|20.326 → 20.952|34.734 → 30.952|−0.133 → −0.120|−0.133 → −0.022

Full targets/stops/expiries went from 711/2117/873 to 95/411/95. The 3100 excluded fills contributed +0.643 pp per original opportunity, including 616 targets and 625 profitable expiries. Long target/fill fell from 22.36% to 15.70%. Shorts rose from 13.04% to 16.07% but retained just 168 fills with −0.983% mean and fewer profitable trades proportionally. Recent shorts improved on 82 fills, inconsistent with earlier shorts. Subgroups are descriptive.

## Reproduction

Strategy baseline `21d99432958f836a54cce92f23eb98af24da1427`. Evidence from [R-010 job 52337159385 archive](https://github.com/meskalinas23/stock-screener/tree/7324b43356c94e70cf088bb323b78cf8b0d07b00/research/R-010) at `7324b43356c94e70cf088bb323b78cf8b0d07b00`. From the R-011 branch root with that commit already available locally, run offline with Python 3.12 standard library (tested 3.12.16).

```bash
set -eu
src=$(mktemp -d)
git archive 7324b43356c94e70cf088bb323b78cf8b0d07b00 research/R-010 | tar -x -C "$src"
python3.12 research/R-011/audit.py "$src/research/R-010"
```

[Input SHA-256 manifest](inputs.sha256) covers the six source files. Decoded rows `87f0bc57b0554e3736261741999458086f7193490b8d5d69f715d03a3bdbbf9d`, windows `c02c2d3590c4b5ffffe55a18af7c2361bb028cb6cd97901fbdd5f183adbf2f65`. Checked offsets, lengths, digests, session coverage, 275423 unique closes for 454 stocks and all 6149 schedule keys against original dates, prices, exits, outcomes and net returns. Missing or invalid prices abort the audit. None occurred. Only refreshed original outcomes enter the calculation.

## Timing and controls

Frozen 503 stocks, 1520 sessions through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent and separate reset start 2024-12-16 (504). Reset development ends in 2025. Validation uses 2026. Each schedule excludes 41 split and 68 end cases plus 84 unresolved. Checked 25-session purge across year boundary into 2026 and at cutoff. Schedules share observations and must stay separate.

At signal close use adjacent calendar sessions and unrounded adjusted closes. Signed movement is 100 × direction × (close / prior close − 1), direction +1 long or −1 short. Require strictly positive directional price change. Seven full ties failed. Of 602 passes CNC remained an original skip. LLY also stayed unfilled. No future confirmation, retries or replacements. Original OR triggers, 2:1 eligibility, historical gate and same-close scheduling remain fixed. Passing fills inherit next open, signal SMA20 target, 5% stop with adverse opening gaps, stop-first ambiguous bars, 20-session expiry and 0.10% round trip. Skips contribute zero per original eligible.

[Full](full.csv) and [reset](reset.csv) show both arms per key. W/L/E/S mean target, stop, expiry and skip. [Metrics](metrics.csv) includes excluded fills as blocked with original denominators, decided rate W/(W+L), net sign including expiries, inclusive holding sessions, same-stock overlaps against earlier fills in that schedule and peak simultaneous slots counting entries before daily exits. Full overlaps fell 275 → 30, peak 211 → 37. Fills/month fell 75.53 → 12.27. Signal/exit drawdowns sum daily net at 1% initial capital per fill from a zero starting P&L. Full DD fell 11.291 → 5.185% and 15.352 → 5.387%, within the 10% relative deterioration limit. Neither proxy models funded mark-to-market exposure.

[Panels](tables.md), [changes](changes.csv), [movement counts and quantiles](distribution.csv) and [intervals](intervals.csv) include side breakdowns. Paired percentile intervals use 12000 draws with replacement of common signal months (seed 10011), including empty and partial months. Undefined ratios are omitted with valid draw counts recorded. Annual panels group by signal year. Month blocks preserve within-month clustering but miss longer dependence and cross-month overlap.

Present-member survivorship, revised adjusted prices, historical gate abstention on expiries, hypothetical auction liquidity, unverified daily OHLC touches, correlated stock exposure and omitted additional slippage, financing and borrow constrain inference. Multiple trials reuse these periods. No independent holdout was accessed. Research only, leave unmerged.
