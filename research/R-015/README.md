# R-015 · Five-session retest of the signal extreme

**Fails the primary requirement.** Target/fill fell 1.876 pp (95% paired interval −3.876 to +0.339), missing the required +2 pp. Recent continuous lost 1.298 pp and reused 2026 validation lost 3.069 pp [−5.777, −0.815]. Full positive/fill improved 1.406 pp and net per original eligible gained 0.243 pp [−0.091, +0.529]. Both booked drawdowns remained within the 10% relative deterioration limit. The higher average net return is uncertain, and earlier net per eligible declined. No support for promotion.

## Next open → resting limit

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 2741|19.206 → 17.329|38.142 → 39.548|0.521 → 1.032|0.521 → 0.764|11.288 → 10.144|15.350 → 11.067
Earlier|Both|1271|1269 → 914|16.076 → 12.910|39.953 → 38.731|0.297 → 0.332|0.296 → 0.238|6.126 → 4.481|6.048 → 4.339
Recent|Both|2433|2433 → 1827|20.838 → 19.540|37.197 → 39.956|0.638 → 1.383|0.638 → 1.039|11.288 → 10.144|15.350 → 11.067
Reset|Both|2447|2447 → 1840|20.760 → 19.511|37.229 → 40.163|0.631 → 1.395|0.631 → 1.049|11.288 → 10.144|15.350 → 11.067
Development|Both|1281|1281 → 965|21.155 → 21.554|39.500 → 43.834|1.326 → 2.461|1.326 → 1.854|11.288 → 10.144|15.350 → 11.067
Validation|Both|1166|1166 → 875|20.326 → 17.257|34.734 → 36.114|-0.133 → 0.219|-0.133 → 0.164|4.928 → 3.349|4.624 → 4.318

Full targets/stops/expiries changed from 711/2118/873 to 475/1536/730. Target per eligible fell 19.20% → 12.82%. Profitable expiries fell 701 → 609. Long target/fill fell 22.36% → 20.66%, short 13.03% → 11.25%. Retest mean net per fill was +2.142% long and −0.996% short.

The 961 missed trades included 320 original targets, 336 stops and 305 expiries, together worth +0.917 pp per original opportunity. Changes on filled trades contributed +1.160 pp. Two original skipped opens stayed skipped. Reset missed 607 with no original skips. Full fills fell from 75.55 to 55.94 per signal month.

## Execution

At signal close submit a buy at that day's adjusted low or short at its high. Cancel if the first open is already at or beyond the SMA20 target. Otherwise take the first qualifying open at its price or the first intraday touch at the limit, days 1–5 inclusive. A pre-entry target touch leaves the order pending. No replacement orders or rescheduling. Each actual entry sets a fixed 5% stop and keeps the original signal SMA20 and day 20 expiry. Subtract 0.10 pp round trip.

Of 2741 full fills, 896 occurred at open (890 strictly better than limit) and 1845 intraday. Daily counts were 2035, 341, 180, 110 and 75. Delay averaged 0.486 sessions versus next open. Signed improvement averaged 1.519% of control entry across fills, including unchanged prices. Mean holding rose 10.13 → 10.74 sessions. Adverse stop gaps fell 305 → 243.

For intraday fills, stop first at the stop price. Credit a same-day target only if the close confirms it after entry and the stop was untouched. Four intraday fills had unconfirmed favorable touches in each schedule. None received same-day target credit. No confirmed intraday targets. Opening fills and subsequent bars follow stop-first sequencing with adverse gaps at open and favorable exits at the exact target. Expiries use the twentieth post-signal close.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. Run offline from this branch root with the evidence commit locally available and Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-015
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five original ledgers and metrics. Checked lengths, offsets, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, 6151 schedule keys, all original fills and exits and 42 control panels. IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high remain unchanged. No execution tolerance.

Frozen universe of 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes 2026 validation. Each schedule retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions. Original OR triggers, historical and 2:1 gates and same-close occupancy are inherited. The two schedules share observations.

Full and reset CSV parts pair signal OHLC and both outcomes by ticker, signal and side. W/L/E/S denote target, stop, expiry and skip. [Migration](migration.csv) marks misses M separately and reports net changes per original eligible. [Execution](execution.csv) separates original skips, misses and unconfirmed touches. In [metrics](metrics.csv) ambiguous counts dual threshold touches, decided rate is W/(W+L), gaps are adverse stop gaps and skips include misses. Inclusive same-stock overlaps using actual fill dates rose 275 → 338. Peak concurrent slots rose 211 → 215 counting entries before daily exits. Signal and exit drawdowns book net on 1% initial-capital nominal per fill. Funding constraints and interim mark-to-market losses are outside these proxies.

[Panels](tables.md), [differences](changes.csv) and [intervals](intervals.csv) use original signal months. Draw 12000 paired samples with replacement including empty and partial months, seed 10015, percentile 95% intervals. Undefined ratios are excluded with valid counts recorded.

A resting order assumes overnight availability, first-open cancellation where required and full execution on touch. Auction timing may prevent cancellation, and queues, partial fills, liquidity and daily sequencing remain uncertain. Current-member survivorship, adjusted revisions, inherited scheduling, additional unmodeled slippage, borrow and financing, cross-stock and cross-month dependence and repeated historical comparisons limit inference. Future holdout untouched. Research only, leave unmerged.
