# R-003 — Four-year coverage audit

**Earlier results were weaker.** Relative to the reset 504-session control, the added half reduced target hits per fill by 4.66 percentage points at close and 4.67 at next open. Mean net returns declined by 0.268 and 0.334 points. Full-period means were positive but both monthly intervals include zero. The next-open mean was negative in 2023 and reused 2026 validation. No evidence for promotion.

The largest direction difference was on shorts. Close target/fill fell from 16.57% in the reset control to 9.77% earlier, compared with 22.55% to 21.52% on longs. Full-period shorts lost 0.959% per close fill and 1.093% per open fill. Long means were positive but uncertain. Current membership can favor survivors, particularly penalizing historical shorts. The next interpretive question is how much of the direction gap reflects membership bias. No strategy changes or further tests here.

Period | Side | Entry | Fills | W/L/E | Target/fill % | Mean net % | Monthly 95% mean interval | Overlaps
---|---|---|---:|---|---:|---:|---|---:
Added | All | Close | 1270 | 206/685/379 | 16.220 | 0.095 | -0.901 to 1.033 | 0
Added | All | Open | 1268 | 204/672/392 | 16.088 | 0.297 | -0.981 to 1.734 | 80
Reset | All | Close | 2447 | 511/1461/475 | 20.883 | 0.363 | -1.030 to 1.679 | 0
Reset | All | Open | 2447 | 508/1454/485 | 20.760 | 0.631 | -1.130 to 2.610 | 197
Continuous recent | All | Close | 2433 | 509/1453/471 | 20.921 | 0.376 | -1.036 to 1.709 | 0
Continuous recent | All | Open | 2433 | 507/1446/480 | 20.838 | 0.638 | -1.133 to 2.629 | 195
Full | All | Close | 3703 | 715/2138/850 | 19.309 | 0.280 | -0.673 to 1.214 | 0
Full | All | Open | 3701 | 711/2118/872 | 19.211 | 0.521 | -0.727 to 1.926 | 275
Full | LONG | Close | 2452 | 545/1382/525 | 22.227 | 0.912 | -0.478 to 2.165 | 0
Full | LONG | Open | 2450 | 548/1350/552 | 22.367 | 1.346 | -0.523 to 3.240 | 217
Full | SHORT | Close | 1251 | 170/756/325 | 13.589 | -0.959 | -1.818 to -0.093 | 0
Full | SHORT | Open | 1251 | 163/768/320 | 13.030 | -1.093 | -1.866 to -0.324 | 58
Reset dev | All | Close | 1281 | 261/748/272 | 20.375 | 0.510 | -1.971 to 2.586 | 0
Reset dev | All | Open | 1281 | 271/729/281 | 21.155 | 1.325 | -1.888 to 4.329 | 125
Reset validation | All | Close | 1166 | 250/713/203 | 21.441 | 0.201 | -0.627 to 1.013 | 0
Reset validation | All | Open | 1166 | 237/725/204 | 20.326 | -0.133 | -0.886 to 0.489 | 72
Full 2022 | All | Close | 31 | 13/14/4 | 41.935 | 3.280 | — | 0
Full 2022 | All | Open | 31 | 13/14/4 | 41.935 | 3.189 | — | 0
Full 2023 | All | Close | 678 | 94/391/193 | 13.864 | -0.442 | -1.821 to 0.912 | 0
Full 2023 | All | Open | 678 | 86/394/198 | 12.684 | -0.689 | -2.009 to 0.560 | 42
Full 2024 | All | Close | 626 | 119/297/210 | 19.010 | 1.067 | -0.241 to 2.029 | 0
Full 2024 | All | Open | 624 | 124/280/220 | 19.872 | 1.754 | -0.119 to 3.468 | 41
Full 2025 | All | Close | 1202 | 239/723/240 | 19.884 | 0.277 | -2.250 to 2.440 | 0
Full 2025 | All | Open | 1202 | 251/705/246 | 20.882 | 1.130 | -2.150 to 4.161 | 120
Full 2026 | All | Close | 1166 | 250/713/203 | 21.441 | 0.201 | -0.627 to 1.013 | 0
Full 2026 | All | Open | 1166 | 237/725/204 | 20.326 | -0.133 | -0.886 to 0.489 | 72
Second reset | All | Close | 2446 | 511/1460/475 | 20.891 | 0.365 | -1.030 to 1.680 | 0
Second reset | All | Open | 2446 | 508/1453/485 | 20.769 | 0.633 | -1.128 to 2.613 | 197
Second full | All | Close | 3703 | 715/2137/851 | 19.309 | 0.281 | -0.673 to 1.214 | 0
Second full | All | Open | 3701 | 711/2117/873 | 19.211 | 0.522 | -0.728 to 1.927 | 275

## Reproduction and provenance

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`, queue blob `50fb4564d9369d865bf9755d28b04f559a12030b`, reviewed R-002 head `1c7cd70d2dd34f5a9369869cf79c7753b8ea2580`. R-000 archive evidence `cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98`. From a clean PR checkout with the R-001 commit fetched, use Python 3.12 standard library.

```sh
cd research/R-003
git show cc463e5c07a26d2aa44b6b18494fc0d0e29f787b:research/R-001/pairs.csv > pairs.csv
python audit.py pairs.csv
```

[Detailed metrics](metrics.md) include splits, years, direction and denominator changes. [Primary rows](trades0.csv) have schedule 0 for reset and 1 for continuous, W/L/E for target, stop and expiry, S for skipped. [Coverage](manifest0.csv) has per-symbol source hashes. [Differences](differences.csv) lists every unmatched key. The program reconstructs both sets of rows and manifests, validates counts, calendar, keys, exits and checksums, and regenerates tables. It writes derived files in the working directory. No market downloads or new workflow.

Two successful push runs on 2026-12-28, each with successful replay step and no uploaded artifacts. The original empty run query defaulted to pull_request. Explicit push lookup confirmed both SHA associations. The same research/R-002/study.py blob `1cbe0a39bf47ed5708285fd05d7c7e6cc438b599` ran via Python 3.14.4, pandas 3.1.2, yfinance 1.9.0 and exchange_calendars 4.13.4. The two text files retain only the five study record types from job logs, without timestamps. Each includes the original row, session and coverage SHA-256 digests. All six decompressed payloads matched lengths, counts and hashes.

- Primary [run 52242742266](https://github.com/meskalinas23/stock-screener/actions/runs/52242742266/job/161555740504), `d1f9ab1dad89d62f6be55b929c7f2330a1c48777`, run0.txt. Earlier start at 06:51:07 UTC breaks the coverage tie. Rows SHA-256 `be281e68802cba42a5548d100be44e8f8faac69702abbd327a8aa24ab5a1f6e8`.
- Check [run 52242831743](https://github.com/meskalinas23/stock-screener/actions/runs/52242831743/job/161556029372), `82f8639e3d5f3285381b37afa602ed0a22dd74d8`, run1.txt. Rows SHA-256 `a2c8a5538539c51166a7be8dac38cfa1ed1a53bb1c15e51628c193896b2c49d9`.

Same calendar and per-symbol bounds, but 402 of 503 bar hashes changed. Both full samples have 3,703 keys, 3,702 shared. Only primary has IVZ short 2025-07-10, only second has EXPE long 2023-03-17. EXPE March 13 close exit changed from March 24 to 15. BX January 26, 2023 next-open loss changed from −5.10% to −6.67% with exit a day later. Shared outcomes retained their labels. Reset differs only by the IVZ key plus small numeric revisions. Full means differ by about 0.001 point. Raw bars are unavailable to diagnose these discrepancies or independently verify touches, eligibility or source adjustments. Never pool the replays.

## Coverage and matching

Yahoo adjusted daily OHLCV, 1,520 XNYS sessions from 2020-12-01 through 2026-12-18. The calendar from November 2022 also matches independent weekday and holiday enumeration. There were 512 warmup sessions before 2022-12-13. The added 504 end 2024-12-13. Reset and continuous recent start 2024-12-16. Scan through the penultimate session, with the last fully eligible signal on 2026-11-12. The 25 subsequent sessions must fit before cutoff and cannot cross 2026-01-01 for development, last eligible 2025-11-24. No purge at the added/recent boundary. The full series includes 30 earlier close positions exiting on or after the reset date.

The original full list was unavailable. Both jobs used the same 503 Wikipedia S&P 500 symbols as retrieved 2026-12-28. All had data, 484 had all 1,520 bars. Every missing session precedes the first available bar by the unique-date filter and count identity. No internal gaps detected. Late listings, renames and spinoffs cannot be disentangled from truncated vendor history. Delisted nonmembers are absent. FDXF (144 bars), HONA (131) and VYLR (56) failed the 285-bar minimum. 500 stocks screened in each horizon. Minimum 260 prior observations, so five continuous signals (three added) and two reset signals had fewer than 345 observations including signal day. No additional exclusions imposed.

Schedule | Possible ticker-days | Occupied | Scanned | Before gate | Passed | Unresolved | End purge | Split purge | Eligible
---|---:|---:|---:|---:|---:|---:|---:|---:|---:
Reset | 250497 | 24170 | 226327 | 12102 | 2640 | 84 | 68 | 41 | 2447
Full | 498804 | 37685 | 461119 | 18848 | 3896 | 84 | 68 | 41 | 3703

Possible excludes the final day and initial warmup (749 reset and 2,113 full ticker-days below 260 among screened names). Reset versus continuous recent has 2,423 shared keys with identical fills and returns, 24 reset-only and 10 continuous-only through 2025-01-22. The 1,270 earlier keys plus 2,433 continuous recent form the full sample.

Of 2,400 R-001 archived keys, 2,333 match reset. All 437 original signal symbols were in the universe. Eleven of 67 archive-only keys fall after November 12, 2026. Of 114 new keys, 67 precede the first archived signal on December 20, 2024. The other 56 missing and 47 new keys cannot be uniquely attributed across scheduling cascades, history revisions, membership and warmup. All shared close statuses and exits agree within 0.000046 percentage point of net return. Next-open status agrees but VTRS March 13, 2025 changed exit, maximum absolute difference 0.22224 point. Archived validation close/open means +0.169/−0.157% versus +0.201/−0.133% reconstructed. These are different cohorts.

## Rules and limitations

Static comparison to frozen backfill and R-001 replay found the same RSI7, 20-day two-standard-deviation bands, 6% SMA distance alternatives, rolling mean volume ≥300,000, minimum 2:1 reward/risk and 50% rounded win gate. The trailing 345-bar gate uses fresh RSI crossings and close-only resolutions, excluding expiries. Its latest possible resolution is one bar before decision. No forward outcome in the gate was evident. Gate observations may overlap. Prices and membership can contain retrospective information.

Same-close requires complete closing data. Diagnostic enters at ideal next open unless the fixed signal SMA20 has already been reached (CNC 2024-10-24 and LLY 2024-08-07 skipped). Both use mirrored 5% stops from entry, 20 post-signal bars, stop first on ambiguous bars, adverse gaps at open, target at level, expiry at close, 0.10% round trip. In the full sample 358 close and 306 open returns fell below −5.100001%, consistent with gap risk but including possible expiries. No historical earnings filter, extra slippage, capacity or borrow model. Close scheduling blocks through exit. Open overlaps count entries through the last outstanding same-ticker exit, including across calendar groups. They remain in the matched diagnostic.

All return and rate columns are percentages. Skips contribute zero per eligible. Decided excludes expiries. Average W/L uses outcome labels. Sum is additive percentage points. DD is peak-to-trough of cumulative daily sums of net percentage returns divided by 100 on signal date, equivalent to fixed 1% allocations, without portfolio constraints or mark-to-market. Dates and months count active fills, frequency per active month. Intervals resample whole active signal months with replacement 3,000 times, seed 3003, using percentile endpoints. One month yields no interval. Months may be dependent, intervals are marginal and unadjusted for multiple comparisons. Partial 2022 and 2026, older historical stress data and reused validation do not establish prospective performance. Future holdout untouched.
