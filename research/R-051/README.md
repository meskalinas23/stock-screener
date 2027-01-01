# R-051 · SPX conditions at the original signal close

**The long-side hypothesis was not supported.** Bullish long signals hit their target on 330 of 1,734 fills (19.031%), versus 19 of 54 (35.185%) for bearish signals. The difference was −16.154 percentage points against a hypothesized gain of at least 2. Mean net per long fill was 3.052 points lower in bullish conditions. Shorts showed a positive target-rate difference, but both short groups had negative mean net and the bearish group had just one hit.

**Reused 2026 validation cannot test this contrast.** There were 210 bullish, 33 neutral and zero bearish sessions. All 12,000 validation contrasts are undefined. Only three bearish episodes occurred across the continuous schedule and just two contained long signals. No signal was admitted, rejected or resized based on SPX. No cap, trading rule, causal inference or promotion follows from this diagnostic.

## Original trades by signal-day classification

Period|Side|Regime|Sessions|Episodes|Eligible|Fills|W|L|E|Target %|Positive %|Net/fill %|Net/eligible %
---|---|---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|1008|24|3704|3702|711|2118|873|19.206|38.142|0.521|0.521
Full|Both|bullish|851|9|2755|2753|475|1597|681|17.254|36.869|0.024|0.024
Full|Both|bearish|42|3|126|126|20|82|24|15.873|30.952|-1.025|-1.025
Full|Both|neutral|115|12|823|823|216|439|168|26.245|43.499|2.421|2.421
Full|Both|unknown|0|0|0|0|0|0|0|—|—|—|—
Full|LONG|all|1008|24|2453|2451|548|1350|553|22.358|41.820|1.345|1.344
Full|LONG|bullish|851|9|1736|1734|330|995|409|19.031|38.697|0.460|0.459
Full|LONG|bearish|42|3|54|54|19|19|16|35.185|61.111|3.512|3.512
Full|LONG|neutral|115|12|663|663|199|336|128|30.015|48.416|3.485|3.485
Full|LONG|unknown|0|0|0|0|0|0|0|—|—|—|—
Full|SHORT|all|1008|24|1251|1251|163|768|320|13.030|30.935|-1.093|-1.093
Full|SHORT|bullish|851|9|1019|1019|145|602|272|14.230|33.759|-0.717|-0.717
Full|SHORT|bearish|42|3|72|72|1|63|8|1.389|8.333|-4.427|-4.427
Full|SHORT|neutral|115|12|160|160|17|103|40|10.625|23.125|-1.991|-1.991
Full|SHORT|unknown|0|0|0|0|0|0|0|—|—|—|—
Validation|Both|all|243|6|1166|1166|237|725|204|20.326|34.734|-0.133|-0.133
Validation|Both|bullish|210|3|1125|1125|218|711|196|19.378|33.600|-0.305|-0.305
Validation|Both|bearish|0|0|0|0|0|0|0|—|—|—|—
Validation|Both|neutral|33|3|41|41|19|14|8|46.341|65.854|4.602|4.602
Validation|Both|unknown|0|0|0|0|0|0|0|—|—|—|—

## Bullish minus bearish, percentage points with paired 95% intervals

Period|Side|Valid|Undefined|Target|Positive|Net/fill
---|---|---|---|---|---|---
Full|LONG|11809|191|-16.154 [-25.688, 16.713]|-22.414 [-40.400, -11.670]|-3.052 [-4.194, -1.683]
Full|SHORT|11809|191|12.841 [-9.219, 17.063]|25.425 [-13.989, 32.381]|3.711 [-1.966, 4.612]
Earlier|LONG|10512|1488|-18.199 [-30.018, 9.962]|-8.888 [-32.188, 2.178]|-1.857 [-4.298, 0.147]
Earlier|SHORT|10512|1488|7.266 [-17.629, 14.387]|19.610 [-22.683, 31.181]|2.737 [-3.426, 4.381]
Recent|LONG|10489|1511|-11.435 [-24.193, 21.232]|-35.148 [-50.015, -25.632]|-3.505 [-4.713, -1.594]
Recent|SHORT|10489|1511|17.311 [13.012, 22.222]|29.419 [20.597, 35.544]|4.429 [3.498, 5.289]
Reset|LONG|10489|1511|-11.423 [-24.175, 21.200]|-35.188 [-49.954, -25.886]|-3.507 [-4.703, -1.617]
Reset|SHORT|10489|1511|17.002 [12.687, 21.856]|29.718 [20.909, 35.853]|4.422 [3.497, 5.270]
Development|LONG|10594|1406|-14.176 [-28.989, 21.899]|-31.978 [-52.315, -11.075]|-3.304 [-5.436, 0.001]
Development|SHORT|10594|1406|15.432 [5.495, 26.543]|28.065 [15.318, 40.276]|4.276 [2.569, 6.086]
Validation|LONG|0|12000|—|—|—
Validation|SHORT|0|12000|—|—|—

## Concentration and uncertainty

- The 42 bearish sessions fell in December 2022, January 2023, April 2025 and May 2025. December alone supplied 27 of 54 bearish long fills and 12 of 19 hits. The reset schedule contained only one bearish episode. There were no unknown classifications.
- April 2025 supplied 358 of 823 neutral fills and 139 of 216 neutral target hits. Neutral trades from that month summed to +2,491.57 percentage points against +1,992.14 for neutral trades across the full history. These are unweighted sums across overlapping trades. See [all months](monthly.csv), [session labels](sessions.csv), [all panels](tables.md), [metrics](metrics.csv) and [intervals](intervals.csv). No period or group was chosen for trading.
- The paired bootstrap draws the same signal calendar months with replacement for both regimes, including empty months, 12,000 times per panel with seed 10051. Report percentile intervals conditional on both groups having fills. The three contrasts share the valid count. A missing denominator is undefined (blank or dash). Persistent regimes, correlated positions, cross-month dependence, sparse episodes and nonstationarity limit these intervals. Historical comparisons are repeated and exploratory.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-051/checks.py
python3 research/R-051/audit.py research/R-013
(cd research/R-051 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).


## SPX provenance and local verification

The [branch-only job](https://github.com/meskalinas23/stock-screener/actions/runs/52721655693/job/163168687000) at `31dfa3215587a10bfcc85ee4543d09b2dcaa1550` retrieved the [FRED SP500 index close series](https://fred.stlouisfed.org/series/SP500) on 2026-12-30 UTC. Exact request follows.

```text
https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2022-03-01&coed=2026-12-18
```

- Response 23,520 bytes, SHA-256 `6bf06f24b339d6eba9df271b8a09e8abe47ad4c06467a7f585043610004f8125`. Normalized SHA-256 `99893490791a08b9e181d9912e29c6aca314f3378c0e37043275a6cbb9b53e0f`. Normalization in spx.py uses frozen session order, ISO date, integer close scaled by 10⁸, missing reason and LF. All 1,207 required session dates matched with 199 preceding sessions. No duplicate, missing or invalid session closes. No holiday filling, substitute instrument or holdout dates.
- S&P Dow Jones Indices index data via FRED. Public redistribution permission for levels and moving averages was not verified. The public evidence contains derived labels and hashes only for SPX. The job had empty permissions, no secrets or stored artifacts. Its temporary YAML was removed. For authorized local verification, append `download` or a path to the identical raw CSV to the audit.py command. This checks the raw digest, exports local_levels.csv with date, close, averages, counts, reason and label, and checks labels against the frozen sequence. Keep that export private. A revised source will fail the digest check.
- Each signal uses its completed session close and inclusive SMA50 and SMA200. Bullish requires both close and SMA50 strictly above SMA200, bearish requires both strictly below, otherwise neutral including equality. Unknown covers incomplete windows or invalid prices. Exact scaled integer prefix sums were checked against direct decimal window means. B/R/N/U encode bullish/bearish/neutral/unknown in labels.txt. Episodes count contiguous runs clipped to each period. No exit information enters labels.

## Interpretation

- Continuous history begins 2022-12-13 (1,008 sessions). Recent continuous and reset start 2024-12-16 (504 sessions), all ending 2026-12-18. Reset development ends in 2025. Original gates, 25-session split and end purges, schedule and two continuous skips remain intact. All 6,151 keys appear once within their schedule. Regime counts and net sums reconcile to control in each panel.
- Entries use the next regular open, fixed signal SMA20 target, 5% fill stop, stop first on dual touches, adverse gaps at the actual regular open, no extended-hours stop or favorable gap improvement, day-20 close otherwise, 0.10 percentage points round trip. W/L/E mean target/stop/expiry. Positive requires net above zero. Eligible ratios use the regime's keys including zero skips. The panel_eligible denominator includes all regimes in the period and side. Frequency uses all calendar months. Same-ticker overlap is inherited from the full schedule and peak slots include both endpoints within each group.
- Signal and exit drawdowns book 1% fixed initial nominal per fill without compounding or open-position marks. The 211-slot continuous peak exceeds initial capital. These are accounting proxies. Current-member survivorship, adjusted revisions, ideal auction and level liquidity, daily sequencing, overnight gaps and omitted incremental slippage, borrow and financing limit realism. The future holdout remains untouched.
