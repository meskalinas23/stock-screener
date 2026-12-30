# R-062 · Close relative to the latest confirmed swing

**The joint hypothesis fails.** Target hits rose 5.15 percentage points overall and 8.03 points in reused 2026 validation. Only 67 validation fills qualified across ten months, short of the required 100. Full profitable fraction fell 0.32 points, and net per original opportunity fell from 0.521% to 0.041%. The 95th percentile loss worsened beyond the 10% relative limit in both periods. Insufficient evidence for promotion.

## Results by signal period

Period|Side|Group|Keys|Fills|Active months|Target %|Positive %|Net/fill %|Net/original %|Signal DD %|Exit DD %
---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|base|3704|3702|47|19.206|38.142|0.521|0.521|11.288|15.350
Full|Both|retained|193|193|38|24.352|37.824|0.789|0.041|1.244|1.299
Full|Both|excluded|3511|3509|47|18.923|38.159|0.506|0.480|10.242|14.310
Earlier|Both|base|1271|1269|25|16.076|39.953|0.297|0.296|6.126|6.048
Earlier|Both|retained|70|70|20|22.857|41.429|2.374|0.131|0.722|0.769
Earlier|Both|excluded|1201|1199|25|15.680|39.867|0.176|0.166|6.875|6.020
Recent|Both|base|2433|2433|23|20.838|37.197|0.638|0.638|11.288|15.350
Recent|Both|retained|123|123|19|25.203|35.772|-0.113|-0.006|1.244|1.346
Recent|Both|excluded|2310|2310|23|20.606|37.273|0.678|0.644|10.242|14.310
Reset|Both|base|2447|2447|23|20.760|37.229|0.631|0.631|11.288|15.350
Reset|Both|retained|124|124|19|25.000|36.290|-0.103|-0.005|1.232|1.334
Reset|Both|excluded|2323|2323|23|20.534|37.279|0.670|0.636|10.242|14.310
Development|Both|base|1281|1281|12|21.155|39.500|1.326|1.326|11.288|15.350
Development|Both|retained|57|57|9|21.053|29.825|-0.834|-0.037|1.232|1.334
Development|Both|excluded|1224|1224|12|21.160|39.951|1.426|1.363|10.242|14.310
Validation|Both|base|1166|1166|11|20.326|34.734|-0.133|-0.133|4.928|4.624
Validation|Both|retained|67|67|10|28.358|41.791|0.518|0.030|0.369|0.516
Validation|Both|excluded|1099|1099|11|19.836|34.304|-0.172|-0.162|4.836|4.968

## Retained minus baseline in percentage points with paired 95% intervals

Period|Side|Group|Hit Δ|Positive Δ|Net/fill Δ|Net/original Δ
---|---|---|---|---|---|---
Full|Both|retained|5.146 [-1.756, 11.079]|-0.318 [-8.261, 6.871]|0.268 [-1.424, 2.182]|-0.480 [-1.458, 0.308]
Earlier|Both|retained|6.781 [-4.920, 17.749]|1.476 [-14.182, 13.639]|2.077 [-2.522, 4.432]|-0.166 [-1.747, 0.723]
Recent|Both|retained|4.365 [-3.187, 14.403]|-1.425 [-9.082, 10.074]|-0.752 [-2.003, 1.146]|-0.644 [-1.789, 0.530]
Reset|Both|retained|4.240 [-3.197, 14.403]|-0.939 [-9.032, 10.074]|-0.734 [-1.999, 1.146]|-0.636 [-1.789, 0.531]
Development|Both|retained|-0.103 [-16.797, 30.934]|-9.676 [-30.145, 16.733]|-2.160 [-4.515, 2.818]|-1.363 [-2.979, 1.139]
Validation|Both|retained|8.032 [3.410, 14.316]|7.057 [0.898, 17.186]|0.651 [-0.399, 2.075]|0.162 [-0.511, 0.683]

## Findings

- The full sample retained 193 of 3,702 fills, averaging 3.94 fills per month. Of those, 47 hit target, 118 stopped and 28 expired. Another 26 profitable expiries brought the positive count to 73. Mean positive and negative net were +11.28% and −5.60%. The filter preserved 54 longs and 13 shorts in validation, with 19 targets, 39 stops and nine profitable expiries. Validation net per fill improved by 0.651 points, but the paired interval spans zero. Development net per fill was −0.834%.
- Full loss p95 rose from 6.75% to 9.88% (+46.34% relative). Validation p95 rose from 6.68% to 10.24% (+53.29%). Both p99 and both drawdown measures improved in each comparison. Fewer trades reduced exposure. Peak full slots fell from 211 to 11, and same-stock overlaps from 275 to nine. There were 21 retained adverse gaps averaging −8.26% overall and six averaging −9.36% in validation. No retained dual touches occurred. Sparse tail estimates are unstable.
- [Monthly contributions](monthly.csv) include all empty months. April 2025 contributed 112.00 of 152.24 summed full return points from just 15 retained fills, while March 2025 lost 74.39 points on 19 fills. Sums are unweighted across trades. Correlated signals limit the information in nominal trade counts.

## Offline reproduction

Use frozen comparison `21d99432958f836a54cce92f23eb98af24da1427` plus this PR's research/R-062 directory. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. From repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-062/audit.py research/R-013
python3 research/R-062/index_keys.py
(cd research/R-062 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified coverage and offsets, 503 frozen names, 454 represented stocks, 88,512 distinct bars, 3,704 continuous and 2,447 reset keys. Kept archived one-ULP close discrepancies for IP 2023-01-20 and DOC 2023-10-04. Reconciled entries, exits, net and 18 original control panels. Two runs matched [output hashes](outputs.sha256).

## Timing and checks

- Use prior lows for longs and highs for shorts over t−19 through t−1. Search t−17 through t−3 for the latest center strictly more extreme than all four neighbors two sessions either side. Confirmation is center plus two, always before t. A reverse search for a unique five-session extreme independently verified every center. A tied extreme cannot qualify, but an earlier strict pivot remains eligible. Keep only closes strictly above long support or below short resistance. No path or touch condition.
- [Decisions](decisions.csv) distinguish missing pivots, closes equal to level, closes beyond and retained signals. Full had 166 missing, 3,345 beyond and zero close ties. Reset had 111 missing, 2,212 beyond and zero close ties. Tied candidate centers appeared on 27 full and 17 reset keys. The [public decision index](keys.csv) identifies each R-013 schedule file by zero-based part and one-based data row excluding the header. Detailed prices remain in the offline replay only. The locally generated full-0 through full-3 and reset-0 through reset-2 CSVs record zero-based session indices, center and confirmation dates, neighboring prices, decisions and outcomes.
- Continuous 1,008 sessions from 2022-12-13 through 2026-12-18. Earlier ends before 2024-12-16, when recent and separately reset 504-session histories begin. Reset development ends in 2025. Validation reuses 2026. Preserve gates, 25-session purges and both original continuous skips. No regenerated signals or capacity restriction. Keep next regular open, fixed 5% stop with adverse gaps at open, fixed signal SMA20 without target improvement, stop priority, day 20 close expiry and 0.10 percentage point cost.
- [Side tables](tables.md), [metrics](metrics.csv) and [checks and intervals](intervals.csv) separate original, retained and excluded groups. Per_original uses all original panel keys with unselected and skipped keys at zero. Mean_eligible uses the group's own keys. Loss quantiles use floor(p × (n−1)) on negative net magnitudes. Same-stock overlap includes prior exit day within each schedule and cohort. Peak slots include both endpoints within each panel. Drawdowns book 1% fixed initial nominal per fill on signal or exit date without cash constraints, compounding or open marks.
- NumPy seed 10062, 12,000 paired moving-block draws per panel. Sample contiguous 63-session blocks with replacement including empty sessions and truncate the last block to panel length. Preserve whole signal-date cohorts and outcomes. Omit undefined ratios per metric. Retained development had 3 undefined fill-based draws combined, 33 long and 106 short. Full and validation combined had none. Boundary dates receive less weight. Cross-block shocks, overlapping schedules, repeated testing and reused validation limit inference. Current-name survivorship, adjusted price revisions, daily ambiguity, ideal liquidity and unmodeled slippage, financing and short borrow remain limitations. Future holdout untouched.
