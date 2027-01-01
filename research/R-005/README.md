# R-005 — Mandatory directional RSI reduced target hits

**Retain the original comparison baseline.** Requiring RSI(7) below 30 for longs or above 70 for shorts failed the +2 percentage point screen. Next-open targets per fill fell 1.035 points (paired 95% interval −1.539 to −0.491). Net per original opportunity fell 0.061 points [−0.220, +0.085]. Smaller drawdowns came with 8.13% fewer fills. No change to live rules.

### Full 1,008-session next-open diagnostic

Measure | Control | Mandatory RSI
---|---:|---:
Original opportunities | 3,704 | 3,704
Fills / skips | 3,702 / 2 | 3,401 / 303
Target / stop / expiry | 711 / 2,118 / 873 | 618 / 1,924 / 859
Target per fill | 19.206% | 18.171%
Target per original opportunity | 19.195% | 16.685%
Net positive per fill | 38.142% | 38.459%
Net per fill | +0.521% | +0.500%
Net per opportunity | +0.520% | +0.460%
Fills per calendar / active month | 75.55 / 78.77 | 69.41 / 72.36
Signal / exit drawdown proxy | 11.288% / 15.350% | 10.642% / 14.616%
Overlaps within arm / peak slots | 275 / 211 | 219 / 206

The rule rejected 302 keys (244 long, 58 short), retaining 3,402. LLY 2024-08-07 already skipped at open and also failed RSI. CNC 2024-10-24 passed RSI but skipped at open. The 301 removed fills hit 93 targets, 194 stops and 14 expiries. They included 104 positive and 197 negative results, yet averaged +0.750% net with 30.897% targets. Removing their +225.685 summed percentage points explains why the share of net-positive fills rose slightly while net expectancy fell. Among retained fills, 223 had original overlap flags and 219 still overlapped after filtering.

Eleven keys were within 0.1 RSI units of the threshold (seven long, four short), none exactly equal. Closest long pass/fail were QCOM 2024-08-06 at 29.97638 and NXPI 2024-07-25 at 30.03841. Closest short pass/fail were DDOG 2023-02-15 at 70.05079 and ECHO 2024-01-10 at 69.87509. No rounding or threshold adjustment.

### Consistency and risk

Target/fill fell in both directions, earlier and recent periods, reset and development. Reused 2026 validation fell 1.014 points [−1.897, +0.031]. Validation net per eligible improved 0.006 points only because fewer fills were taken while mean net per fill weakened from −0.133% to −0.141%. Earlier net per eligible improved 0.027 points but recent continuous lost 0.107 points. The partial reset December 2024 target uplift of 0.299 points reversed in 2025. Same-close full target rate fell from 19.303% to 18.107%.

Full signal and exit DD decreased 0.647 and 0.734 points (−5.73% and −4.78% relative). Validation exit DD increased 0.156 points (+3.37%). No panel exceeded the 10% relative deterioration flag. The control and candidate each require more than 100 concurrent nominal slots at peak, so cash constraints remain material.

[Paired period, year and side tables](tables.md) include primary and secondary comparisons. Complete data and statistics are linked below.

### Control reconciliation before filtering

Collection began 2026-12-28 11:29 UTC on Python 3.14.4. All 503 histories retained identical coverage bounds and bar counts. 500 were screened, with FDXF, HONA and VYLR below 285 bars. The full schedule scanned 461,106 ticker-days, with 3,897 gate passes less 84 unresolved, 68 cutoff and 41 split exclusions. Reset scanned 226,327 ticker-days, with 2,640 passes less the same exclusion counts. All histories were contiguous from first available bar to cutoff. Adjusted CSV hashes changed for 403 symbols, so these are refreshed controls.

All 2,447 archived reset and 3,703 continuous keys were recovered. Full added one EXPE long on 2023-03-17. Zero shared status changes. EXPE 2023-03-13 close exit shifted in the full schedule. Maximum close return difference was below 0.00009 points. Next-open exits shifted for BX 2023-01-26 and VTRS 2025-03-13 (only VTRS in reset), with maximum absolute net differences 1.571 points full and 0.223 reset. [Drift](drift.csv) lists key, status, exit or >0.01 point changes. The stored payloads support a matched comparison without treating vendor history as immutable.

Derived rows SHA-256 `a747eb5aa1ba48ba33eb6f4fdfdbb91c21159961eee2328d703674a9afa54b92`. Keys CSV SHA-256 `6e7ebdacc05983976690a57605e8bfee13bac725b82c897a7bc67b14a428b420`. Manifest CSV SHA-256 `aeaa9e4ce7141d326d1a0a8b5fab916172be51754f5205974f19af620dbdd50d`.

## Method and reproducibility

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`, assignment blob `ec8e39d45452db77b47b908c85e4cbb003337b56`. Historical implementation `1c7cd70d2dd34f5a9369869cf79c7753b8ea2580` research/R-002/study.py, blob `1cbe0a39bf47ed5708285fd05d7c7e6cc438b599`. R-003 [source run 52242742266](https://github.com/meskalinas23/stock-screener/actions/runs/52242742266/job/161555740504), evidence `12c9351c5781da6eb50bee1e078950d8b5d06880`. Its primary run0.txt SHA-256 is pinned in audit.py. The decoded calendar and exact 503-symbol list from 2026-12-28 are in frozen.json, SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`.

One [R-005 push run 52285672268](https://github.com/meskalinas23/stock-screener/actions/runs/52285672268/job/161696459623) at `0d23b0ee3243f008b776cad4b75e03f325d9aee0`. The temporary standard Ubuntu workflow had no token permissions and was removed. Collection used `python -m pip install yfinance==1.9.0 pandas==3.1.2` then `python research/R-005/replay.py`. Yahoo daily adjusted OHLCV from 2020-12-01 through 2026-12-18 inclusive, three attempts maximum per symbol, one temporary runner cache. [Manifest](manifest.csv) compares per-symbol CSV SHA-256 values. Vendor revisions prevent guaranteed raw reproduction. The study records in payload.txt retain counts, symbols, versions, digests and compressed derived data, without raw prices. No second replay or pooling.

Recompute the analysis offline with Python 3.12 from the PR root with the R-003 commit available. Run without optimization to retain assertions.

```sh
prior=$(mktemp)
git show 12c9351c5781da6eb50bee1e078950d8b5d06880:research/R-003/run0.txt > "$prior" || exit 1
python research/R-005/audit.py "$prior"
```

### Eligibility and execution

The original replay's signal selection and execution functions are unchanged except recording signal-day RSI. The fixed calendar contains 1,520 sessions, with 512 before the 1,008-session study. Earlier spans 2022-12-13 through 2024-12-13. Continuous recent carries positions into 2024-12-16 through 2026-12-18. The 504-session reset starts flat on 2024-12-16. Development through 2025-12-31 and reused validation from 2026-01-01 divide that reset. Require 25 future sessions within the split, last eligible dates 2025-11-24 and 2026-11-12. No purge at the earlier/recent boundary. Calendar year panels use signal dates. December 2022 and reset December 2024 are partial. Overlapping panels cannot be added.

Baseline retains the 260-bar minimum warmup, rolling 20-bar volume ≥300,000, RSI OR two-standard-deviation bands OR 6% SMA distance, ≥2:1 reward/risk and rounded ≥50% historical win gate. Gate uses at most 345 bars and outcomes through the prior close, with possibly overlapping RSI crossings and expiries omitted. Signal RSI uses backward close differences and pandas EWM gains and losses (alpha 1/7, min_periods 7, default adjust=True). Future bars resolve trades and the fixed purge, never the RSI decision. Same-close scheduling blocks the ticker through exit. Neither arm unlocks replacements.

[Keys](keys.csv) provide both unchanged outcomes, actual unrounded RSI, overlap flags and eligibility. Schedule 1 is continuous, 0 reset. LT30 longs and GT70 shorts pass. GE30 longs and LE70 shorts fail, equality included. Apply this single rule to existing opportunities. Skips return zero per original eligible, excluded from fills. No long-only overlay, trigger combinations or parameter search.

Next session open is primary, skipping opens at or through the signal SMA20 target. Same-close uses closing information unavailable for assured execution. Both use fixed signal SMA20, 5% stop from fill, adverse gap exits at open, stop first if ambiguous, expiry at the twentieth post-signal close and 0.10% round trip. No additional slippage, borrow, historical earnings or financing model. Current constituents omit historical exits and delistings. Their effect may differ by RSI and direction. Exact next-open prices are idealized. Historical results were observed, future holdout untouched.

### Reading the evidence

[Metrics](metrics.csv) include both schedules, directions, years and entries. Excluded rows isolate failed signals on the original denominator. W/L/E are target/stop/expiry. Decided omits expiries, positive and negative use realized signs including expiry. Sum is additive percentage points. Frequency includes partial and zero-fill calendar months, alongside active months. [Changes](changes.csv) are RSI minus control, with relative values in percent and flags when either DD worsens by over 10% relative. Empty cells denote undefined ratios.

Drawdowns use cumulative daily net percentage sums times 0.01 for fixed 1% initial-capital allocations, booked on signal or exit day within the panel. They ignore capital limits, compounding and mark-to-market movements. Peak slots count same-day entries before exits. Overlap is inclusive of the previous same-ticker exit across panel boundaries, both on the original schedule and within the retained or excluded group. These figures do not describe a funded portfolio.

[Intervals](intervals.csv) use 12,000 common draws of signal calendar months with replacement, seed 5005 reset per panel, including empty months. Recalculate ratios from pooled counts and sums for each paired draw. Report central 95% percentile differences and valid draw counts. No intervals for single-month panels. Dependence across months, small samples, survivor selection and repeated historical testing limit inference.
