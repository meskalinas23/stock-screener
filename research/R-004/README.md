# R-004 — Excluding shorts on fixed historical opportunities

**The full-sample next-open estimate meets the numerical screen, but the recent results do not confirm a two-point gain.** The four-year target rate rose 3.156 percentage points. Net per original opportunity rose 0.369 points and both drawdown increases were below 10% relative. The lower interval bound for the target improvement is only 0.764 points. Reset and validation gains fell below two points and their intervals include losses. Long-only validation was essentially flat at +0.0027% per fill. Keep this as an exploratory candidate for an untouched holdout only. No promotion.

## Primary next-open results

All directions → long only. Returns, target rates and drawdown proxies in percent. Period membership follows signal date.

Period | Eligible | Fills | Target/fill | Net/fill | Net/eligible | Signal DD | Exit DD
---|---:|---|---|---|---|---|---
Full | 3703 | 3701 → 2450 | 19.211 → 22.367 | 0.521 → 1.346 | 0.521 → 0.890 | 11.291 → 12.114 | 15.352 → 16.340
Earlier | 1270 | 1268 → 695 | 16.088 → 21.583 | 0.297 → 1.775 | 0.297 → 0.971 | 6.122 → 2.486 | 6.048 → 3.974
Recent continuous | 2433 | 2433 → 1755 | 20.838 → 22.678 | 0.638 → 1.176 | 0.638 → 0.848 | 11.291 → 12.114 | 15.352 → 16.340
504 reset | 2447 | 2447 → 1765 | 20.760 → 22.663 | 0.631 → 1.167 | 0.631 → 0.842 | 11.291 → 12.114 | 15.352 → 16.340
Reset development | 1281 | 1281 → 988 | 21.155 → 23.482 | 1.325 → 2.083 | 1.325 → 1.606 | 11.291 → 12.114 | 15.352 → 16.340
Reused validation | 1166 | 1166 → 777 | 20.326 → 21.622 | −0.133 → 0.003 | −0.133 → 0.002 | 4.928 → 3.532 | 4.624 → 4.129

Full sample | Skips | Target/stop/expiry | Target/eligible | Decided win | Net positive | Fills/month | Overlaps
---|---:|---|---:|---:|---:|---:|---:
All | 2 | 711/2118/872 | 19.201 | 25.133 | 38.152 | 75.53 | 275
Long only | 1253 | 548/1350/552 | 14.799 | 28.872 | 41.837 | 50.00 | 217

Removing 1,251 shorts avoided 864 negative fills but lost 387 positive ones. Their summed net was −1,367.815 percentage points. This raises the retained sum from 1,929.583 to 3,297.398 points while reducing frequency 33.80% and losing 163 target hits. The probability of a target per original opportunity **fell 4.402 points**. Validation net-positive frequency per fill also slipped from 34.734% to 34.620%.

## Long minus all, paired 95% intervals

Percentage-point changes with paired monthly percentile ranges. Month counts include empty months.

Period | Months | Target/fill | Net/fill | Net/eligible
---|---:|---|---|---
Full | 49 | +3.156 [0.764, 5.566] | +0.825 [0.107, 1.550] | +0.369 [0.090, 0.722]
Earlier | 25 | +5.494 [1.422, 9.355] | +1.478 [0.350, 2.690] | +0.675 [0.059, 1.417]
Reset | 25 | +1.903 [−0.745, 4.366] | +0.536 [−0.217, 1.257] | +0.211 [−0.036, 0.526]
Validation | 12 | +1.296 [−0.521, 3.105] | +0.135 [−0.210, 0.526] | +0.134 [−0.182, 0.482]

12,000 resamples with replacement of calendar signal months, seed 4004 reset per panel, same month draws for both arms. Ratios recomputed from summed counts and returns. Intervals use sorted positions 301 and 11,700 (one-based). Month clustering allows correlated trades within months but misses dependence across months. Selection after seeing R-003, multiple comparisons and 12 validation months limit inference. These are intervals for changes, not proof of absolute profitability.

## Risk, reversals and sensitivity

Full signal and exit DD worsened by 0.823 and 0.987 points (+7.29% and +6.43% relative). **Above 10% deterioration** occurred in partial December 2022 (signal +0.050 points, +32.74%) and 2024 (signal +0.215, +10.60%, exit +0.520, +26.85%). Close also breaches in partial 2022 signal and 2024 exit. Both runs show these warnings. Full 2022 net/eligible fell 0.202 points on just 31 opportunities. The reset December 2024 slice also reversed (−0.188 points). In 2023 net/eligible changed sign from −0.689% to +0.337%. The annual improvement weakened from +0.312 points in 2025 to +0.134 in 2026.

Drawdown is peak-to-trough on cumulative daily net sums times 0.01 (fixed 1% of initial capital per fill), booked by signal or actual exit date within each signal cohort. No compounding, financing, leverage model or mark-to-market. Counting entries before same-day exits gives up to 211 concurrent slots in both arms. The proxy can exceed available cash. No capital was assumed available to fund excess slots and no portfolio return is claimed. Same-ticker overlap counts use inclusive exit dates within the original schedule and across calendar boundaries.

Secondary signal-close full sample shows 19.309% → 22.227% targets and +0.280% → +0.604% per eligible. Second replay next-open gain is +3.147 points and +0.368 per eligible, with 2,451 retained fills. Its 3,703 keys share 3,702 with primary, exchanging IVZ short for EXPE long. Replays were never pooled.

## Scope and reproduction

Frozen strategy `21d99432958f836a54cce92f23eb98af24da1427`. Assignment queue blob `a57bad526ad1cc6b01548fc010f50665431ae391`. R-003 evidence `12c9351c5781da6eb50bee1e078950d8b5d06880`. Run from the PR root with Python 3.12 and the R-003 commit available locally. No network or packages required.

```sh
evidence=$(mktemp -d)
for f in run0.txt run1.txt trades0.csv; do
  git show 12c9351c5781da6eb50bee1e078950d8b5d06880:research/R-003/$f > "$evidence/$f" || exit 1
done
python research/R-004/direction.py "$evidence"
```

The script pins SHA-256 for all three files, checks all six compressed payloads against embedded digests, and matches all 6,150 decoded primary schedule rows, including both returns and overlap flags, exactly to CSV. Row SHA-256 values are `be281e68802cba42a5548d100be44e8f8faac69702abbd327a8aa24ab5a1f6e8` and `a2c8a5538539c51166a7be8dac38cfa1ed1a53bb1c15e51628c193896b2c49d9`. Independent CSV aggregation confirmed full open counts, net/eligible and both drawdowns.

[Metrics](metrics.csv) include both runs, entry timings, all splits and calendar years. Excluded rows describe the removed short contribution on the common denominator. W/L/E mean target, stop and expiry. Positive and negative refer to actual net signs including expiries. Decided excludes expiries. [Changes](changes.csv) give absolute and relative differences and risk flags. [Intervals](intervals.csv) include valid draw counts. Blank ratios have zero denominator.

The 1,008-session continuous schedule spans 2022-12-13 through 2026-12-18. Earlier ends 2024-12-13. Recent and independently reset 504 start 2024-12-16. Reset development ends 2025-12-31, reused validation starts 2026-01-01. Count each touched calendar month including partial and purged months. December 2024 occurs in both halves. Do not sum overlapping panels. Preserve 25-session eligibility and purge, original 20-session exits, fixed signal SMA20, 5% stops, stop-first ordering, adverse gaps at open and 0.10% round-trip cost. No replacement signals, rescheduling, additional prices or later holdout. Excluded shorts and existing skips earn zero per eligible and do not count as fills.

The original adjusted Yahoo history screened 500 of 503 end-date constituent symbols. Missing historical failures may inflate longs and penalize shorts. Historical constituents could narrow or reverse the gap. Raw bars are unavailable to independently confirm prices or eligibility. Same-close uses complete closing data and next open assumes ideal fills. Borrow costs, slippage, earnings gaps beyond observed bars and intraday ordering remain unresolved. No live changes.
