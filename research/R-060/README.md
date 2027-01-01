# R-060 · Rolling 63-session omissions

**The strict robustness hypothesis fails.** Net per remaining original opportunity was positive in 928 of 946 full windows (98.10%). All 18 failures overlap. Their start dates range from March 12 to April 4, 2025. These windows describe sensitivity to a single historical episode. They do not represent 18 independent losses or a rule for avoiding particular dates.

## Net return per remaining eligible signal

Period|Side|Baseline %|Min %|Median %|Max %|Positive windows|Positive %
---|---|---|---|---|---|---|---
Full|Both|0.5209|-0.1040|0.5344|0.9209|928/946|98.10
Full|LONG|1.3442|0.3366|1.3477|2.1718|946/946|100.00
Full|SHORT|-1.0934|-1.2625|-1.1065|-0.8890|0/946|0.00
Earlier|Both|0.2963|-0.4066|0.3165|0.7494|380/442|85.97
Earlier|LONG|1.7670|0.5626|1.8114|2.3623|442/442|100.00
Earlier|SHORT|-1.4952|-1.7836|-1.4873|-1.1041|0/442|0.00
Recent|Both|0.6382|-0.3662|0.6759|1.3199|419/442|94.80
Recent|LONG|1.1760|-0.3786|1.2045|2.3804|423/442|95.70
Recent|SHORT|-0.7538|-1.0354|-0.7658|-0.2372|0/442|0.00
Reset|Both|0.6307|-0.3684|0.6673|1.3016|419/442|94.80
Reset|LONG|1.1672|-0.3786|1.1949|2.3545|423/442|95.70
Reset|SHORT|-0.7577|-1.0380|-0.7701|-0.2461|0/442|0.00
Development|Both|1.3255|-0.7174|1.4269|3.2995|178/199|89.45
Development|LONG|2.0830|-0.8495|2.1001|5.4675|180/199|90.45
Development|SHORT|-1.2287|-1.8791|-1.1117|0.1663|9/199|4.52
Validation|Both|-0.1326|-0.4806|-0.2923|0.3209|41/181|22.65
Validation|LONG|0.0027|-0.4189|-0.2467|0.5832|44/181|24.31
Validation|SHORT|-0.4030|-0.8505|-0.3339|0.0087|1/181|0.55

The lowest full result followed omission of signals from April 4 through July 7, 2025, inclusive. That cohort contained 493 fills (154 targets, 210 stops, 129 expiries). Their summed net of 2,263.24 return points exceeded the complete 1,929.41 points. With those signals removed, 3,211 eligible keys including two skips contributed −333.84 points. Net per eligible fell from +0.5209% to −0.1040%, a change of −0.6249 percentage points. Summed trade returns ignore sizing and are not portfolio performance.

Measure | Complete full history | Minimum-net omission | Signed change
---|---:|---:|---:
Fills | 3,702 | 3,209 | −493
Target/fill % | 19.206 | 17.357 | −1.848
Positive/fill % | 38.142 | 36.055 | −2.087
Net/fill % | 0.521 | −0.104 | −0.625
Peak slots | 211 | 143 | −68
Signal DD % | 11.288 | 12.060 | +0.771
Exit DD % | 15.350 | 13.779 | −1.571

Full longs stayed positive across all omissions and full shorts stayed negative. Recent longs failed in 19 windows. Reused validation began negative and was positive after only 41 of 181 omissions. Side breakdowns describe the original trades, with no selection changes.

## Baseline uncertainty

Metric | Full baseline % | 95% moving-block interval %
---|---:|---:
Target/fill | 19.206 | 16.030 to 22.185
Positive/fill | 38.142 | 34.826 to 42.563
Net/fill | 0.521 | −0.288 to 1.534
Net/eligible | 0.521 | −0.288 to 1.533

[Intervals](bootstrap.csv) describe sampling variation in the complete schedules. The omission minima and maxima instead describe deterministic deletions. For each panel, NumPy seed 10060 generates 12,000 draws of uniformly sampled contiguous 63-session blocks with replacement. All same-date keys stay together. Empty sessions count. Concatenate to the original length and truncate the last block as needed. Starts range from the first session to the last complete block start without wrapping. Endpoint observations therefore receive less weight. Dependence within blocks survives, while links across sampled boundaries may break. Overlapping windows share 62 sessions with their immediate neighbors. Neither window counts nor bootstrap draws provide independent new evidence.

## Offline reproduction

Use original baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-060 directory. Place the unmodified [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. Run from repository root under Python 3.12.16 with NumPy 2.3.5.

```sh
python3 research/R-060/audit.py research/R-013
(cd research/R-060 && sha256sum -c outputs.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks, 3,704 continuous and 2,447 reset keys, 3,702 and 2,447 fills. Preserved one-ULP closes above highs for DOC 2023-10-04 and IP 2023-01-20. Replayed original occupancy anchors and next-open outcomes, checked panel metrics and independently reconciled every combined full-window denominator and net against the ledger. Recounted daily slots across original trade lifetimes for all 18 failed windows. Two runs matched [output hashes](outputs.sha256).

## Scope and evidence

- Continuous 1,008 sessions from 2022-12-13 to 2026-12-18. Earlier ends before 2024-12-16, when recent and separately reset 504-session histories begin. Reset development ends in 2025 (261 sessions) and reused 2026 validation contains 243 sessions. Windows stay inside each panel. Schedules overlap and are never pooled.
- Keep original signal gates, both 25-session purges and skips. Use actual next regular open, fixed 5% stop with adverse gaps at open, fixed signal SMA20 without favorable improvement, stop priority on dual touches, day 20 close expiry and 0.10 percentage point round trip. Remove by inclusive signal date only. Keep whole remaining trades even across omitted periods and panel boundaries. Never regenerate or replace opportunities.
- [Baseline](baseline.csv), [summary](summary.csv) and 7,956 panel-window records in windows-00.csv through windows-12.csv include both sides and combined. Delta equals remaining minus complete panel. Omitted contributions use original panel denominators. Frequency is fills per 21 remaining signal sessions. Blank ratios are flagged in undefined. Same-stock overlap checks prior surviving positions across the originating schedule. Panel peak slots include both entry and exit sessions. Loss percentiles use floor(p × (n−1)) among negative net magnitudes.
- Signal and exit drawdowns book returns at 1% fixed initial nominal per fill without compounding, marking open positions or cash limits. Peak nominal exposure exceeds initial capital. Current-name survivorship, adjusted price revisions, repeated testing, idealized auction and level fills, daily sequencing, liquidity, additional slippage, borrow and financing limit inference. No holdout used.
