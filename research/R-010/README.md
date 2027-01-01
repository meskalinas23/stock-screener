# R-010 — Stock-specific SMA200 alignment

**Reject as an improvement and retain the research comparison.** Requiring longs above their own SMA200 and shorts below it raised the four-year target rate by 3.643 percentage points. The point estimate cleared the two-point hurdle, but the 95% monthly interval includes zero. The share of profitable fills fell 4.646 points and net per original opportunity dropped 0.565 points. The filter removed nearly three quarters of fills and turned the full-sample mean negative.

## Next-open results, continuous 1,008 sessions

Measure | Refreshed control | SMA200 aligned
---|---:|---:
Eligible / fills / skips | 3703 / 3701 / 2 | 3703 / 967 / 2736
Target / stop / expiry | 711 / 2117 / 873 | 221 / 613 / 133
Target per fill | 19.211% | 22.854%
Target per eligible | 19.201% | 5.968%
Decided target rate | 25.141% | 26.499%
Actual net positive | 38.152% | 33.506%
Mean target / stop | +13.367% / −5.421% | +12.413% / −5.516%
Mean positive / negative | +9.700% / −5.139% | +10.083% / −5.328%
Net per fill | +0.522% | −0.165%
Net per original opportunity | +0.522% | −0.043%
Monthly fills / mean sessions held | 75.53 / 10.13 | 19.73 / 8.21
Overlaps / peak slots | 275 / 211 | 55 / 41
Signal / exit DD proxy | 11.291% / 15.352% | 5.868% / 5.820%

**Profitable expiries explain the difference between target hits and actual winners.** Every target cleared costs. Profitable expiries accounted for 701 of 3,701 control fills (18.94%) but only 103 of 967 aligned fills (10.65%). This more than offset the higher target rate. The 2,734 blocked fills included 490 targets, 1,504 stops and 740 expiries, with 1,088 positive and 1,646 negative outcomes. Their average was +0.765%, contributing +0.565 points per original opportunity. The control's summed +1,932.713 points fell to −159.171 points.

Signal DD fell 5.423 points (48.03% relative) and exit DD fell 9.533 points (62.09%). No panel breached the 10% relative deterioration warning. Frequency fell 73.87%, so exposure alone can explain part of the drawdown change. Peak demand of 211 control slots exceeded available capital at 1% each.

### Eligibility and direction

All 3,703 windows had 200 observations. No ties or unavailable features. Signed distance P10/median/P90 was −30.54% / −10.07% / +13.58%. The closest absolute distance was 0.00226 percentage points. Of 968 aligned keys, LLY (2024-08-07 signal) was already unfilled. CNC (2024-10-24) was both unaligned and originally skipped. The remaining 2,734 failures would have filled.

Side | Passed / eligible | Fills, control → aligned | Target/fill | Net/fill
---|---:|---:|---:|---:
Long | 662 / 2453 | 2451 → 661 | 22.358% → 25.719% | +1.345% → +0.347%
Short | 306 / 1250 | 1250 → 306 | 13.040% → 16.667% | −1.091% → −1.269%

The removed longs averaged +1.714%, while removed shorts averaged −1.034%. Fewer shorts reduced losses per original short opportunity, even as the retained short fills lost more on average.

## Paired changes in percentage points, 95% monthly intervals

Period | Fills, control → aligned | Target/fill | Positive/fill | Net/fill | Net/eligible
---|---|---|---|---|---
Full | 3701 → 967 | +3.643 [−0.606, 8.420] | −4.646 [−10.062, 1.702] | −0.687 [−1.874, 0.538] | −0.565 [−1.838, 0.439]
Earlier | 1269 → 339 | +6.343 [0.632, 12.670] | −3.080 [−11.825, 6.973] | −0.057 [−1.552, 1.651] | −0.232 [−1.031, 0.553]
Recent continuous | 2432 → 628 | +2.242 [−2.888, 8.736] | −5.524 [−11.992, 2.670] | −1.023 [−2.470, 0.547] | −0.739 [−2.509, 0.709]
Reset | 2446 → 631 | +2.369 [−2.797, 8.852] | −5.549 [−11.973, 2.568] | −1.013 [−2.461, 0.552] | −0.731 [−2.483, 0.709]
Development | 1280 → 282 | −2.378 [−8.833, 9.951] | −11.162 [−19.942, 4.242] | −2.272 [−4.026, 0.833] | −1.538 [−4.078, 1.131]
Reused validation | 1166 → 349 | +6.322 [1.787, 13.514] | −0.350 [−5.351, 8.282] | +0.206 [−0.476, 1.479] | +0.155 [−0.350, 0.770]

2026 target/fill rose from 20.326% to 26.648%, but actual positive frequency slipped from 34.734% to 34.384%. Net/fill improved from −0.133% to +0.073% with wide uncertainty. The aligned mean varied from +2.949% in 2024 to −1.378% in 2025. The development and validation reversal undermines consistency. All these years were previously observed.

## Refreshed control reconciliation

Acquisition started 2026-12-28 16:29 UTC with Python 3.14.4, pandas 3.1.2 and yfinance 1.9.0. All 503 histories retained identical counts and bounds with no within-history gaps, but 403 CSV hashes changed. FDXF, HONA and VYLR were below the 285-bar minimum. Of 500 screened stocks, 454 generated keys. Continuous scanned 461,112 ticker-days, with 3,896 gate passes. Reset scanned 226,333 with 2,639 passes. Each excluded 84 unresolved, 68 cutoff and 41 split keys.

Both schedules lost only the IVZ short dated 2025-07-10 and gained no keys. No shared outcome labels changed. [Drift ledger](drift.csv) uses refreshed minus archived, schedule 1 continuous, 0 reset. Differences are counted at full stored precision, with maximum absolute differences below.

Schedule | Shared keys | Changed opens / max price Δ | Changed open returns / max Δ pp | Changed open exits | Changed close returns / max Δ pp
---|---:|---:|---:|---:|---:
Continuous | 3703 | 1304 / 0.000180 | 1196 / 1.570489 | 1 | 1200 / 0.000061
Reset | 2446 | 745 / 0.000180 | 700 / 0.000049 | 0 | 727 / 0.000042

Only BX short 2023-01-26 had a return change exceeding 0.01 point, an open exit shift with −1.570489 points. No close exits changed. Changed close quotes numbered 1,310 and 755 (maximum 0.000184 rounded up). The control is closely matched but the snapshot differs. Only refreshed outcomes enter the paired tables. Both arms use identical fixed keys and data.

[Continuous keys](full.csv) and [reset keys](reset.csv) include 6,149 windows with 275,423 distinct ticker-date closes. A separate decoding and summation pass reproduced every alignment decision. Repeated offline analysis reproduced all output hashes. Decoded rows SHA-256 `87f0bc57b0554e3736261741999458086f7193490b8d5d69f715d03a3bdbbf9d`. Decoded window ledger SHA-256 `c02c2d3590c4b5ffffe55a18af7c2361bb028cb6cd97901fbdd5f183adbf2f65`. Manifest CSV SHA-256 `6c85a3029e0a6d19a80b45631c8bdbeae3949d074263007aab4b3595839e38bb`.

## Reproduce and inspect

Frozen comparison `21d99432958f836a54cce92f23eb98af24da1427`, queue blob `2f2380a8f7b737dfa4cfa20e3d83cbcb5096f9a3`. Stock replay adapted from R-005 `ed14e61ed65b06efed68a50c3b6f84d2731558cf`, replay.py blob `0e5e88c7bd7374adacb7f77fa75d80a96f79cfca`. Prior [R-006 evidence](https://github.com/meskalinas23/stock-screener/pull/7) `6bf42c6f715408e74619a710cb9066c7f2950f4e`, [run 52295185353](https://github.com/meskalinas23/stock-screener/actions/runs/52295185353/job/161728177601). Prior payload SHA-256 `70916d84421b46d637588e8276aa781986756dd2a654e5425b7137652b9b69ec`, decoded rows `2a30d8b73139ad7e0b2f88b540982bc139ac6dc8a0ba643484bd46a88cf9904d`.

One [R-010 run 52337159385](https://github.com/meskalinas23/stock-screener/actions/runs/52337159385/job/161870855017) at `b47381a6c416314cfd9b151296904e43564421d5`. Temporary branch-only standard Ubuntu job with no token permissions, removed before publication. The exact 503 symbols and 1,520 exchange sessions come from R-006 frozen.json, SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Collection used `python -m pip install yfinance==1.9.0 pandas==3.1.2` then `python research/R-010/replay.py`. Adjusted Yahoo daily OHLCV (auto_adjust=True), 2020-12-01 to 2026-12-18 inclusive. One cache per run, at most three attempts per stock. [Manifest](manifest.csv) compares hashes of original and refreshed per-symbol CSV inputs. Raw vendor histories may change. Use this offline reproduction for the exact recorded indicators and matched comparisons, from the PR root with the prior commit available, Python 3.12 standard library and assertions enabled.

```sh
prior=$(mktemp)
git show 6bf42c6f715408e74619a710cb9066c7f2950f4e:research/R-006/payload.txt > "$prior" || exit 1
python research/R-010/audit.py "$prior"
```

The audit checks all embedded hashes, lengths, offsets, session and symbol identities. The study log subset in payload.txt and numbered windows files stores the derived outcomes and exact union of needed close windows. Concatenate DATA fields per name by offset, decode base64, decompress zlib, verify SHA-256 and parse JSON. Each windows record holds ticker, runs of [zero-based frozen session index, length], then base64 little-endian binary64 closes in that order. Match each signal end to its 199 preceding sessions. The audit recomputes the 200-close sum and last close, cross-checks the trailing 20-close target, and verifies every retained return against the refreshed control. No need to fetch new prices. Original raw OHLCV and intraday paths cannot be fully verified from closing prices.

### Design

The stock's own signal close C must strictly exceed SMA200 for a long or be strictly below it for a short. Signed percent distance = 100 × side × (C − SMA200) / SMA200 with side +1 long, −1 short. Sum the 200 adjusted closes through the signal date with math.fsum and divide by 200. Ties fail. The audit requires all 200 finite positive observations, no future or centered values. The threshold uses no next-open quote or outcome. Existing open skips remain skipped. Each blocked opportunity contributes zero per eligible and does not unlock any new signal.

Original OR triggers (EWM RSI7, Bollinger bands, distance from SMA20), 20-day volume, minimum 260 prior bars, original 2:1 signal-close gate and trailing 345-bar historical gate remain unchanged. Gate outcomes precede the decision but can overlap and omit expiries. Original same-close scheduling controls the keys. Both next-open arms use fixed signal SMA20, 5% stop, adverse stop gap at open, stop-first ambiguity, 20-session maximum and 0.10% round-trip cost. No other indicator or variant.

The 1,008-session continuous sample starts 2022-12-13 after 512 warmup sessions. Earlier ends 2024-12-13. Recent carries positions across 2024-12-16, while reset starts flat that day. Development and reused validation split reset at 2026-01-01. Require 25 subsequent sessions within split and cutoff. Signal date sets calendar year. Partial months count, so December 2024 appears in both halves. Panels overlap.

### Reading the outputs

[Tables](tables.md) summarize periods and sides. [Metrics](metrics.csv) and [changes](changes.csv) include annual panels, actual positive signs including expiry, W/L/E (target, stop, expiry), decided W/(W+L), active positions and risk warnings. Blocked rows attribute original outcomes on the common denominator. [Distribution](distribution.csv) gives signed percent distances, lower observed quantile ranks and counts. Blank ratios are undefined or inapplicable.

[Intervals](intervals.csv) use 12,000 paired calendar-month resamples with replacement, seed 10010 per panel. Common draws include zero-fill months. Recompute ratios of sums using each arm's own fills or the common opportunity count. Central percentile intervals use valid draws. Full, earlier, reset and validation include 49, 25, 25 and 12 months respectively. No single-month intervals. Serial dependence, correlated exposures and multiple historical trials limit inference.

Inclusive overlaps use the latest same-ticker exit in each arm, carried across reporting boundaries. Peak slots count entries before same-day exits. Drawdown is peak-to-trough of cumulative daily net sums times 0.01, booked by signal or exit date at fixed 1% initial-capital nominal per fill. No compounding, mark-to-market, cash cap or funded portfolio claim. Ideal opening fills, intraday order, borrow availability, slippage and financing remain unresolved. Current constituents omit delisted names and may favor persistent winners. Historical splits were observed. Future holdout remains untouched.
