# R-014 · Signal-day close in the favorable half

**Fails the predeclared screen.** Target/fill fell 0.385 pp (paired 95% interval −3.170 to +2.973), missing the +2 pp requirement. The net-positive fraction fell 3.901 pp and net per original opportunity fell 0.456 pp. Both drawdowns stayed within the 10% relative deterioration limit as fills declined 76%. The recent continuous sample lost 1.339 pp in target/fill. Reused validation gained only 0.899 pp while positive/fill fell 3.714 pp. No support for promotion.

## Control → favorable half

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 882|19.206 → 18.821|38.142 → 34.240|0.521 → 0.273|0.521 → 0.065|11.288 → 3.871|15.350 → 5.607
Earlier|Both|1271|1269 → 323|16.076 → 17.647|39.953 → 39.938|0.297 → 0.732|0.296 → 0.186|6.126 → 1.869|6.048 → 1.724
Recent|Both|2433|2433 → 559|20.838 → 19.499|37.197 → 30.948|0.638 → 0.009|0.638 → 0.002|11.288 → 3.871|15.350 → 5.607
Reset|Both|2447|2447 → 564|20.760 → 19.326|37.229 → 30.851|0.631 → -0.017|0.631 → -0.004|11.288 → 3.871|15.350 → 5.607
Development|Both|1281|1281 → 319|21.155 → 17.868|39.500 → 30.721|1.326 → 0.157|1.326 → 0.039|11.288 → 3.871|15.350 → 5.607
Validation|Both|1166|1166 → 245|20.326 → 21.224|34.734 → 31.020|-0.133 → -0.243|-0.133 → -0.051|4.928 → 1.577|4.624 → 1.575

Full targets/stops/expiries changed from 711/2118/873 to 166/542/174. The excluded 2820 fills contributed +0.456 pp per original eligible, including 545 targets and 565 profitable expiries. Long target/fill fell 22.36% → 20.75%. Shorts rose 13.03% → 14.34% but averaged −1.158% net per retained fill. Frequency fell from 75.55 to 18 fills/month. Mean holding time fell from 10.13 to 9.02 sessions.

## Reproduce offline

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 source archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with that commit locally available, use Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-014
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input checksums](inputs.sha256) cover the frozen calendar, payload, four window files, five ledger parts and metrics. Verified offsets, lengths, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted daily bars across 454 stocks, 6151 schedule keys and all 42 original control panels. IP 2023-01-20 and DOC 2023-10-04 closes remain one binary64 step above high. Neither is a signal bar. No missing or invalid required windows.

## Timing and precision

Use only the signal bar for eligibility. Require high above low and compare close strictly above (long) or below (short) the binary64 midpoint low + (high − low)/2. No clipping, explicit rounding or tolerance. Full passed/failed 882/2822 with three ties. Reset 564/1883 with two ties. No flat bars. Exact rational checks on stored binary prices flag one shared short, CEG 2026-10-06. Its mathematical midpoint lies half a binary64 step above close. The prescribed expression yields 299.94219970703125, equal to close, so it fails in both schedules. The descriptive location 0.4999999999999985 never determines eligibility. GEN 2023-11-22 and CDNS 2025-03-11 are exact ties.

Frozen universe of 503 current symbols through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent and separately reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains the 25-session split and cutoff purge (41 and 68 exclusions plus 84 unresolved). Fixed OR triggers, original 2:1 and historical gates, same-close occupancy and keys remain inherited. No unlocked signals. LLY and CNC remain unfilled. Original fills use next open, fixed signal SMA20, 5% stop, adverse open gaps, stop first on ambiguous bars, 20th session close expiry and 0.10% round trip. Future bars only verify outcomes. Rejections and skips contribute zero per original eligible.

Full and reset CSV parts contain mask reasons and paired outcomes. W/L/E/S denote target, stop, expiry and skip. [Metrics](metrics.csv) includes blocked opportunities, decided W/(W+L), net signs including expiries and inclusive same-stock overlaps (275 → 37 full). Peak concurrent slots count entries before exits (211 → 68). Booked drawdowns sum nominal 1% initial-capital positions by signal or exit day from zero P&L. These proxies ignore funding constraints and interim mark-to-market losses.

[Panels](tables.md), [location quantiles](distribution.csv), [changes](changes.csv) and [paired intervals](intervals.csv) group by signal period and side. Percentile intervals use 12000 resamples of common calendar months with replacement including empty and partial months, seed 10014. Undefined ratios excluded with valid counts recorded. Current-member survivorship, adjusted revisions, inherited screening, hypothetical auction liquidity, daily path ambiguity, omitted extra slippage, financing and borrow, correlated overlapping stocks and cross-month dependence limit inference. Repeated historical comparisons are exploratory. Future holdout untouched. Research only, leave unmerged.
