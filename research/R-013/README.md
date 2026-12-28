# R-013 · Fixed 5% versus twice ATR14 at next open

**Fails the drawdown and downside criteria.** Target/fill rose 4.943 pp (95% paired interval +3.381 to +6.539), exceeding the +2 pp threshold. Net positive/fill rose 11.885 pp. Net per original eligible gained 0.366 pp, with an interval spanning zero (−0.443 to +1.132). Signal and exit booked drawdowns increased **88.2% and 54.0%** relative, both well beyond the 10% limit. Reused 2026 validation also exceeded the limit (+71.9% and +75.7%). The fixed nominal comparison offers no support for promotion.

## Refreshed control reconciliation

All 503 histories retained coverage, 500 could be screened and 403 normalized file hashes changed. No R-010 key disappeared. Each schedule added IVZ short 2025-07-10 (original 2:1 boundary, stopped in both arms). Across 3703 continuous and 2446 reset common keys, no status changed. No scheduling exit changed. Maximum absolute changes in signal close, opening entry and target were 0.000184, 0.000180 and 0.000046 or less. Opening exits shifted for BX 2023-01-26 (+1.57049 pp net, continuous only) and VTRS 2025-03-13 (+0.22221 pp, both). Remaining opening net differences were under 0.01 pp. See [drift](drift.csv) and [audit log](audit.log) for counts and maxima by schedule (1 continuous, 0 reset). Adjusted price revisions near thresholds can change execution. Both arms use only refreshed keys and paths. Each schedule purged 41 split and 68 end cases and excluded 84 unresolved.

The archive contains 88512 distinct adjusted daily bars for 454 stocks. DOC 2023-10-04 and IP 2023-01-20 closes exceeded the high by one binary64 step. Preserved unchanged, with no tolerance in trading rules. All filled keys had valid ATR and stop prices. Replayed control statuses, dates and net returns matched the refreshed acquisition exactly. Two continuous skips stayed skipped.

## Fixed 5% → 2 × ATR14

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 24.149|38.142 → 50.027|0.521 → 0.888|0.521 → 0.887|11.288 → 21.244|15.350 → 23.634
Earlier|Both|1271|1269 → 1269|16.076 → 19.149|39.953 → 48.069|0.297 → 0.580|0.296 → 0.579|6.126 → 7.065|6.048 → 6.919
Recent|Both|2433|2433 → 2433|20.838 → 26.757|37.197 → 51.048|0.638 → 1.048|0.638 → 1.048|11.288 → 21.244|15.350 → 23.634
Reset|Both|2447|2447 → 2447|20.760 → 26.767|37.229 → 51.165|0.631 → 1.064|0.631 → 1.064|11.288 → 21.244|15.350 → 23.634
Development|Both|1281|1281 → 1281|21.155 → 26.932|39.500 → 51.835|1.326 → 1.695|1.326 → 1.695|11.288 → 21.244|15.350 → 23.634
Validation|Both|1166|1166 → 1166|20.326 → 26.587|34.734 → 50.429|-0.133 → 0.370|-0.133 → 0.370|4.928 → 8.473|4.624 → 8.125

Full targets/stops/expiries moved from 711/2118/873 to 894/1482/1326. Of the original stops, 184 became targets and 464 expired. One target became a stop. Trades stopped in both arms cost an additional 1.436 pp per original opportunity. Long mean net rose from 1.345% to 1.959%, short fell from −1.093% to −1.211% despite more targets. Profitable expiries rose from 701 to 958.

ATR widened 94.27% of stops and narrowed 5.73%. Median planned risk rose from 5% to 7.87% (ATR 95th percentile 17.01%), median gross reward/risk fell from 2.50 to 1.68. Average stop net went from −5.42% to −9.09%, average losing trade from −5.14% to −7.90%, first percentile from −10.04% to −20.88% and worst from −30.24% to −32.40%. Adverse stop gaps fell from 305 to 259. At unchanged 75.55 fills/month, holding time increased from 10.13 to 13.16 sessions, same-stock overlaps from 275 to 875 and peak slots from 211 to 283.

## Reproduction and provenance

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427` with backfill.py blob `c6891e563ddeae667ad06c8504380e13965ebbe4`. R-010 reference `7324b43356c94e70cf088bb323b78cf8b0d07b00`, replay.py blob `9615fc27da6bdbcc6dab3e9178ddcaa713c3723f`. One [public snapshot job](https://github.com/meskalinas23/stock-screener/actions/runs/52368966344/job/161979918904) at `2eae749840cec1ba34fca6f9519ea17bb6fd5024` ran `python -u research/R-013/replay.py` with yfinance 1.9.0 and pandas 3.1.2. Yahoo Finance adjusted daily OHLCV, 2020-12-01 through 2026-12-18 inclusive. Frozen 503 symbols and 1520 calendar dates. Three attempts maximum per symbol, no universe refresh. [Manifest](manifest.csv) gives per-symbol normalized CSV hashes and coverage. Full vendor histories were ephemeral. Only the matched paths, original keys and coverage evidence are archived. Fresh downloads can change.

From this branch root with R-010 available locally, reproduce offline with Python 3.12 standard library. No acquisition required.

```bash
set -eu
prior=$(mktemp)
git show 7324b43356c94e70cf088bb323b78cf8b0d07b00:research/R-010/payload.txt > "$prior"
cd research/R-013
python3.12 audit.py "$prior"
sha256sum -c checksums.sha256
```

The audit checks R-010 payload and decoded rows, frozen calendar, encoded offsets, lengths, row counts and SHA-256 digests in payload.txt. Concatenate windows-*.txt in numeric order. After base64 and zlib decoding, each windows record holds a symbol, calendar runs (zero-based start, length), and base64 little-endian binary64 open/high/low/close tuples. Overlapping dates are stored once. Each key spans signal −19 through +20 inclusive. This permits independent checks of SMA20, ATR and both exits. Original OR triggers (EWM RSI, Bollinger or distance), volume, 260-bar warmup, 2:1 test on the original 5% close risk, historical vote with expiries abstaining, and same-close occupancy are inherited from the frozen reconstruction. Offline verification checks the original schedule exits but cannot re-screen the entire universe from partial windows.

## Paired design

Continuous starts 2022-12-13 (1008 sessions). Earlier ends before 2024-12-16, when recent continuous and separately reset (504 sessions) start. Reset development precedes 2026, validation reuses 2026. Enforce 25-session split and cutoff purges. The schedules overlap and must be analyzed separately.

Full and reset CSV parts use ticker, signal, side within schedule. The tr parts list 14 chronological true ranges from signal −13 through signal, each the maximum of high minus low and absolute high/low differences from previous close. ATR is their arithmetic mean. Only stop distance changes. From next open E use 5% of E or twice signal ATR below entry for longs and above for shorts. No recalculation, cap, sizing change or new opportunities. Preserve skipped opens past the fixed SMA20 target. Day one includes the auction. Adverse stop gaps use the open, other stops use the stop, dual touches stop first, targets use the fixed level even across favorable gaps, expiry uses day 20 close. Deduct 0.10 percentage points round trip. W/L/E/S denote target, stop, expiry and skipped. Loss is the negative part of net. Gap extra is excess adverse move in percent of entry.

[Metrics](metrics.csv) counts realized positives including expiries separately from target hits and W/(W+L). [Risk distributions](distribution.csv) give planned percent risk, gross reward/risk and net quantiles at floor((n−1)p). [Migration](migration.csv) gives baseline-to-ATR counts and net changes divided by all eligible keys. [Panels](tables.md), [changes](changes.csv) and [paired intervals](intervals.csv) group by signal date. Draw 12000 common samples of calendar months with replacement, including empty and partial months, seed 10013, percentile 95% intervals. Undefined ratios excluded with counts reported.

Same-stock overlaps include the previous exit day within each schedule. Peak simultaneous slots count entries before exits. Booked drawdowns aggregate daily net returns on signal or exit dates at 1% initial capital nominal per fill, starting at zero. These proxies ignore funding limits and mark-to-market paths. Wider stops raise risk at equal nominal size. Current-member survivorship, adjusted revisions, ideal auction fills, ambiguous daily sequencing, hypothetical liquidity, omitted additional slippage, borrow and financing, inherited schedule, correlated stock exposure and dependence across month boundaries limit inference. Multiple tests reuse these periods. No future holdout used. Research only, leave unmerged.
