# R-009 — Preserving 2:1 gross reward/risk at the open

**Keep the original research comparison.** The opening limit missed the required two-point target uplift. Target/fill fell 1.082 percentage points, with a paired 95% interval of −2.244 to +0.099. Full net per original opportunity improved by 0.100 points, but its interval includes deterioration. Target hits and actual positive frequency both declined in reused 2026 validation. No promotion.

## Four-year next-open comparison

Measure | Original | Opening 2R requirement
---|---:|---:
Eligible / filled / skipped | 3704 / 3702 / 2 | 3704 / 3156 / 548
Targets / stops / expiries | 711 / 2118 / 873 | 572 / 1799 / 785
Target per fill | 19.206% | 18.124%
Target per original eligible | 19.195% | 15.443%
Decided target rate | 25.133% | 24.125%
Net positive per fill | 38.142% | 38.340%
Mean target / stop | +13.367% / −5.421% | +14.526% / −5.411%
Mean positive / negative | +9.700% / −5.138% | +10.151% / −5.131%
Net per fill | +0.521% | +0.728%
Net per original eligible | +0.521% | +0.620%
Fills/calendar month | 75.55 | 64.41
Average sessions held | 10.13 | 10.33
Same-ticker overlaps / peak slots | 275 / 211 | 247 / 203
Signal / exit drawdown proxy | 11.291% / 15.352% | 9.891% / 12.505%

The limit removed 546 fills (14.75%), including 202 profitable and 344 losing trades. These trades hit 139 targets, 319 stops and 88 expiries. They reached targets more often (25.46%) but earned only 8.60% on average when hitting one. Their −0.676% mean and −368.976 summed percentage points account for the apparent net gain from skipping them. A farther target can pay more while being harder to reach.

Longs lost 369 fills and target/fill fell from 22.36% to 21.47%, while net/fill rose from +1.345% to +1.696%. Shorts lost 177 fills and target/fill fell from 13.03% to 11.64%. Short net/fill worsened from −1.093% to −1.147% despite a smaller loss per original short opportunity. Signal DD fell by 1.400 points (12.40% relative) and exit DD by 2.847 points (18.55%). No panel breached the 10% relative deterioration threshold. Lower exposure can itself reduce these proxies.

## Paired differences and 95% monthly intervals

Opening limit minus original, in percentage points. Fills follow the original schedule in both arms.

Period | Fills | Target/fill | Positive/fill | Net/fill | Net/eligible
---|---|---|---|---|---
Full | 3702 → 3156 | −1.082 [−2.244, 0.099] | +0.198 [−1.139, 1.675] | +0.207 [−0.046, 0.507] | +0.100 [−0.040, 0.225]
Earlier | 1269 → 1078 | −1.975 [−2.870, −1.129] | −0.806 [−1.793, 0.052] | +0.028 [−0.131, 0.173] | −0.020 [−0.202, 0.186]
Recent continuous | 2433 → 2078 | −0.627 [−2.280, 0.926] | +0.724 [−1.191, 2.711] | +0.299 [−0.071, 0.707] | +0.162 [−0.012, 0.315]
504 reset | 2447 → 2090 | −0.617 [−2.256, 0.927] | +0.761 [−1.165, 2.737] | +0.302 [−0.068, 0.707] | +0.166 [−0.007, 0.318]
Reused validation | 1166 → 983 | −1.608 [−3.329, −0.161] | −0.451 [−1.919, 1.023] | +0.097 [−0.159, 0.339] | +0.103 [−0.146, 0.366]

Development target/fill gained 0.254 points, but 2026 validation fell from 20.326% to 18.718%. Validation positive frequency slipped from 34.734% to 34.283%. Mean per fill remained negative (−0.133% → −0.036%). Only 2025 improved target/fill among continuous calendar years. Net per eligible fell in the earlier half and improved in the recent half.

## Price and boundary checks

The signal-day SMA20 target T is fixed before the opening auction. Submit a hypothetical long limit at T/1.10 or short limit at T/0.90, inclusive. Model execution at the observed open E only on an original fill at or below the long ceiling or at or above the short floor. Otherwise cancel, with zero per original opportunity. No retry, later intraday execution, replacement signal or after-the-print market order. The two original skipped opens (LLY and CNC) remain skipped.

Gross planned R = side × (T/E − 1) / 0.05 where long is +1 and short −1. Unrounded limit comparison, direct ratio and exact decimal cross-products all agreed. No equality on either schedule. Full original fills split into 546 below and 3156 above, reset into 357 below and 2090 above. Thirteen full quotes were within one adjusted cent of the level, including four retained. The closest, SLB on 2024-08-08, opened at 40.22427175 above its 40.22342266 ceiling (1.999536R). Seven reset quotes were within a cent. These are descriptive distances only. Adjusted quotes may not correspond to tradable ticks.

Full distribution | P10 | Median | P90
---|---:|---:|---:
Original fills at signal close, gross R | 2.062 | 2.484 | 4.208
Original fills at opening quote, gross R | 1.918 | 2.501 | 4.330
Retained opening gross R | 2.118 | 2.665 | 4.560
Blocked opening gross R | 1.463 | 1.855 | 1.978
Retained realized net R | −1.020 | −1.020 | 2.598

The signed gap is 100 × side × (open / signal close − 1). All 546 cancellations had positive signed gaps, but 1,401 other positive gaps retained enough reward. The 1,727 negative and 28 flat gaps also passed. Realized R divides actual net percentage by 5. A 2R target pays only 1.98R net after the fixed cost if reached. Adverse gaps can lose more than 1R and expiries exit at the twentieth close.

## Reproduction and controls

Frozen strategy `21d99432958f836a54cce92f23eb98af24da1427`. Assignment blob `a16b6bc084e97554d884acc7d140fbdf437ec3fb`. Immutable [R-006 evidence](https://github.com/meskalinas23/stock-screener/pull/7) `6bf42c6f715408e74619a710cb9066c7f2950f4e`. From the PR root with the evidence commit available locally, run Python 3.12 standard library with assertions enabled.

```sh
src=$(mktemp -d)
for file in frozen.json payload.txt full_open.csv reset_open.csv; do
  git show 6bf42c6f715408e74619a710cb9066c7f2950f4e:research/R-006/$file > "$src/$file" || exit 1
done
python research/R-009/opening.py "$src"
```

[Input hashes](inputs.sha256) include payload SHA-256 `70916d84421b46d637588e8276aa781986756dd2a654e5425b7137652b9b69ec`. Rows SHA-256 `2a30d8b73139ad7e0b2f88b540982bc139ac6dc8a0ba643484bd46a88cf9904d`. Verified all embedded lengths and hashes, 503 symbols, 1,520 sessions, unique matched keys, original open quotes, targets, stops, dates, outcomes and net arithmetic. Independent reward-distance versus twice stop-distance checks reproduced fill, target, positive counts and net sums. Repeated aggregation reproduced output hashes. No new market data.

[Full keys](full.csv) and [reset keys](reset.csv) give exact inputs and masks. Retained fills inherit the original exit price. The order limit and actual quote are separate. Net R describes the original fill, with zero for original skips. [Tables](tables.md), [metrics](metrics.csv), [distributions](distribution.csv), [changes](changes.csv) and [intervals](intervals.csv) cover both directions, schedules, periods and years. Blocked metrics isolate removed outcomes on the common denominator. Decided omits expiry, positive counts include profitable expiries. Distribution quantiles use lower observed rank. Blank ratios are undefined or inapplicable.

Continuous 1,008 exchange sessions begin 2022-12-13 and end 2026-12-18. Earlier ends 2024-12-13. Recent carries prior positions into 2024-12-16 while reset starts flat that day. Development and validation split reset at 2026-01-01, preserving the 25-session purge. Signal dates determine groups. Overlapping panels cannot be summed. No other variants enter. Both arms keep the original 5% stop, adverse stop gaps at open, stop-first ambiguous days, fixed target, 20-session horizon and 0.10% round trip.

Use 12,000 paired calendar-month draws with replacement, seed 9009 reset per panel. Both arms share sampled months including empty and partial months, with ratios recomputed from pooled counts and sums. Central percentile intervals use valid draws. Full, earlier, reset and validation span 49, 25, 25 and 12 months. No single-month intervals. Serial dependence and prior historical selection remain.

Overlaps recomputed separately through each ticker's latest exit inclusive. Peak slots count entries before same-day exits. DD is peak-to-trough on cumulative daily net sums times 0.01, using fixed 1% initial-capital allocations booked at signal or exit. Peak demand of 203 slots exceeds cash capacity. No mark-to-market, compounding or funded portfolio claim. Cross-ticker dependence, inherited same-close scheduling, current-member survivorship, unverified raw price paths, auction priority and partial fills, slippage, borrow and financing remain unresolved. The future holdout remains untouched.
