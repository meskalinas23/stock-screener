# R-050 · Limit concurrent positions to 100 slots

**The cap reduced booked drawdowns but failed the target and return criteria.** It retained 3,466 of 3,702 fills. Target rate declined 0.827 percentage points, with the upper end of the paired interval (+0.352) below the required +2. Positive rate fell 0.692 points. Mean net fell 0.224 points per fill and 0.242 points per original eligible signal. All four full-period intervals span zero.

Only ten auctions saw rejections, all in March and April 2025. Earlier history and reused 2026 validation had identical outcomes in both arms. Their zero differences reflect no blocked trades and provide no test of performance under binding capacity. The historical result is sensitive to two clusters and the arbitrary alphabetical priority. No promotion or tuning.

## Original open → 100-slot cap

Period|Side|Eligible|Fills|Target/fill %|Positive %|Mean/fill %|Mean/eligible %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---
Full|Both|3704|3702 → 3466|19.206 → 18.379|38.142 → 37.450|0.521 → 0.298|0.521 → 0.278|11.288 → 9.071|15.350 → 10.158
Full|LONG|2453|2451 → 2215|22.358 → 21.400|41.820 → 41.129|1.345 → 1.083|1.344 → 0.978|12.111 → 9.894|16.337 → 11.146
Full|SHORT|1251|1251 → 1251|13.030 → 13.030|30.935 → 30.935|-1.093 → -1.093|-1.093 → -1.093|14.404 → 14.404|14.822 → 14.822
Earlier|Both|1271|1269 → 1269|16.076 → 16.076|39.953 → 39.953|0.297 → 0.297|0.296 → 0.296|6.126 → 6.126|6.048 → 6.048
Recent|Both|2433|2433 → 2197|20.838 → 19.709|37.197 → 36.004|0.638 → 0.298|0.638 → 0.269|11.288 → 9.071|15.350 → 10.158
Reset|Both|2447|2447 → 2211|20.760 → 19.629|37.229 → 36.047|0.631 → 0.292|0.631 → 0.264|11.288 → 9.071|15.350 → 10.158
Development|Both|1281|1281 → 1045|21.155 → 18.852|39.500 → 37.512|1.326 → 0.765|1.326 → 0.624|11.288 → 9.071|15.350 → 10.158
Validation|Both|1166|1166 → 1166|20.326 → 20.326|34.734 → 34.734|-0.133 → -0.133|-0.133 → -0.133|4.928 → 4.928|4.624 → 4.624

## 100-slot cap minus original, percentage points with 95% paired intervals

Period|Side|Months|Target/fill Δ|Positive Δ|Mean/fill Δ|Mean/eligible Δ
---|---|---|---|---|---|---
Full|Both|49|-0.827 [-2.343, 0.352]|-0.692 [-2.539, 1.047]|-0.224 [-0.657, 0.151]|-0.242 [-0.820, 0.170]
Earlier|Both|25|0.000 [0.000, 0.000]|0.000 [0.000, 0.000]|0.000 [0.000, 0.000]|0.000 [0.000, 0.000]
Recent|Both|25|-1.130 [-2.870, 0.559]|-1.193 [-3.577, 1.389]|-0.340 [-0.846, 0.205]|-0.369 [-1.174, 0.256]
Reset|Both|25|-1.131 [-2.874, 0.549]|-1.182 [-3.562, 1.379]|-0.339 [-0.845, 0.204]|-0.367 [-1.170, 0.255]
Development|Both|13|-2.304 [-4.090, 0.732]|-1.988 [-4.572, 2.306]|-0.560 [-1.002, 0.328]|-0.701 [-1.902, 0.487]
Validation|Both|12|0.000 [0.000, 0.000]|0.000 [0.000, 0.000]|0.000 [0.000, 0.000]|0.000 [0.000, 0.000]

## Capacity and opportunity cost

Full schedule | Fills | Target / stop / expiry | Positive / flat / negative | Target per eligible | Net per eligible | Gap stops | Peak slots
---|---:|---:|---:|---:|---:|---:|---:
Original | 3,702 | 711 / 2,118 / 873 | 1,412 / 0 / 2,290 | 19.195% | 0.521% | 305 | 211
Accepted | 3,466 | 637 / 1,997 / 832 | 1,298 / 0 / 2,168 | 17.198% | 0.278% | 297 | 100
Blocked | 236 | 74 / 121 / 41 | 114 / 0 / 122 | 1.998% | 0.242% | 8 | 111

The blocked peak describes counterfactual original trades alone. They never used capped slots. Both schedules reached 100 occupied slots on 11 sessions. The continuous schedule preserved two original skips. Reset accepted 2,211 of 2,447, with no original skips. All rejections were long. The blocked trades averaged +3.805% net and hit targets on 31.356% of fills.

Signal month | Original fills | Accepted | Blocked | Blocked targets | Blocked sum of net returns (pp)
---|---:|---:|---:|---:|---:
March 2025 | 242 | 184 | 58 | 5 | −221.72
April 2025 | 384 | 206 | 178 | 69 | +1,119.74

The cap avoided losses in March but gave up more in April. These are unweighted trade sums. [Monthly concentration](monthly.csv) covers all 49 continuous and 25 reset calendar months, including empty months. No months were removed.

- Monthly fills fell from 75.55 to 70.73, mean holding time rose from 10.13 to 10.16 sessions and inclusive same-stock overlaps fell from 275 to 212. No ticker restriction applied.
- Gap stops per fill rose from 8.239% to 8.569%. Mean extra loss per adverse gap rose from 2.225 to 2.266 points. Loss p95/p99 rose from 6.749/12.522% to 6.815/12.710%. Worst loss remained 30.238%. No dual touches occurred.
- All 42 overlapping panels missed the target hurdle. Positive rate and both return measures declined in 12 panels each. Neither drawdown proxy worsened by over 10% in any panel. See changes.csv for every breach. All bootstrap draws had defined ratios. Undefined metrics such as dual-touch severity are blank.

## Reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With this PR checked out, supply the [R-013 inputs](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from immutable `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run offline from repository root using Python 3.12.16 standard library.

```sh
python3 research/R-050/audit.py research/R-013
(cd research/R-050 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).

## Protocol and bias checks

- Full starts 2022-12-13 (1,008 sessions). Recent continuous and separately reset history begin 2024-12-16 (504 sessions). Both end 2026-12-18. Reset development precedes 2026. Preserve the 25-session boundary and end purges, original historical gates, fixed schedule and two skipped opens. No replacements or unlocked trades.
- The full-0 through full-3 and reset-0 through reset-2 ledgers follow a single chronological allocation per schedule. Release only positions whose exits occurred before today's open. At each auction use ascending ASCII ticker, side and signal date. Each ticker-side pair at an auction has one possible prior signal date. This arbitrary order has no predictive rationale. Original invalid-target skips consume no slot. Accept each valid fill if fewer than 100 positions are occupied. Otherwise reject permanently. No outcome ranking, alternate caps or reallocation by panel.
- [Daily occupancy](daily.csv) records all 1,512 schedule sessions, including dates with no candidates. The per-key released_today count is repeated within each auction. The independent reconstruction takes the first available valid orders in ASCII order and subtracts closing events only after admission. It matches every mask, rank, pre/post count and release. Even opening-gap and same-day exits occupy a slot throughout their exit day. Inclusive interval counts from exported ledgers also reconciled every date. No key was readmitted.
- At 1% fixed initial nominal per position, 100 slots represent 100% initial entry notional. The cap does not track available cash, changing position values, realized capital, margin, borrow availability or intraday funding. These results cannot establish funded returns. All panels slice the completed schedules.
- Retain the original next open, 5% stop from actual entry and fixed signal SMA20 target. Stop first on dual touches, adverse stop gaps at the actual regular open without extended-hours execution, no favorable gap improvement, day 20 close otherwise. Deduct 0.10 percentage points round trip. Blocked and skipped keys contribute zero to capped expectancy.
- [Metrics](metrics.csv), [admission counts](distribution.csv), [changes](changes.csv), [paired intervals](intervals.csv) and [all panels](tables.md). Blocked arm shows excluded fills alone on the original denominator. W/L/E denote target/stop/expiry, decided is W/(W+L), positive means net above zero. Loss percentiles index sorted loss magnitudes at floor(p × (n−1)). Same-stock overlaps count new entries through prior exit inclusive within each arm's schedule. Panel peak slots include both endpoints. Booked drawdowns allocate 1% of initial nominal per fill at signal or exit, without compounding or marking open positions. Peak original exposure exceeds capital. These are accounting proxies only.
- Paired 95% percentile intervals use 12,000 common signal-month resamples per multi-month panel including empty months, seed 10050, omitting undefined ratios. Resampling fixed post-admission ledgers describes uncertainty conditional on this sequence. It does not generate new allocation paths. Blocks preserve within-month clustering but miss cross-month dependence. Overlapping histories and repeated testing limit inference. Current-member survivorship, adjusted revisions, inherited gates, ideal auction and fixed-level liquidity, daily-bar sequencing and omitted incremental slippage, borrow and financing limit realism. Future holdout untouched.
