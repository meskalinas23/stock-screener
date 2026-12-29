# R-023 · Daily SMA20 target bounded at the opening fill

**Misses the net return requirement.** Full target/fill gained 27.904 percentage points (95% paired interval +25.088 to +31.008), clearing the +2 pp threshold. Net-positive/fill gained 8.374 pp [5.388, 12.442]. Both full drawdowns improved within the 10% deterioration limit. Net per original eligible slipped from 0.52090% to 0.51819% (−0.00270 pp, interval −0.506 to +0.625). The point estimate fails the non-decrease rule, with substantial uncertainty. Recent continuous gained 0.053 pp per eligible, while reused validation lost 0.073 pp and remained negative. No support for promotion.

## Fixed → daily target

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3702|19.206 → 47.110|38.142 → 46.515|0.521 → 0.518|0.521 → 0.518|11.288 → 5.547|15.350 → 7.272
Earlier|Both|1271|1269 → 1269|16.076 → 47.833|39.953 → 47.203|0.297 → 0.187|0.296 → 0.187|6.126 → 5.547|6.048 → 6.020
Recent|Both|2433|2433 → 2433|20.838 → 46.732|37.197 → 46.157|0.638 → 0.691|0.638 → 0.691|11.288 → 5.196|15.350 → 7.272
Reset|Both|2447|2447 → 2447|20.760 → 46.710|37.229 → 46.138|0.631 → 0.689|0.631 → 0.689|11.288 → 5.196|15.350 → 7.272
Development|Both|1281|1281 → 1281|21.155 → 50.585|39.500 → 50.273|1.326 → 1.502|1.326 → 1.502|11.288 → 5.196|15.350 → 7.272
Validation|Both|1166|1166 → 1166|20.326 → 42.453|34.734 → 41.595|-0.133 → -0.205|-0.133 → -0.205|4.928 → 3.311|4.624 → 4.499

Full targets/stops/expiries moved from 711/2118/873 to 1744/1913/45. Of the new target exits, 828 replaced expiries (+0.151 pp per original eligible) and 205 replaced stops (+0.631 pp). Changed payouts among the original 711 target hits cost 0.785 pp per eligible. Of these, 682 paid less by an average 4.269 pp and 13 paid more by 0.409 pp. Mean net target payout across all hits fell from 13.367% to 7.094%.

**A target hit can lose money.** Of 1744 full target exits, 28 lost money after costs, including 19 at entry for −0.10% net. Reset had 17 net-loss targets including 10 at entry. Profitable expiries fell from 701 to 6 in full. Long target/fill rose 22.36% → 50.14%, but mean net per fill fell 1.345% → 1.207%. Shorts rose 13.03% → 41.17% while still averaging −0.831% net.

## Timing and mechanics

Keep the archived signal SMA20 on entry day. Before each later session use math.fsum of the last 20 completed adjusted closes divided by 20, ending the previous session. Use the larger of entry and mean for longs, the smaller for shorts. Replace only between sessions. Never use that day's prices to set its target. The original 5% actual-fill stop remains fixed. Include entry day, prioritize stop on dual touches even across favorable gaps, execute adverse stop gaps at open and favorable targets at the daily limit. Expire at day 20 close. Deduct 0.10 pp round trip.

Full had 24129 update opportunities. Targets moved nearer 23958 times, farther 121 times and stayed unchanged 50 times. The entry bound altered 104 levels across 54 trades. Mean gross target distance declined from 14.48% of entry initially to 9.23% on the final active day. Nearer levels mechanically increase hit frequency. Outcomes changed on 1728 fills and remained identical on 1974, comparing exit day, price and status. Of those changed, 1520 exited earlier and 3 later. Average hold fell 10.13 → 7.52 sessions at 75.55 fills per signal month.

Adverse gaps fell 305 → 265 and dual touches rose 0 → 2. Among losing fills the 95th and 99th percentiles of absolute net loss rose 6.749% → 6.807% and 12.522% → 12.798%. Worst loss stayed 30.238%. Inclusive same-stock overlaps fell 275 → 274 and peak slots 211 → 210. Booked drawdowns at 1% initial-capital nominal per fill use signal or exit dates, ignoring funding and interim mark-to-market losses.

## Offline reproduction

Baseline `21d99432958f836a54cce92f23eb98af24da1427`. [R-013 evidence](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91`. From this branch root with that commit locally available, run with Python 3.12 standard library.

```bash
set -eu
src=$(mktemp -d)
git archive a5fb9f818bfdde91d6137008bd3b856b6383fc91 research/R-013 | tar -x -C "$src"
cd research/R-023
python3.12 audit.py "$src/research/R-013"
sha256sum -c outputs.sha256
```

[Input hashes](inputs.sha256) cover the frozen calendar, payload, four OHLC parts, five original ledgers and metrics. Verified offsets, lengths, counts and decoded SHA-256 for rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467` and windows `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Reconciled 88512 distinct adjusted bars across 454 stocks, 6151 keys, all original fills and exits and 42 control panels. Recomputed initial means matched archived targets exactly. Preserved IP 2023-01-20 and DOC 2023-10-04 closes one binary64 step above high.

Frozen 503 stocks through 2026-12-18. Continuous starts 2022-12-13 (1008 sessions), recent continuous and separate reset start 2024-12-16 (504). Reset development precedes reused 2026 validation. Schedules overlap. Each retains 25-session purges (41 split, 68 end) and 84 unresolved exclusions. Original OR triggers, historical and 2:1 gates and same-close occupancy remain fixed. Two original skipped opens remain zero. No unlocked signals.

Join full and reset CSV parts to path-0 through path-4 by ticker, signal and side. The 28023 distinct daily records cover 27831 full and 17455 reset active sessions through moving exit, storing identical shared paths once. W/L/E/S denote target, stop, expiry and skip. [Geometry](geometry.csv) includes payout changes on shared target hits and loss statistics at floor((n−1)p). [Migration](migration.csv) gives net changes per original eligible. [Metrics](metrics.csv) includes W/(W+L) and actual net signs.

[Panels](tables.md), [changes](changes.csv) and [intervals](intervals.csv) use original signal months. Draw 12000 paired calendar-month samples with replacement including empty and partial months, seed 10023, percentile 95% intervals. Undefined ratios excluded with valid counts reported. Current-member survivorship, adjusted revisions, inherited schedule, ideal opening and fixed-level fills, assumed timely overnight order replacement, daily ambiguity, omitted additional slippage, financing and borrow, correlated overlapping exposures, cross-month dependence and repeated tests limit inference. Future holdout untouched. Research only, leave unmerged.
