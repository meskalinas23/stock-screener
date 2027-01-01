# R-008 — One unresolved position per ticker

**The rule eliminated overlaps but failed the performance screen.** Four-year target/fill fell 0.739 percentage points. The paired 95% interval [−1.839, +0.239] falls short of the required +2 points. Positive frequency and net per original opportunity also declined. Retain the original comparison for research. Overlapping trades remain a limitation of that comparison, and these results do not justify assuming they are executable.

## Full next-open results

Measure | Original | One position per ticker
---|---:|---:
Eligible / filled / skipped | 3704 / 3702 / 2 | 3704 / 3444 / 260
Target / stop / expiry | 711 / 2118 / 873 | 636 / 1999 / 809
Target per fill | 19.206% | 18.467%
Target per original eligible | 19.195% | 17.171%
Decided target rate | 25.133% | 24.137%
Actual positive per fill | 38.142% | 37.224%
Mean target / stop | +13.367% / −5.421% | +13.250% / −5.420%
Mean positive / negative | +9.700% / −5.138% | +9.487% / −5.140%
Net per fill | +0.521% | +0.305%
Net per original eligible | +0.521% | +0.283%
Fills/calendar month | 75.55 | 70.29
Average holding sessions | 10.13 | 10.13
Overlap flags / peak slots | 275 / 211 | 0 / 192
Signal / exit DD proxy | 11.291% / 15.352% | 10.963% / 14.790%

The rule removed 6.97% of fills. The 258 blocked trades across 170 tickers had 75 targets, 119 stops and 64 expiries. Of these, 130 finished positive and 128 negative. Their mean was +3.409% and their summed contribution was +879.644 percentage points, or +0.2375 points per original opportunity. Blocked longs contributed +952.931 points across 203 fills and blocked shorts −73.287 across 55. The blocked outcomes are descriptive, unknown at the opening decision.

The signal-date proxy declined 0.328 points (2.91% relative) and exit-date proxy declined 0.563 points (3.66% relative). No panel exceeded the 10% deterioration threshold. Holding fewer positions reduces exposure, yet the candidate still demanded up to 192 nominal 1% slots. Neither series represents a cash-constrained portfolio.

## Occupancy audit

Schedule | Prior original positions, one / two | Blocked same / opposite | Blocker exits that day | Original overlap retained | Accepted overlaps
---|---:|---:|---:|---:|---:
Full | 269 / 6 | 258 / 0 | 49 | 17 | 0
504 reset | 194 / 3 | 190 / 1 | 33 | 6 | 0

Process each schedule independently by ascending actual opening session, then ticker, signal date and side. No same-ticker opening collisions occurred. At the opening decision the only position state used is whether the latest accepted trade for that ticker had already exited strictly before that date. Even a same-day gap exit does not free the ticker at that open. A rejection never extends the lock. Existing skips remain skips. Each candidate fill retains the original quote, exit, status and net. No replacement signals or other filters.

The original full schedule had 275 flagged entries. Seventeen remained eligible because earlier skipped positions could no longer block them. For example, AIG on 2023-03-17 was free because its last accepted trade exited March 15. In the reset schedule the sole opposite-side block was TSLA on 2025-01-03, a long blocked by the short opened 2024-12-17. Reset removed 191 trades (66 targets, 85 stops, 40 expiries, 103 positive and 88 negative), contributing +0.327 points per original eligible.

## Paired differences with 95% calendar-month intervals

One position minus original, in percentage points. Changes in net per eligible include skips at zero.

Period | Fills | Target/fill | Positive/fill | Net/fill | Net/eligible
---|---|---|---|---|---
Full | 3702 → 3444 | −0.739 [−1.839, 0.239] | −0.917 [−2.371, 0.306] | −0.216 [−0.516, 0.034] | −0.237 [−0.637, 0.053]
Earlier | 1269 → 1200 | +0.091 [−0.530, 0.679] | −0.119 [−0.931, 0.644] | −0.074 [−0.211, 0.060] | −0.086 [−0.294, 0.080]
Recent continuous | 2433 → 2244 | −1.142 [−2.524, 0.192] | −1.368 [−3.280, 0.397] | −0.290 [−0.677, 0.070] | −0.317 [−0.880, 0.095]
504 reset | 2447 → 2256 | −1.168 [−2.538, 0.151] | −1.414 [−3.307, 0.320] | −0.301 [−0.686, 0.053] | −0.327 [−0.886, 0.082]
Reused 2026 validation | 1166 → 1096 | −0.253 [−0.811, 0.374] | −0.245 [−0.948, 0.422] | −0.035 [−0.150, 0.090] | −0.025 [−0.152, 0.112]

Target/fill improved slightly earlier but deteriorated recently. Continuous 2023 gained 0.554 points in target/fill and 0.070 in net/eligible. Both fell in 2024–26, especially 2025 (−2.097 and −0.616 points). Reused validation target/fill fell from 20.326% to 20.073% and net/fill from −0.133% to −0.168%. Net intervals include zero. No independent confirmation or promotion.

## Reproduction and evidence

Frozen comparison `21d99432958f836a54cce92f23eb98af24da1427`, assignment blob `46654bd96289e10c46940d4a4f76a6b23cc85138`. Original next-open data from [R-006](https://github.com/meskalinas23/stock-screener/pull/7) at `6bf42c6f715408e74619a710cb9066c7f2950f4e`. From the PR checkout with that commit available locally, use Python 3.12 standard library with assertions enabled.

```sh
src=$(mktemp -d)
for file in frozen.json payload.txt full_open.csv reset_open.csv; do
  git show 6bf42c6f715408e74619a710cb9066c7f2950f4e:research/R-006/$file > "$src/$file" || exit 1
done
python research/R-008/occupancy.py "$src"
```

[Input SHA-256 values](inputs.sha256) include payload `70916d84421b46d637588e8276aa781986756dd2a654e5425b7137652b9b69ec`. Decoded rows SHA-256 `2a30d8b73139ad7e0b2f88b540982bc139ac6dc8a0ba643484bd46a88cf9904d`. Checks cover embedded lengths and hashes, 503 symbols, 1,520 sessions, unique keys, quotes, original stops, targets, statuses, dates, exit prices and net arithmetic. Only original open outcomes are used. Archived overlaps are checked after generating decisions. An independent active-position calculation matched both schedules' fill, block, target and net/eligible results. A second offline run reproduced all CSV and table hashes.

[Full](full.csv) and [reset](reset.csv) include chronological masks and last accepted positions. The prior exit date is an audit field. Only its strictly-earlier flag is needed at decision time. [Block counts](blocks.csv), [metrics](metrics.csv), [changes](changes.csv), [intervals](intervals.csv) and [tables](tables.md) cover periods, calendar years and side. Blocked rows in metrics attribute excluded outcomes on the common denominator. W/L/E mean target/stop/expiry, decided excludes expiry and positive uses actual net sign including expiry. Empty cells are undefined or inapplicable.

Continuous 1,008 exchange sessions begin 2022-12-13 and end 2026-12-18. Earlier ends 2024-12-13. Recent carries existing occupancy into 2024-12-16, reset starts flat that day. Development and reused validation split reset at 2026-01-01. Preserve 25 subsequent sessions within the split and cutoff. Signal date determines panels, with state carried across reporting boundaries. Partial and empty signal months count. Panels overlap.

Resample whole signal calendar months with replacement 12,000 times using seed 8008 per panel. Apply the same sampled months to both fixed sequences and recompute ratios of pooled counts and net sums. Central percentile ranges use valid draws. Full, earlier, reset and validation span 49, 25, 25 and 12 months. Single-month panels omit intervals. Cross-month dependence and correlated exposures remain.

DD is peak-to-trough on cumulative daily net sums times 0.01, booked at signal or exit, using 1% of initial capital per fill. Peak slots count entries before exits. No cash cap, compounding or mark-to-market. Inherited same-close scheduling may omit otherwise available opportunities. Fixed signal SMA20, 5% stop, adverse gaps at open, stop-first ambiguous bars, 20-session expiry and 0.10% round trip are unchanged. Current constituents omit delistings. Adjusted prices and intraday paths were not independently verified. Opening fills are idealized, with additional slippage, borrow, financing and cross-ticker capital constraints unresolved. Future holdout untouched.
