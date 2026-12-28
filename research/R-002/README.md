# R-002 — historical coverage expansion blocked

No 1,008-session estimate or freshly matched 504-session control is available. Both branch pushes intended to start the temporary job (`d1f9ab1dad89d62f6be55b929c7f2330a1c48777`, `82f8639e3d5f3285381b37afa602ed0a22dd74d8`) returned empty workflow-run lists on repeated checks. No runner logs, market extract or membership snapshot were available through the connector. Cause unknown. Temporary YAML removed at `e90d2b54462aa932e9abcef409a6959551914729`. No live edits or merge requested.

## Verified inputs and execution

- Queue blob `0f0ee8d7e8ced9f595d77e93e8839629c06b9109`. Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`, reports/backtest_stops.csv blob `07abeba3e1c77162c7265f0b97996c6e4c1598b7`. R-000 reference `cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98`.
- R-001 `cc463e5c07a26d2aa44b6b18494fc0d0e29f787b`, research/R-001/pairs.csv blob `a12ad4fbc5f8a19188e6e9387e69784df069152b`. The following JS calculations ran in memory against both immutable GitHub files. Reproduce with Node 18+ from the PR checkout with R-001 fetched locally.

```sh
git show cc463e5c07a26d2aa44b6b18494fc0d0e29f787b:research/R-001/pairs.csv > /tmp/R002-pairs.csv
node research/R-002/archive.cjs /tmp/R002-pairs.csv
```

All 2,400 unique ticker/date/side keys and archived control status, net and exit fields match. Both arms had 2,400 archived fills and zero skips. Means include expiries and the 0.10% cost. Target rate divides wins by fills. These are R-001 archived figures only. No bars or new eligibility decisions were verified.

Archived period | Side | Symbols | Dates | N | Close W/L/E | Target % | Mean % | Open W/L/E | Target % | Mean %
---|---|---:|---:|---:|---|---:|---:|---|---:|---:
Dev | All | 379 | 197 | 1227 | 249/728/250 | 20.29 | 0.393 | 258/714/255 | 21.03 | 1.113
Dev | LONG | 347 | 143 | 942 | 212/554/176 | 22.51 | 0.956 | 220/534/188 | 23.35 | 1.871
Dev | SHORT | 141 | 135 | 285 | 37/174/74 | 12.98 | -1.466 | 38/180/67 | 13.33 | -1.392
Validation | All | 319 | 207 | 1173 | 251/720/202 | 21.40 | 0.169 | 239/731/203 | 20.38 | -0.157
Validation | LONG | 246 | 182 | 784 | 178/493/113 | 22.70 | 0.336 | 171/496/117 | 21.81 | -0.001
Validation | SHORT | 178 | 141 | 389 | 73/227/89 | 18.77 | -0.167 | 68/235/86 | 17.48 | -0.472
2024 | All | 31 | 4 | 32 | 11/9/12 | 34.38 | 5.353 | 11/9/12 | 34.38 | 5.403
2024 | LONG | 30 | 4 | 31 | 11/8/12 | 35.48 | 5.736 | 11/8/12 | 35.48 | 5.790
2024 | SHORT | 1 | 1 | 1 | 0/1/0 | 0.00 | -6.532 | 0/1/0 | 0.00 | -6.593
2025 | All | 377 | 193 | 1195 | 238/719/238 | 19.92 | 0.261 | 247/705/243 | 20.67 | 0.998
2025 | LONG | 340 | 139 | 911 | 201/546/164 | 22.06 | 0.793 | 209/526/176 | 22.94 | 1.737
2025 | SHORT | 140 | 134 | 284 | 37/173/74 | 13.03 | -1.448 | 38/179/67 | 13.38 | -1.374
2026 | All | 319 | 207 | 1173 | 251/720/202 | 21.40 | 0.169 | 239/731/203 | 20.38 | -0.157
2026 | LONG | 246 | 182 | 784 | 178/493/113 | 22.70 | 0.336 | 171/496/117 | 21.81 | -0.001
2026 | SHORT | 178 | 141 | 389 | 73/227/89 | 18.77 | -0.167 | 68/235/86 | 17.48 | -0.472
All | All | 437 | 404 | 2400 | 500/1448/452 | 20.83 | 0.284 | 497/1445/458 | 20.71 | 0.492
All | LONG | 412 | 325 | 1726 | 390/1047/289 | 22.60 | 0.674 | 391/1030/305 | 22.65 | 1.021
All | SHORT | 263 | 276 | 674 | 110/401/163 | 16.32 | -0.717 | 106/415/153 | 15.73 | -0.861

Expected boundaries: 2022-12-13, 2024-12-13, 2024-12-16, 2025-11-24, 2026-11-12, 2026-12-18

Beyond the final 25-session eligibility date (11): NVDA 2026-11-13, FCX 2026-11-17, FFIV 2026-11-17, ILMN 2026-11-17, MRNA 2026-11-17, OKTA 2026-11-17, HUM 2026-11-18, NVDA 2026-11-18, OXY 2026-11-18, UNH 2026-11-18, VEEV 2026-11-18

## Reconciliation and limits

The offline calendar assumes regular NYSE holidays plus the 2025-01-09 closure, counting early closes as sessions. Expected added half 2022-12-13 through 2024-12-13, control 2024-12-16 through 2026-12-18. Last eligible development date 2025-11-24 and validation date 2026-11-12 under the 25-subsequent-session rule. At most 2,389 archived keys can survive this cutoff on that calendar. The 11 later keys can still have 20-session outcomes. Their presence does not establish leakage in those outcomes. Original extraction dates and any further drift remain unverified. Do not use later bars to restore those keys.

Static inspection of the baseline gate shows its last candidate is at local index n−22, so its final close is at most n−2, before decision index n−1. No forward outcome in that gate was evident. Its close-only RSI crossings exclude expiries and can overlap. Original same-close execution requires closing data and next-open execution assumes ideal prices. Stop before target, adverse open gaps and fixed target fills can misrepresent intraday order. Next-open trades can overlap under close scheduling. No historical earnings, borrow, portfolio or additional slippage model. Validation is reused. No independent holdout or promotion.

## Unexecuted collection script

`python -m pip install yfinance pandas exchange-calendars lxml requests && python research/R-002/study.py` in a clean Python 3.11 environment is the proposed collection command. It was not runtime-tested. It requests adjusted Yahoo bars from 2020-12-01 through 2026-12-18 only. The original list was a moving external source, with no full snapshot established here. The proposed fallback freezes Wikipedia S&P 500 symbols locally, subject to survivorship, symbol changes, IPOs and missing histories. The 437 signal names cannot substitute for the screened universe.

Local temporary R002-prices-v1 holds per-symbol CSV checkpoints, symbols.txt, sessions.json, coverage.json and rows.json. Row order is horizon (0 reset control, 1 continuous), ticker, signal date, side, open date, then status/exit/net percent for close and open. S denotes a skipped open. The script emits hashes and exclusion counts. Validate sessions and investigate missing dates before interpreting results. Actual screened count, annual and side estimates for the expansion, reset effects, overlaps, drawdown, frequency, monthly uncertainty and drift are unknown. The historical generalization question remains unanswered. Await director review at the pilot boundary.
