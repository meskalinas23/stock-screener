# R-006 — Halfway exits raised hit rates but reduced next-open expectancy

**Retain the baseline for comparison.** The primary four-year next-open sample easily exceeded the two-point target uplift and improved the net-positive rate. Both drawdown proxies fell. But the mean net return per original opportunity dropped 0.095 percentage points and the direction of the return effect varied by period. The predeclared screen fails. The return interval spans zero, so the size and even sign of the underlying effect remain uncertain.

### Full continuous next-open sample

Measure | Fixed signal SMA20 | Halfway
---|---:|---:
Eligible / filled / skipped | 3704 / 3702 / 2 | 3704 / 3702 / 2
Target / stop / expiry | 711 / 2118 / 873 | 1614 / 1816 / 272
Target per fill | 19.206% | 43.598%
Target per eligible | 19.195% | 43.575%
Decided target rate | 25.133% | 47.055%
Realized positive | 38.142% | 48.217%
Average target / stop | +13.367% / −5.421% | +6.827% / −5.403%
Average positive / negative | +9.700% / −5.139% | +6.478% / −5.208%
Net per fill | +0.52112% | +0.42644%
Net per eligible | +0.52084% | +0.42621%
Average bars / monthly fills | 10.13 / 75.55 | 6.63 / 75.55
Overlaps / peak slots | 275 / 211 | 241 / 173
Signal / exit DD | 11.291% / 15.352% | 5.138% / 6.338%

The closer level converted 302 stops and 601 expiries into targets. Only 373 additional trades finished positive, because 530 converted expiries were already profitable. No target failed to clear costs. No original positive trade turned nonpositive. The same two opens, LLY on 2024-08-08 and CNC on 2024-10-25, remained unfilled. Their signals were one trading session earlier. The schedule did not recycle released capacity.

Original → halfway | Count | Exited on earlier date | Change in summed net percentage points
---|---:|---:|---:
Target → target | 711 | 636 | −4787.681
Stop → target | 302 | 302 | +3715.063
Expiry → target | 601 | 586 | +722.117
Unchanged stops / expiries | 1816 / 272 | 0 | 0
Total fills | 3702 | 1524 | −350.501

The 711 original winners surrendered more than the two conversion groups gained. Across all pairs with lower returns, 5,465.393 points were forgone, including 5,038.338 on strictly earlier exit dates. Improved pairs gained 5,114.893. These sums have no portfolio interpretation. Median gross target distance fell from 2.501R to 1.251R. Realized net R at the 10th/50th/90th percentiles changed from −1.020/−1.020/+2.460 to −1.020/−0.455/+1.587.

### Paired differences in percentage points, with 95% calendar-month intervals

Period | Months | Target/fill | Positive/fill | Net/fill | Net/eligible
---|---:|---|---|---|---
Full | 49 | +24.392 [22.398, 26.411] | +10.076 [7.464, 13.189] | −0.095 [−0.825, 0.614] | −0.095 [−0.824, 0.614]
Earlier | 25 | +25.138 [21.134, 29.287] | +8.117 [6.358, 9.683] | −0.070 [−0.521, 0.349] | −0.070 [−0.519, 0.349]
Reset | 25 | +24.111 [21.811, 26.418] | +11.034 [7.192, 15.713] | −0.103 [−1.187, 0.943] | −0.103 [−1.187, 0.943]
Reused 2026 validation | 12 | +22.041 [19.330, 24.182] | +11.149 [7.767, 14.804] | +0.155 [−0.380, 0.732] | +0.155 [−0.380, 0.732]

Long net per fill fell from +1.345% to +0.950%. Shorts improved from −1.093% to −0.600% but remained negative. Earlier and continuous recent net/eligible changes were −0.070 and −0.108 points. Development lost 0.339 points. Reused validation improved from −0.133% to +0.023% across 1,166 fills, close to flat. Annual effects were positive in 2023 and 2026, negative in partial 2022, 2024 and 2025. The same-close descriptive comparison reversed the overall result (+0.280% → +0.374% per eligible). It cannot establish executable performance.

Full signal DD fell 6.153 points (54.50% relative), exit DD 9.014 points (58.71%). No combined-direction panel breached the 10% risk warning. Long-only reporting slices did breach on signal DD in partial December 2022 (open +0.090 points, +44.28%, close +0.075, +36.77%) and reset December 2024 (open +0.074, +58.94%). These are side breakdowns of the same test.

### Matched control and data quality

The 2026-12-28 12:29 UTC replay used Python 3.14.4. All 503 histories kept their bounds and bar counts. FDXF, HONA and VYLR were too short, leaving 500 stocks screened. Continuous scanned 461,106 available ticker-days, 3,897 passed the gate and 3,704 remained after 84 unresolved, 68 end and 41 split exclusions. Reset scanned 226,327 ticker-days with 2,640 passing and 2,447 eligible after the same exclusions.

The refreshed control matched all 3,704 continuous and 2,447 reset keys with identical outcome labels. 402 adjusted data hashes changed. No close exit date changed and maximum absolute close net revision was under 0.000066 points. Next-open exits changed on BX (2023-01-26 signal, continuous) and VTRS (2025-03-13, both schedules), maximum absolute revisions 1.571 points continuous and 0.223 reset. These are paired fresh measurements, not bit-identical prior data. Repeated offline aggregation reproduced all output hashes.

Decoded rows SHA-256 `2a30d8b73139ad7e0b2f88b540982bc139ac6dc8a0ba643484bd46a88cf9904d`. Manifest CSV SHA-256 `e572a26b7df093206ac568a3598da91b0635ddb20fb376f3f722e8cf1d367b27`. Study log subset payload.txt SHA-256 `70916d84421b46d637588e8276aa781986756dd2a654e5425b7137652b9b69ec`.

## Audit and reproduction

- Frozen all-direction baseline `21d99432958f836a54cce92f23eb98af24da1427`, assignment queue blob `c8973779d1d50099218e7a03620ab6892c1b29d2`. Prior [R-005 evidence](https://github.com/meskalinas23/stock-screener/pull/6) at `ed14e61ed65b06efed68a50c3b6f84d2731558cf`, replay blob `0e5e88c7bd7374adacb7f77fa75d80a96f79cfca`, [prior run 52285672268](https://github.com/meskalinas23/stock-screener/actions/runs/52285672268/job/161696459623), decoded rows SHA-256 `a747eb5aa1ba48ba33eb6f4fdfdbb91c21159961eee2328d703674a9afa54b92`.
- [R-006 run 52295185353](https://github.com/meskalinas23/stock-screener/actions/runs/52295185353/job/161728177601) at `c7da2b334d2655fdec0420261176ebd282f66074`. One temporary standard Ubuntu job with no token permissions, removed before publication. Pinned 503 symbols and 1,520 sessions in frozen.json, SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`.
- Collection used `python -m pip install yfinance==1.9.0 pandas==3.1.2` and `python research/R-006/replay.py` with a private temporary cache and at most three attempts per symbol. Yahoo adjusted daily OHLCV 2020-12-01 through 2026-12-18. Both targets used the same extract. Source prices can change. Frozen derived payloads support exact analysis without another download.

Reproduce from the PR checkout with the R-005 evidence commit already fetched, Python 3.12 standard library, assertions enabled.

```sh
prior=$(mktemp)
git show ed14e61ed65b06efed68a50c3b6f84d2731558cf:research/R-005/payload.txt > "$prior" || exit 1
python research/R-006/audit.py "$prior"
```

[Manifest](manifest.csv) compares per-symbol hashes. [Drift](drift.csv) identifies changed keys, labels, exit dates or absolute return changes above 0.01 percentage point. The audit checks the prior file hash, all decompressed digests, calendar coverage, split purges, original reward/risk, paired fills and skips, target formula, exit order and realized net from recorded prices. Raw bars were not archived, so exact indicator selection and intraday touches cannot be independently verified.

### Fixed design

Continuous 1,008 sessions begin 2022-12-13 after 512 warmup sessions. Earlier ends 2024-12-13. Recent continues existing positions from 2024-12-16 while 504 reset starts flat that day. Reset development ends 2025-12-31 and reused validation starts 2026-01-01. Keep 25 subsequent sessions inside the split and cutoff, last eligible dates 2025-11-24 and 2026-11-12. No purge at the earlier/recent boundary. Annual panels follow signal date, with partial 2022 and reset 2024. Do not add overlapping samples.

Original signal OR conditions, EWM RSI7, bands, SMA distance, 20-session average volume, 260 prior bars, historical 345-bar gate and original signal-close reward/risk ≥2 remain fixed. The gate uses prior resolutions only and can include overlapping RSI crossings while omitting expiries. No additional filter. Scheduling always runs off the control close exit. Only baseline fills receive the fixed halfway target **entry + 0.5 × (signal SMA20 − entry)** using the actual entry quote. No recomputed SMA, new reward/risk hurdle or replacement signal. Opens at or beyond SMA20 stay skipped with zero net. In skipped rows the quote and hypothetical stop are reference fields only.

Both arms use the same 5% stop, adverse gaps at open, stop before target if both touch, target fill at level even for favorable gaps, expiry at twentieth post-signal close, 0.10% round trip. Net percent equals signed exit/entry change times 100 less 0.10. Bars count post-signal sessions through exit, including the open entry session. Target hits, stops and expiries are W, L and E. S denotes no fill. Positive means strictly positive after costs. Decided excludes expiries.

### Evidence guide

- [Full open](full_open.csv), [full close](full_close.csv), [reset open](reset_open.csv), [reset close](reset_close.csv) contain unrounded prices, absolute target distances, both outcomes and same-ticker overlap flags. Overlap includes entry on an outstanding exit date, carrying across calendar groups.
- [Tables](tables.md) summarize paired results. [Metrics](metrics.csv) includes all years, sides, timing, fill rates and risk distributions. Gross target R divides planned distance by the original 5% stop distance. Realized net R divides net percentage by 5, including gaps and costs. Percentiles use the lower observed rank. Sums are additive percentage points. Frequency counts all calendar months including partial and empty months.
- [Migration](migration.csv) uses original then halfway label. Forgone and gained measure negative and positive paired return changes separately. Earlier means strictly earlier trading date. [Changes](changes.csv) uses halfway minus original. DD warnings apply above 10% relative deterioration on either proxy.
- [Intervals](intervals.csv) uses 12,000 common resamples of signal months with replacement, seed 6006 reset per panel. Differences of paired counts and returns use the same sampled fill and eligible denominators. Include empty months. Report central 95% percentile intervals with valid draws. Single-month panels omitted. Serial dependence between months, repeated historical selection and small panels limit inference.

DD is peak-to-trough on cumulative daily net sums times 0.01, booking fixed 1% initial-capital allocations on signal or exit date, without compounding or mark-to-market. Peak slots count entries before same-day exits. Neither measure enforces available cash or financing. Current constituents omit historical delistings. Ideal opens, full-information same-close fills, uncertain intraday ordering, additional slippage, borrow availability and earnings events remain limitations. All historical splits are observed. No independent holdout used, live change or promotion.
