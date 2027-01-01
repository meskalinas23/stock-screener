# R-018 · Cap the fixed SMA20 target at gross 2R

**Fails the net return requirement.** Full target/fill rose 10.616 percentage points (paired 95% interval +8.756 to +12.429), clearing the +2 pp hurdle. Net positive/fill rose only 3.160 pp [1.969, 4.496]. Both drawdowns improved within the 10% deterioration limit. Net per original eligible fell 0.197 pp [−0.784, +0.299]. The interval includes zero, and the point estimate fails the required non-decrease. Earlier, recent and reset net per eligible all declined. Reused 2026 validation gained 0.196 pp [−0.091, +0.556]. No support for promotion.

## Original SMA20 → capped target

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 29.822|38.142 → 41.302|0.521 → 0.324|0.521 → 0.324|11.288 → 8.077|15.350 → 8.054
Earlier|Both|1271|1269 → 1269|16.076 → 26.084|39.953 → 42.080|0.297 → 0.157|0.296 → 0.157|6.126 → 5.207|6.048 → 5.279
Recent|Both|2433|2433 → 2433|20.838 → 31.771|37.197 → 40.896|0.638 → 0.412|0.638 → 0.412|11.288 → 8.077|15.350 → 8.054
Reset|Both|2447|2447 → 2447|20.760 → 31.712|37.229 → 40.907|0.631 → 0.407|0.631 → 0.407|11.288 → 8.077|15.350 → 8.054
Development|Both|1281|1281 → 1281|21.155 → 33.177|39.500 → 42.545|1.326 → 0.720|1.326 → 0.720|11.288 → 8.077|15.350 → 8.054
Validation|Both|1166|1166 → 1166|20.326 → 30.103|34.734 → 39.108|-0.133 → 0.063|-0.133 → 0.063|4.928 → 2.918|4.624 → 3.561

Full targets/stops/expiries moved from 711/2118/873 to 1104/2011/587. Profitable expiries fell from 701 to 425. More hits partly reflect a nearer finish line. Of 393 new hits, 286 replaced expiries and 107 replaced stops. These changes added 0.071 and 0.447 pp respectively per eligible. Smaller payouts on 572 original target winners cost 0.714 pp. Average target net fell 13.37% → 9.74%. Among the 731 exits advanced by at least one session, positive changes added 0.646 pp and negative changes cost 0.739 pp per original eligible.

Long target/fill rose 22.36% → 35.33% while net/fill fell 1.345% → 1.011%. Short target/fill rose 13.03% → 19.03% with mean net still negative at −1.020%. Frequency stayed 75.55 fills per signal month. Mean hold fell 10.13 → 8.61 sessions. Adverse stop gaps fell 305 → 282 and dual touches rose 0 → 3.

## Target calculation

Use the same next-open fill E. Set the long target to min(signal SMA20, 1.10 × E) and short to max(signal SMA20, 0.90 × E). Freeze immediately after the fill. Keep the stop 5% from E and nominal allocation fixed. A gross 2R target pays 9.9% after the 0.10 pp round trip. Costs and adverse gaps affect realized reward/risk. The original 2:1 gate applies at signal close. No new gate at open.

Full changed 3156 targets. Their average gross reward/risk fell from 3.091 to 2.000, and net/fill fell 0.728% → 0.497%. All 546 closer targets retained identical outcomes and averaged −0.676% net. Reset changed 2090 and retained 357. Neither schedule had binary64 equality. The closest full comparison was SLB 2024-08-07, absolute margin 0.00093362209671 price units. Reset was HPE 2025-03-04 at 0.00239793782542. An independent exact rational comparison against 10% of entry agreed on all cap decisions.

## Offline reproduction

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 evidence](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with that commit locally available, use Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-018
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five ledgers and metrics. Verified offsets, lengths, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, 6151 keys, all original fills and exits and 42 control panels. Preserved IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high.

Frozen 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions. Inherited OR triggers, historical gate and same-close occupancy stay fixed. Earlier exits unlock no new signals. Both original skips remain zero. Include entry session, stop first for dual touches, adverse gaps at open, target at fixed level even across favorable gaps and expiry at twentieth close.

Full and reset CSV parts give paired outcomes. Day is inclusive holding time. Margin is signed original target minus boundary in the trade direction. [Geometry](geometry.csv) separates changed and unchanged fills. Gains, losses and [migration](migration.csv) contributions divide net changes by all eligible keys. W/L/E/S denote target, stop, expiry and skip. [Metrics](metrics.csv) includes W/(W+L) and realized net signs. Inclusive same-stock overlaps fell 275 → 224. Peak slots fell 211 → 170 counting entries before exits. Signal and exit drawdowns book 1% initial-capital nominal per fill, ignoring funding and interim mark-to-market losses.

[Panels](tables.md), [changes](changes.csv) and [intervals](intervals.csv) use original signal months. Draw 12000 paired calendar-month samples with replacement including empty and partial months, seed 10018, percentile 95% intervals. Undefined ratios excluded with valid counts reported. Current-member survivorship, adjusted revisions, inherited schedule, ideal auction liquidity, immediate placement of fill-dependent targets, ambiguous daily sequencing, omitted extra slippage, financing and borrow, correlated overlapping exposures, cross-month dependence and repeated testing limit inference. Future holdout untouched. Research only, leave unmerged.
