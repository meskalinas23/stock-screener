# Research results

This is the durable index of completed experiment evidence. Codex publishes each result in a dedicated PR; ChatGPT records or links the verified evidence here after review. Do not overwrite historical entries.

First reviewed result: R-000 (below). Earlier results remain in docs/lab.html.

## Entry format
- Task ID / PR / immutable commit / date
- Hypothesis, baseline, exact changed factor
- Data source, universe, date ranges, splits, run command and cost
- Baseline and variant metrics: eligible, filled, sample, wins, losses, expirations, win rate, uncertainty, average win/loss, net return per trade, drawdown, frequency; separate splits/directions where feasible
- Bias checks, limitations, artifacts and reproducibility
- Decision reference (in DECISIONS.md)

## R-000 — baseline audit (reviewed 2026-12-28)
- Evidence: [PR #1](https://github.com/meskalinas23/stock-screener/pull/1), immutable head `cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98`; frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`; source result `accad743b01cbebf051d24e8b3b7690a8af86147`. [Audit method](https://github.com/meskalinas23/stock-screener/blob/cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98/research/R-000/README.md), [all six panels and intervals](https://github.com/meskalinas23/stock-screener/blob/cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98/research/R-000/metrics.md), [reproduction script](https://github.com/meskalinas23/stock-screener/blob/cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98/research/R-000/audit.py).
- No new indicator; existing variants audited. Current S&P 500 membership, Yahoo adjusted daily OHLCV, 0.10% round-trip cost, 25-session matched eligibility windows. 2,510 initial signals, 2,400 matched: 1,227 development (2024-12-20–2025-11-24), 1,173 repeatedly-used validation (2026-01-05–2026-11-18). No independent holdout evaluated. Run command in evidence: `python research/R-000/audit.py`.
- Director independently fetched all 2,400 committed Section 6 rows and 2,510 lab rows at the immutable head, checked unique keys, and recalculated filled counts, W/L/E, decided win, target/fill and net expectancy, including split/direction breakdowns. Values agree with the reported validation panel. Did not execute the contributor's Python or reproduce market fills; raw historical OHLCV absent. The confidence intervals and drawdown estimates below are reported by the PR, not independently replayed.
- Validation results (percentages; wins = target touches; decided win excludes expiries, target/fills does not; net expectancy includes every fill and expiry):
  
| Rule | Fills | W/L/E | Decided win % | Target/fills % | Net mean % |
|---|---:|---|---:|---:|---:|
| base | 1173 | 251/720/202 | 25.85 | 21.40 | +0.169 |
| atr | 1173 | 314/456/403 | 40.78 | 26.77 | +0.909 |
| conf | 643 | 182/390/71 | 31.82 | 28.30 | -0.546 |
| confatr | 643 | 234/269/140 | 46.52 | 36.39 | -0.810 |
| turn | 1035 | 171/838/26 | 16.95 | 16.52 | -0.412 |
| turn_break | 596 | 140/441/15 | 24.10 | 23.49 | -0.814 |
| turn_rsi | 918 | 170/724/24 | 19.02 | 18.52 | -0.509 |
| turn_market | 386 | 67/314/5 | 17.59 | 17.36 | -0.980 |
| turn_all | 239 | 55/181/3 | 23.31 | 23.01 | -1.321 |
| fixed | 1036 | 265/635/136 | 29.44 | 25.58 | -0.549 |
| signal | 879 | 205/618/56 | 24.91 | 23.32 | -0.344 |
| three | 1036 | 251/700/85 | 26.39 | 24.23 | -0.477 |
| atr15 | 1036 | 315/539/182 | 36.89 | 30.41 | -0.509 |
| retest | 878 | 1/877/0 | 0.11 | 0.11 | -0.092 |

- Baseline development decided win 25.49%, target/fills 20.29%, expectancy +0.393%; validation decided win 95% month-resampling interval 22.01–30.21%, net mean interval -0.62 to +0.94%. Baseline validation average win/loss +13.19%/-5.48%, signal-date drawdown proxy 4.107%, 106.6 fills/active month. ATR validation net mean interval -0.89 to +2.37%; average win/loss +13.80%/-9.77%, drawdown proxy 7.507%, 106.6 fills/month; long net +1.476%, short -0.232%, versus baseline +0.336%/-0.167%. All delayed entry variants have negative validation expectancy. See linked complete panel for development, long/short and uncertainty.
- Limitations: adjusted data and present-day universe imply survivorship and possible price revisions; no historical earnings blackout, borrowing/portfolio/slippage model beyond cost; same-close entry after full close data is not shown executable, stop-first assumption can misclassify target gaps and intrabar ordering, expiry exclusion exaggerates target probability; some variant positions overlap and historical legacy exits cannot be checked. Monthly blocks are correlated and only 11–12 months; marginal intervals do not establish paired differences or protection against multiple tests. Drawdown proxy books returns on signal date, not actual mark-to-market portfolio drawdown. No verified independent edge. See DECISIONS.md R-000.

## R-001 — next-session open versus signal close (reviewed 2026-12-28)
- [PR #2](https://github.com/meskalinas23/stock-screener/pull/2), immutable head `cc463e5c07a26d2aa44b6b18494fc0d0e29f787b`; frozen comparison `21d99432958f836a54cce92f23eb98af24da1427`; R-000 evidence `cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98`; assignment queue blob `0d37f870033e9b6923daccbc671977b89ec09736`. [Method](https://github.com/meskalinas23/stock-screener/blob/cc463e5c07a26d2aa44b6b18494fc0d0e29f787b/research/R-001/README.md), [all panels and paired intervals](https://github.com/meskalinas23/stock-screener/blob/cc463e5c07a26d2aa44b6b18494fc0d0e29f787b/research/R-001/metrics.md), [paired rows](https://github.com/meskalinas23/stock-screener/blob/cc463e5c07a26d2aa44b6b18494fc0d0e29f787b/research/R-001/pairs.csv), [manifest](https://github.com/meskalinas23/stock-screener/blob/cc463e5c07a26d2aa44b6b18494fc0d0e29f787b/research/R-001/manifest.json).
- Only entry timing changed: same signal cohort, fixed signal-day SMA20 target, 5% stop from fill, same 20 post-signal sessions, 0.10% costs, stop-first and stop-gap conventions; no skipped opens or missing keys. Yahoo adjusted OHLC retrieved 2026-12-28, 437 tickers, 2024-11-01 through 2026-12-18. Same 1,227 development and 1,173 reused validation keys; no holdout consumed. Run from PR checkout: `python research/R-001/summary.py` (standard library); replay.py regenerates data against vendor, so check manifest before treating reruns as exact.
- Director fetched all 2,400 immutable paired CSV rows and compared every ticker/date/direction and archived baseline fields with the prior frozen stops CSV. All 2,400 unique keys match; zero control status/exit changes, maximum absolute net-return revision 0.0000579812 percentage points, no split or cutoff violations. Independently recalculated all six split/side panels' fills, W/L/E, target/fill, decided rates, net means, overlap counts and signal-date drawdown proxy; match reported values. Reviewed replay and summary source, did not run contributed code or redownload vendor OHLC. Raw market data and paired bootstrap intervals not independently reproduced; reported intervals are descriptive.
  
| Split / arm | Fills | W/L/E | Target/fills % | Decided win % | Net mean % | DD proxy % | Overlap flags |
|---|---:|---|---:|---:|---:|---:|---:|
| Development close | 1227 | 249/728/250 | 20.29 | 25.49 | +0.393 | 13.549 | 0 |
| Development next open | 1227 | 258/714/255 | 21.03 | 26.54 | +1.113 | 11.651 | 122 |
| Validation close | 1173 | 251/720/202 | 21.40 | 25.85 | +0.169 | 4.107 | 0 |
| Validation next open | 1173 | 239/731/203 | 20.38 | 24.64 | -0.157 | 4.877 | 72 |

- Validation next-open minus close target rate -1.023 pp, reported 95% paired monthly bootstrap [-2.328,+0.083]; net -0.326 pp [-0.773,+0.021]. Development differences +0.733 pp [-0.968,+1.609] and +0.719 pp [-0.386,+1.661]. Average validation win/loss close +13.188/-5.476%, next open +12.462/-5.405%. Frequency 106.6 fills/month both. Validation next-open long 784 fills, 21.81% targets, -0.001% net (close +0.336%); short 389 fills, 17.48% targets, -0.472% net (close -0.167%). Overnight directional gap mean -0.233% development, +0.475% validation; 26 lost and 14 gained validation target hits. These are descriptive associations, not causation.
- Limitations: same-close is not demonstrated executable; perfect next-open fills optimistic; present-day constituent survivorship, source revisions, no historical earnings/borrow or separate slippage, stop-first ordering can overpenalize favorable gap, 72 validation same-ticker overlap flags (variants use control-generated schedule), proxy drawdown not portfolio drawdown, only 11–12 months per split, validation reused. No reliable timing edge or independent positive expectancy. Do not promote. Decision in DECISIONS.md.
