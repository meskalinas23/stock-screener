# R-007 — Limit-on-open at the prior signal close

**Retain the original baseline.** The limit missed the required two-point target improvement. Full target/fill fell 0.174 percentage points and the 95% paired interval includes both improvement and deterioration. Development gained 4.102 points, but reused 2026 validation lost 4.277 points. Better full-period returns per fill and smaller drawdowns came with 52.59% fewer trades. This historical screen fails.

## Full continuous comparison

Measure | Original next open | Limit-on-open
---|---:|---:
Eligible / fills / skips | 3704 / 3702 / 2 | 3704 / 1755 / 1949
Target / stop / expiry | 711 / 2118 / 873 | 334 / 957 / 464
Target per fill | 19.206% | 19.031%
Target per original eligible | 19.195% | 9.017%
Decided target rate | 25.133% | 25.871%
Net positive per fill | 38.142% | 40.684%
Average positive / negative | +9.700% / −5.138% | +10.805% / −5.146%
Average target / stop | +13.367% / −5.421% | +15.576% / −5.435%
Net per fill | +0.521% | +1.344%
Net per original opportunity | +0.521% | +0.637%
Fills/calendar month | 75.55 | 35.82
Average holding sessions | 10.13 | 10.60
Same-ticker overlaps / peak slots | 275 / 211 | 139 / 190
Signal / exit drawdown proxy | 11.291% / 15.352% | 5.187% / 6.497%

The 1,947 cancellations removed 698 profitable and 1,249 losing fills, including 377 targets, 1,161 stops and 409 expiries. Their combined −429.001 percentage points account for the +0.116 point gain per original opportunity. The effect differs by direction. Cancelled longs contributed +251.525 points, cancelled shorts −680.527. Long net per eligible fell from +1.344% to +1.242% even though mean per long fill rose to +2.644%. Short net per eligible improved from −1.093% to −0.549% by reducing exposure while retained shorts still lost 1.140% per fill.

Signal-date drawdown fell 6.103 points (54.06% relative), exit-date drawdown 8.855 points (57.68%). No side or period panel exceeded 10% relative deterioration. Reduced exposure alone can lower these proxies. Peak demand still reached 190 nominal 1% positions, exceeding cash capacity.

## Paired changes in percentage points, 95% monthly intervals

Period | Fills, original → limit | Target/fill | Positive/fill | Net/fill | Net/eligible
---|---|---|---|---|---
Full | 3702 → 1755 | −0.174 [−4.219, 3.786] | +2.542 [−2.539, 7.417] | +0.823 [−0.266, 1.934] | +0.116 [−0.285, 0.499]
Earlier | 1269 → 602 | −2.122 [−4.893, 0.244] | −1.415 [−5.518, 1.944] | +0.124 [−0.585, 0.801] | −0.097 [−0.704, 0.518]
Recent continuous | 2433 → 1153 | +0.844 [−5.034, 5.683] | +4.607 [−2.692, 10.640] | +1.188 [−0.395, 2.551] | +0.227 [−0.272, 0.714]
504 reset | 2447 → 1167 | +0.662 [−5.170, 5.501] | +4.587 [−2.628, 10.518] | +1.178 [−0.390, 2.525] | +0.232 [−0.259, 0.716]
Development | 1281 → 681 | +4.102 [−4.014, 8.098] | +7.342 [−3.067, 12.344] | +1.927 [−0.310, 3.003] | +0.404 [−0.364, 1.112]
Reused validation | 1166 → 486 | −4.277 [−8.167, −1.007] | +0.040 [−4.775, 5.420] | −0.083 [−0.873, 0.712] | +0.043 [−0.555, 0.678]

In 2026 the target rate fell from 20.326% to 16.049%. Positive frequency was nearly unchanged (34.734% → 34.774%). Net per fill deteriorated from −0.133% to −0.215%. Taking 58.32% fewer trades reduced the loss per opportunity to −0.090%. Only 2025 improved continuous annual target/fill. A lower long entry can coincide with continuing selling pressure, or a higher short entry with continuing buying pressure. The fixed SMA20 is also farther from a better entry. Neither mechanism is isolated here.

## Gap audit

Signed gaps across all eligible keys, in percent. Quantiles use the lower observed rank.

Side | Better | Equal | Worse | P10 | Median | P90
---|---:|---:|---:|---:|---:|---:
Long | 1140 | 12 | 1301 | −2.913 | +0.072 | +2.865
Short | 587 | 16 | 648 | −1.529 | +0.034 | +1.620
Both | 1727 | 28 | 1949 | −2.395 | +0.050 | +2.478

The 28 exact equalities all filled. Of the 1,949 worse prices, two already skipped at or beyond the target (LLY 2024-08-07 and CNC 2024-10-24 signal dates). Neither original skip passed the limit. Reset had 1,153 better, 14 equal, 1,280 worse and no original skips.

## Reproduction

Frozen comparison `21d99432958f836a54cce92f23eb98af24da1427`. Queue blob `f99876e4575112a9aa2852679b300a7553404a30`. R-006 evidence [PR #7](https://github.com/meskalinas23/stock-screener/pull/7) at `6bf42c6f715408e74619a710cb9066c7f2950f4e`. From the PR root with that commit already available, run Python 3.12 standard library with assertions enabled.

```sh
src=$(mktemp -d)
for file in frozen.json payload.txt full_close.csv full_open.csv reset_close.csv reset_open.csv; do
  git show 6bf42c6f715408e74619a710cb9066c7f2950f4e:research/R-006/$file > "$src/$file" || exit 1
done
python research/R-007/auction.py "$src"
```

[Input SHA-256 manifest](inputs.sha256) covers all six files. Payload SHA-256 `70916d84421b46d637588e8276aa781986756dd2a654e5425b7137652b9b69ec`. Decoded rows SHA-256 `2a30d8b73139ad7e0b2f88b540982bc139ac6dc8a0ba643484bd46a88cf9904d`. The audit verifies all embedded lengths, hashes, frozen dates and 503 symbols, then matches both CSV entries and original target, stop, outcomes, exit dates, prices and return arithmetic by unique ticker/signal/side. Repeated offline aggregation reproduced identical files. Independent direct CSV price comparisons confirmed fill, target, positive counts and net per eligible for both schedules.

[Full keys](full.csv) and [reset keys](reset.csv) show the limit, observed auction quote, signed gap, decision and both open outcomes. [Tables](tables.md), [metrics](metrics.csv), [gaps](gaps.csv), [changes](changes.csv) and [intervals](intervals.csv) contain side, period and year breakdowns. Cancelled rows describe original fills removed, on the common denominator. Positive counts include profitable expiries. Decided excludes expiries. Blank ratios are undefined.

## Rules and limitations

The limit is fixed after signal close and before the auction. Signed gap = 100 × side × (open / signal close − 1), side +1 long or −1 short. Require an existing open fill and unrounded gap ≤0. Model the observed opening price on a pass. Otherwise cancel with zero return, no intraday retry. No newly unlocked signals, prior filters, close outcomes or halfway exits enter the candidate. Original signal-day SMA20, 5% stop, 20 post-signal sessions, adverse gap stops at open, stop-first ambiguous days and 0.10% round-trip cost remain unchanged.

Continuous 1,008 sessions from 2022-12-13 to 2026-12-18. Earlier ends 2024-12-13. Recent carries prior positions into 2024-12-16, reset starts flat that day. Development and validation split reset at 2026-01-01 with 25-session eligibility purge. Years follow signal date. Partial months count, including December 2024 in both halves. Panels overlap. No later prices consumed.

Bootstrap uses 12,000 paired samples of whole signal calendar months with replacement, seed 7007 per panel. Both arms share each draw including empty months. Recompute each ratio from pooled counts and sums. Central percentile intervals use valid denominators only. Full, earlier, reset and validation span 49, 25, 25 and 12 months respectively. Single-month panels have no interval. Serial dependence across months and reused periods limit inference.

Overlaps are recomputed separately through each arm's latest same-ticker exit inclusive, carrying across panel boundaries. Peak slots count entries before same-day exits. Drawdowns are cumulative daily net sums times 0.01 booked on signal or exit dates for fixed 1% initial nominal allocations, without mark-to-market, compounding or capacity enforcement. Correlated exposures can dominate. No portfolio return is claimed.

Adjusted historical quotes may differ from executable auction prints. Tick rounding, auction priority, partial fills, locates, borrow costs and extra slippage are unverified. Current membership excludes historical delistings. Frozen adjusted bars may reflect revisions and raw intraday paths cannot be checked. This is exploratory and requires a future untouched holdout before any promotion. No live changes.
