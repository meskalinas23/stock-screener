# R-052 · Fixed nominal sizing by signal-close SPX regime

**The mapping failed both contribution requirements.** It reduced both booked drawdowns by more than 10%, but gave up 45.60% of full-period net contribution. Reused 2026 validation also worsened. This is a sizing diagnostic only. No signal was filtered, capped or replaced. No probability changed and no promotion is supported.

Guard | Equal | Sized | Result
---|---:|---:|---
Signal-booked drawdown, pp | 11.2885 | 8.6122 | Pass, down 23.71%
Exit-booked drawdown, pp | 15.3500 | 10.4826 | Pass, down 31.71%
Total contribution, pp | 19.2941 | 10.4955 | Fail, only 54.40% retained versus 90% required
Validation contribution, pp | −1.5466 | −2.4901 | Fail, down 0.9435 pp

The 3,702 continuous fills had 711 targets, 2,118 stops and 873 expiries. Both arms had 1,412 positive, zero flat and 2,290 negative trades. Target/fill stayed 19.206% and positive rate stayed 38.142%. Unweighted mean net per trade was 0.521%. The reset retained all 2,447 fills.

## Equal → sized

Period|Side|Regime|Fills|Target %|Positive %|Net/fill %|Total pp|Net/invested %|Peak %|Signal DD pp|Exit DD pp
---|---|---|---|---|---|---|---|---|---|---|---
Full|Both|all|3702|19.2058|38.1415|0.5212|19.2941 → 10.4955|0.5212 → 0.3303|211.0000 → 105.5000|11.2885 → 8.6122|15.3500 → 10.4826
Full|Both|bullish|2753|17.2539|36.8689|0.0241|0.6640 → 0.6640|0.0241 → 0.0241|97.0000 → 97.0000|8.9588 → 8.9588|9.3398 → 9.3398
Full|Both|bearish|126|15.8730|30.9524|-1.0248|-1.2913 → -0.1291|-1.0248 → -1.0248|40.0000 → 4.0000|2.5194 → 0.2519|1.8274 → 0.1827
Full|Both|neutral|823|26.2454|43.4994|2.4206|19.9214 → 9.9607|2.4206 → 2.4206|211.0000 → 105.5000|6.3854 → 3.1927|10.7676 → 5.3838
Full|Both|unknown|0|—|—|—|0.0000 → 0.0000|— → —|0.0000 → 0.0000|0 → 0|0 → 0
Full|LONG|all|2451|22.3582|41.8197|1.3453|32.9722 → 19.7116|1.3453 → 0.9518|211.0000 → 105.5000|12.1113 → 9.2840|16.3373 → 11.3190
Full|SHORT|all|1251|13.0296|30.9353|-1.0934|-13.6782 → -9.2161|-1.0934 → -0.8331|62.0000 → 48.0000|14.4041 → 9.8398|14.8216 → 10.3596
Earlier|Both|all|1269|16.0757|39.9527|0.2968|3.7661 → 4.1640|0.2968 → 0.3712|97.0000 → 97.0000|6.1262 → 4.6229|6.0482 → 4.9088
Recent|Both|all|2433|20.8385|37.1969|0.6382|15.5280 → 6.3315|0.6382 → 0.3081|211.0000 → 105.5000|11.2885 → 8.6122|15.3500 → 10.4826
Reset|Both|all|2447|20.7601|37.2293|0.6307|15.4331 → 6.2366|0.6307 → 0.3014|211.0000 → 105.5000|11.2885 → 8.6122|15.3500 → 10.4826
Development|Both|all|1281|21.1553|39.5004|1.3255|16.9797 → 8.7267|1.3255 → 0.9446|211.0000 → 105.5000|11.2885 → 8.6122|15.3500 → 10.4826
Validation|Both|all|1166|20.3259|34.7341|-0.1326|-1.5466 → -2.4901|-0.1326 → -0.2174|93.0000 → 93.0000|4.9283 → 4.9283|4.6237 → 4.6237

## Risk and opportunity cost

Full-period measure | Equal | Sized
---|---:|---:
Sum of weights across fills | 3,702 | 3,177.1
Mean contribution per eligible, pp | 0.005209 | 0.002834
Mean contribution per fill, pp | 0.005212 | 0.002835
Net per invested nominal | 0.5212% | 0.3303%
Peak occupied slots | 211 | 211
Peak gross entry notional | 211% | 105.5%
Peak initial stop risk | 10.55% | 5.275%
Loss p95 / p99 / worst, pp of initial nominal | 0.06749 / 0.12522 / 0.30238 | 0.05985 / 0.11418 / 0.28121

- Neutral trades lost 9.9607 points of contribution through smaller positions. Bearish losses shrank by 1.1622 points. Bullish exposure was unchanged. The long contribution fell from 32.9722 to 19.7116 points, while the short contribution improved from −13.6782 to −9.2161.
- [Monthly concentration](monthly.csv) includes every calendar month, including empty months. April 2025 alone had 384 fills, 358 neutral and 26 bearish. Its contribution fell from 24.9709 to 12.4634 points, a reduction larger than the full-period decline. No months were selected or excluded.
- Validation had 1,125 bullish and 41 neutral fills and no bearish sessions. Halving the positive neutral contribution explains the validation decline. Neither validation drawdown improved. This period cannot assess the bearish multiplier.

## Sized minus equal, paired 95% intervals in percentage points

Period|Side|Total|Per eligible|Per fill
---|---|---|---|---
Full|Both|[-38.062082, 9.875745]|[-0.009041, 0.002799]|[-0.009048, 0.002801]
Earlier|Both|[-3.593166, 5.970847]|[-0.003154, 0.004382]|[-0.003161, 0.004384]
Recent|Both|[-37.405894, 8.071729]|[-0.012824, 0.003539]|[-0.012824, 0.003539]
Reset|Both|[-37.405894, 8.071729]|[-0.012792, 0.003514]|[-0.012792, 0.003514]
Development|Both|[-35.754813, 8.721699]|[-0.020338, 0.007402]|[-0.020338, 0.007402]
Validation|Both|[-2.882075, 0.051589]|[-0.002583, 0.000045]|[-0.002583, 0.000045]


Paired percentile intervals use 12,000 draws of common signal calendar months including empty months, seed 10052. All denominators were defined in these draws. Total deltas are summed over the resampled horizon. Per-key ratios use resampled eligible or filled counts. The intervals span zero for all three full and validation estimates. Correlated overlap, persistent regimes, only three bearish episodes, cross-month dependence and nonstationarity limit inference. Reused history is exploratory. No future holdout was accessed.

## Offline reproduction

Frozen baseline `21d99432958f836a54cce92f23eb98af24da1427`. With the R-052 directory from this PR, supply [R-013](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) at `a5fb9f818bfdde91d6137008bd3b856b6383fc91` and [R-051](https://github.com/meskalinas23/stock-screener/tree/69ed438d89dd065a0212eaad23cb3ccc3c7ecf97/research/R-051) at `69ed438d89dd065a0212eaad23cb3ccc3c7ecf97` in the paths below. From repository root with Python 3.12.16 standard library run

```sh
python3 research/R-052/audit.py research/R-013 research/R-051
python3 research/R-052/verify.py
(cd research/R-052 && sha256sum -c outputs.sha256)
```

[Input manifest](inputs.sha256) covers all 12 files. Frozen calendar file SHA-256 `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`, decoded rows `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. Verified offsets, 503 frozen names, 88,512 bars for 454 represented stocks and 6,151 schedule keys. Preserved one-ULP closes above highs for IP 2023-01-20 and DOC 2023-10-04. Reconciled control dates, statuses, returns and 42 panels. Two runs matched [output hashes](outputs.sha256).


[R-051 hashes](r051.sha256) include labels.txt `e5b19c6bec01d8336363f1d758f4cc048f185f82cdf44bb8b17ee1721fc719c3`. All keys and 210 unweighted metric rows matched, with zero unknown labels. No index redownload or raw index levels. The full-0 through full-3 and reset-0 through reset-2 ledgers include every matched outcome, label and contribution.

## Accounting and limitations

- Continuous starts 2022-12-13 (1,008 sessions). Recent continuous and separate reset start 2024-12-16 (504 sessions). End 2026-12-18. Reset development ends in 2025. Original 25-session purges, eligibility gates, two continuous skips and frozen schedule remain. Next regular open, 5% fill stop, fixed signal SMA20, stop first for dual touches, adverse gaps at actual regular open, no extended-hours stops or favorable improvement, day-20 close expiry and 0.10 pp round trip proportional to notional. No breakeven or other rule changes.
- R-051 labels use completed signal close and SMA50 both strictly above SMA200 for bullish, both strictly below for bearish, otherwise neutral. Lock the multiplier at entry for either direction. Integer tenths encode bullish 10, neutral 5 and bearish 1. Contribution in points of initial nominal is trade percent net × units / 1,000, with 10 units for control and zero contribution on skips. Net per invested nominal divides summed multiplier × trade percent net by the sum of filled multipliers. Aggregate deployed notional counts repeated deployments.
- [Daily accounting](daily.csv) includes entry through exit inclusive. Gross exposure sums absolute entry notionals. Stop risk is 5% of gross, before gaps and costs. Separate daily signal and exit bookings use cumulative net from zero and peak-to-trough drawdown. Regime totals reconcile, and independent decimal checks compare each day with direct interval sums. [Metrics](metrics.csv), [tables](tables.md) and [intervals](intervals.csv) cover splits and sides. Blank ratios are undefined.
- Both arms exceed 100% peak gross exposure. This exercise models neither funded cash nor margin, compounding, reinvestment or mark-to-market. Current-member survivorship, adjustment revisions, daily sequencing, ideal auction and level liquidity, gap risk and omitted extra slippage, borrow and financing constrain interpretation. No live sizing change.
