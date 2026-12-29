# R-022 · Two successive adverse moves with a smaller second return

**Fails the predeclared screen.** Full target/fill rose 1.760 percentage points (paired 95% interval −1.348 to +4.348), short of +2 pp. Net-positive/fill rose 2.557 pp, and mean net/fill gained 0.736 pp. Net per original opportunity fell 0.191 pp [−1.023, +0.564]. Both booked drawdowns stayed within the 10% deterioration limit as the filter removed 74% of fills. Recent target/fill gained 1.520 pp and reused validation lost 0.326 pp. No support for promotion.

## Original next open → deceleration required

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 973|19.206 → 20.966|38.142 → 40.699|0.521 → 1.257|0.521 → 0.330|11.288 → 3.105|15.350 → 5.101
Earlier|Both|1271|1269 → 320|16.076 → 18.125|39.953 → 40.312|0.297 → 0.596|0.296 → 0.150|6.126 → 2.342|6.048 → 2.406
Recent|Both|2433|2433 → 653|20.838 → 22.358|37.197 → 40.888|0.638 → 1.580|0.638 → 0.424|11.288 → 3.105|15.350 → 5.101
Reset|Both|2447|2447 → 649|20.760 → 22.188|37.229 → 40.216|0.631 → 1.473|0.631 → 0.391|11.288 → 3.091|15.350 → 5.101
Development|Both|1281|1281 → 384|21.155 → 23.698|39.500 → 42.969|1.326 → 2.499|1.326 → 0.749|11.288 → 3.091|15.350 → 5.101
Validation|Both|1166|1166 → 265|20.326 → 20.000|34.734 → 36.226|-0.133 → -0.012|-0.133 → -0.003|4.928 → 1.773|4.624 → 1.642

Full targets/stops/expiries moved from 711/2118/873 to 204/536/233. Target per eligible fell 19.20% → 5.51%. Profitable expiries fell 701 → 192. The 2729 excluded fills included 507 targets and 509 profitable expiries, contributing +0.191 pp per original opportunity. Fills per month fell 75.55 → 19.86 while inclusive holding rose 10.13 → 10.23 sessions. Long target/fill rose 22.36% → 25.51%, but long net per eligible fell 1.344% → 0.645%. Short target/fill fell 13.03% → 12.43% and retained shorts averaged −1.061% net.

## Eligibility and precision

For consecutive adjusted closes A, B, C ending at signal close, compute previous return B/A − 1 and current return C/B − 1 as exact fractions of the stored binary64 prices. Multiply each by −1 for longs and +1 for shorts so adverse moves are positive. Require previous adverse magnitude strictly above current and current strictly above zero. Margin is previous minus current. No opening or forward data enters this decision. A separate cross-product check on the exported closes agreed for all 6151 keys.

Full passed/failed 973/2731, including two original skips among failures. In priority order, failures comprised 10 flat cases, zero equal nonflat returns, 1237 with a favorable move and 1484 accelerating adverse moves. Reset passed/failed 649/1798 with 5 flat, zero equal nonflat, 833 favorable and 960 accelerating. No missing, invalid or floating-point classification discrepancies.

Closest nonzero deceleration margin in both schedules was LEN on 2026-03-10 at −0.00004970086 in decimal return units. Closest nonzero current adverse move was STX on 2025-09-16 at +0.00004724707. Previous move was nearest zero on MSCI 2023-04-25 (−0.00001831822 full) and CBOE 2026-09-17 (+0.00003710377 reset).

## Reproduce offline

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 evidence](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with the evidence commit locally available, use Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-022
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five ledgers and metrics. Verified offsets, lengths, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, original fills and exits and 42 control panels. Preserved IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high.

Frozen 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions. Original OR triggers, historical and 2:1 gates and same-close occupancy remain fixed. No unlocked opportunities.

Retain next open, 5% actual-fill stop, fixed signal SMA20, adverse gaps at open, stop first on dual touches, target at fixed level even on favorable gaps, twentieth session close expiry and 0.10 pp round trip. Blocked and skipped opportunities contribute zero. Adverse gaps fell 305 → 70 with no dual touches.

Full and reset CSV parts record all three dates and closes, decimal returns, exact margin, reasons and paired outcomes. [Counts](distribution.csv) separate failed masks from blocked fills. [Metrics](metrics.csv) includes blocked contributions and W/(W+L). W/L/E/S denote target, stop, expiry and skip. Inclusive same-stock overlaps fell 275 → 6. Peak slots fell 211 → 115 counting entries before exits. Signal and exit drawdowns book 1% initial-capital nominal per fill, ignoring funding and interim mark-to-market losses.

[Panels](tables.md), [changes](changes.csv) and [intervals](intervals.csv) use original signal months. Draw 12000 paired calendar-month samples with replacement including empty and partial months, seed 10022, percentile 95% intervals. Undefined ratios excluded with valid counts reported. Current-member survivorship, adjusted revisions, inherited schedule, ideal auction and fixed-level liquidity, ambiguous daily paths, omitted additional slippage, financing and borrow, correlated overlapping exposure, cross-month dependence and repeated testing limit inference. Future holdout untouched. Research only, leave unmerged.
