# R-084 • Stock selection at fixed daily long counts

**The diagnostic missed the required improvements.** Against 10,000 same-date random draws, R-083 gained 1.87 percentage points in long SMA20 hits and 1.39 points in profitable share over the full sample. In reused validation the gains were 1.24 and 2.90 points. Only validation profitable share cleared 2 points. The paired validation target interval crossed zero. No promotion.

The filter retained 291 validation longs on 97 mixed dates across 11 months, clearing the sample requirement. Long net per fill and per original key exceeded the random means in both periods. Pooled net exceeded both random medians. Full signal-date drawdown was 6.396% versus a 5.712% median, about 12% worse and above the 10% ceiling. Full exit drawdown worsened about 9.7%. Other pooled drawdown and tail checks passed.

## Conditional random comparison

Rates and net returns are percentages. DD is booked drawdown at 1% nominal. The range covers the central 95% of random outcomes. Percentile is the fraction below the filter plus half of ties in percent, with higher values indicating greater risk for losses and drawdowns.

Period|Side|Metric|Filter|Mean|Median|Random range|Percentile
---|---|---|---|---|---|---|---
Full|LONG|target_fill|22.401|20.531|20.520|19.265 to 21.774|99.895
Full|LONG|positive_pct|41.577|40.189|40.233|38.799 to 41.487|98.040
Full|LONG|mean_fill|0.736|0.730|0.732|0.490 to 0.966|51.280
Full|LONG|mean_eligible|0.335|0.332|0.333|0.223 to 0.440|51.280
Full|Both|mean_fill|0.033|0.030|0.031|-0.084 to 0.141|51.280
Full|Both|mean_eligible|0.021|0.019|0.020|-0.053 to 0.090|51.280
Full|Both|dd_signal|6.396|5.729|5.712|4.821 to 6.700|91.660
Full|Both|dd_exit|6.575|5.999|5.991|5.062 to 7.011|88.060
Full|Both|loss_p95|6.796|6.645|6.609|6.477 to 6.865|87.735
Full|Both|loss_p99|11.607|11.571|11.607|10.741 to 12.513|53.725
Validation|LONG|target_fill|22.520|21.282|21.180|19.035 to 23.592|86.310
Validation|LONG|positive_pct|37.802|34.903|34.853|32.440 to 37.534|98.660
Validation|LONG|mean_fill|0.229|-0.049|-0.049|-0.479 to 0.382|89.540
Validation|LONG|mean_eligible|0.110|-0.023|-0.023|-0.230 to 0.183|89.540
Validation|Both|mean_fill|0.099|-0.037|-0.037|-0.247 to 0.174|89.540
Validation|Both|mean_eligible|0.065|-0.024|-0.024|-0.162 to 0.114|89.540
Validation|Both|dd_signal|2.522|2.388|2.360|1.879 to 3.070|70.120
Validation|Both|dd_exit|2.212|2.203|2.184|1.707 to 2.809|54.100
Validation|Both|loss_p95|6.408|6.345|6.307|6.019 to 6.865|67.180
Validation|Both|loss_p99|12.522|12.672|12.522|12.522 to 12.823|25.095

## Attribution for longs

Allocation equals expected random minus all R-076 longs. Selection equals R-083 minus exact random expectation. Their sum is the total change in percentage points. Intervals cover selection only. Net per eligible key includes zero returns for rejected signals and skips. Mixed rows use keys on mixed dates.

Period|Dates|Metric|R-076|Expected|R-083|Allocation|Selection|Total|Paired 95%|Undefined
---|---|---|---|---|---|---|---|---|---|---
Full|all|target_fill|22.358|20.537|22.401|-1.821|1.864|0.043|0.846 to 3.206|0
Full|all|positive_pct|41.820|40.200|41.577|-1.620|1.377|-0.243|0.069 to 2.695|0
Full|all|mean_fill|1.345|0.731|0.736|-0.614|0.005|-0.609|-0.211 to 0.243|0
Full|all|mean_eligible|1.344|0.333|0.335|-1.012|0.002|-1.009|-0.100 to 0.115|0
Full|mixed|target_fill|22.067|21.589|24.212|-0.478|2.623|2.145|1.172 to 4.874|0
Full|mixed|positive_pct|40.397|40.559|42.497|0.162|1.938|2.100|0.100 to 3.868|0
Full|mixed|mean_fill|1.228|1.032|1.039|-0.196|0.007|-0.189|-0.304 to 0.353|0
Full|mixed|mean_eligible|1.227|0.477|0.481|-0.750|0.003|-0.747|-0.145 to 0.165|0
Validation|all|target_fill|21.622|21.291|22.520|-0.331|1.230|0.898|-0.929 to 3.188|0
Validation|all|positive_pct|34.620|34.916|37.802|0.295|2.886|3.181|0.733 to 5.695|0
Validation|all|mean_fill|0.003|-0.047|0.229|-0.049|0.275|0.226|-0.077 to 0.704|0
Validation|all|mean_eligible|0.003|-0.022|0.110|-0.025|0.132|0.107|-0.041 to 0.312|0
Validation|mixed|target_fill|20.786|21.104|22.680|0.319|1.576|1.895|-1.303 to 4.344|0
Validation|mixed|positive_pct|34.534|36.163|39.863|1.630|3.699|5.329|1.028 to 8.033|0
Validation|mixed|mean_fill|0.038|0.191|0.545|0.153|0.353|0.507|-0.107 to 0.972|0
Validation|mixed|mean_eligible|0.038|0.091|0.259|0.053|0.168|0.221|-0.056 to 0.423|0

The full long target rate barely changed against all longs because stock selection offset the adverse date allocation. Full long net per fill lost about 0.61 points from allocation, with only 0.005 points gained from selection. Validation selection added 0.275 points per fill, but the paired interval includes zero.

## Daily counts

Period|No long fills|Keep zero|Keep all|Mixed dates|Selected on mixed dates|Mixed months
---|---|---|---|---|---|---
Full|444|140|186|238|793|42
Earlier|266|95|77|77|223|22
Recent|178|74|91|161|570|21
Reset|177|75|92|160|569|21
Development|114|34|50|63|278|10
Validation|63|41|42|97|291|11

## Design and checks

Each date uses a uniform permutation of ranks over the sorted union of eligible long tickers, NumPy default_rng seed 84, in chronological order. Each schedule takes its k lowest ranks from its own n valid long fills. Shared ranks pair overlapping schedules and panel slices reuse the same draws. All 10,000 counts per date were verified, including deterministic zero and full retention. Skips stay zero. All shorts remain fixed. The 10,437 full and 2,868 validation short days cost 86.975 and 23.900 summed trade points respectively in each arm. Realized fill counts make this a retrospective attribution benchmark. It cannot be traded as specified.

The frozen filter uses 20 × (signal high − low) ≤ signal close with exact stored prices. No missing long signal bars or ties. Full retained 1,116 long fills plus two skips, validation 373 fills. The filter removed 1,335 full and 404 validation fills. The same counts apply to every random draw. Daily and monthly long entry frequencies are identical. No replacements, thresholds, dates or rules were selected after observing outcomes.

[Daily counts](dates.csv) include empty sessions and expected sums. [Reconciliation](reconciliation.csv) compares k/n inclusion weights with simulation for additive totals, using six Monte Carlo standard errors plus numerical tolerance as a consistency check. Expected hits, positive trades and net sums also match the daily totals independently. Selected and removed expectations sum to the original long totals. [Random summaries](random.csv) include all panels, long complements and mixed-date selections. Removed rows describe the trades left out, with per-key contributions divided by all long keys. Overlap counts refer to the intact selected schedule. Loss percentiles use lower order statistics among negative returns.

[Attribution](attribution.csv) uses 12,000 common noncircular 63-session moving-block resamples per panel, seed 10084, including empty dates and a truncated last block. Each draw aggregates the filter and conditional expected numerators and denominators by signal date before division. These intervals measure date uncertainty. Random ranges instead describe variation across stock draws conditional on the observed dates. Neither establishes an independent edge. Stocks can differ systematically in risk and are not exchangeable in practice.

Use only the archived next-open arm. Full covers 1,008 sessions ending 2026-12-18 split into two 504-session panels at 2024-12-16. Reset uses the last 504 independently, with development before 2026 and reused validation from January 2026. Each frozen schedule retains exclusions of 41 split, 68 end and 84 unresolved keys. Both arms retain fixed signal SMA20, except full short cover at 95% of entry when SMA20 is strictly lower. Fixed 5% stop wins ties, adverse gaps execute at open, favorable gaps receive no improvement. Expire at the 20th session close counting entry as one. Charge 0.10 pp round trip plus 3 pp × short calendar days / 360 once at exit. Same-day borrow is zero.

[Tables](tables.md) and [metrics](metrics.csv) cover both arms for all six panels, sides and subsets. Subsets use the signal mask before execution. Net/key uses subset keys, per_original divides by all panel-side keys. Overlaps count entries through the previous same-name exit in each intact arm. Peak slots include same-day exits. Booked drawdowns sum 1% fixed nominal per fill by signal or exit date without compounding or marking open positions. Uncapped simultaneous exposures can exceed capital.

The reproduced [R-083 intervals](intervals.csv) compare against unfiltered R-076. [Monthly totals](monthly.csv) and [excluded outcomes](changes.csv) retain that comparison. April 2025 alone accounted for about 90% of the full decrease in summed returns versus all trades. Overlapping positions, correlated entries, few independent blocks, survivor selection, repeated validation, hypothetical borrow, daily ambiguity and unmodeled auction slippage limit inference. No new data, regime tests or final holdout.

## Reproduce offline

Use baseline `21d99432958f836a54cce92f23eb98af24da1427` with this PR's research/R-084 directory and [R-083 PR #84](https://github.com/meskalinas23/stock-screener/tree/f24d15bc30d19c034cc2a4879665ae2700eb94b7/research/R-083) at research/R-083 from immutable head `f24d15bc30d19c034cc2a4879665ae2700eb94b7` and [R-076 PR #77](https://github.com/meskalinas23/stock-screener/tree/6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7/research/R-076) at research/R-076 from immutable head `6ffa4a55181f3654f4bed2d48f6bc1b2be2c37a7` and [R-075 PR #76](https://github.com/meskalinas23/stock-screener/tree/1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767/research/R-075) at research/R-075 from immutable head `1cd6d9c42bcd1e2b386f5cfa6c87ade5c6193767` and [R-071 PR #72](https://github.com/meskalinas23/stock-screener/tree/1205a85e4b1362a773830c9fb0070ecf71413037/research/R-071) at research/R-071 from immutable head `1205a85e4b1362a773830c9fb0070ecf71413037`. Place the unchanged [R-013 archive](https://github.com/meskalinas23/stock-screener/tree/a5fb9f818bfdde91d6137008bd3b856b6383fc91/research/R-013) from PR #14 immutable head `a5fb9f818bfdde91d6137008bd3b856b6383fc91` at research/R-013. For reconciliation place [R-070 PR #71](https://github.com/meskalinas23/stock-screener/tree/8a2c9d47ed581d49ee0541514065ad5b9d9acf6f/research/R-070) at research/R-070 from immutable head `8a2c9d47ed581d49ee0541514065ad5b9d9acf6f`. Use fresh directories. From the repository root with Python 3.12.16 and NumPy 2.3.5 run

```sh
python3 research/R-070/audit.py research/R-013
(cd research/R-070 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-071/audit.py research/R-013 research/R-070
(cd research/R-071 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-075/audit.py research/R-013 research/R-071
(cd research/R-075 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-076/audit.py research/R-013 research/R-075
(cd research/R-076 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-083/audit.py research/R-013 research/R-076
(cd research/R-083 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
python3 research/R-084/audit.py research/R-013 research/R-083
(cd research/R-084 && sha256sum -c outputs.sha256 && sha256sum -c local.sha256)
```

[Input hashes](inputs.sha256) cover 12 files including frozen.json `233a57f8174814e1234bb0111f89f2a05ffce28bd9ce2c0882772e0f9362bffb`. Decoded rows SHA-256 `54984975597a6694bd5e0b295f7e61e7869e55622d7b10e9c8b1f31e3f0b5467`, OHLC `a6f2408ab426b1ecdaed21436b472efd15a9e9e9950013abbb40496b703f149c`. All 18 control panels reproduced. The 88,512 distinct archived bars cover 454 represented names from a 503-name universe. Two one-ULP close/high discrepancies were retained (IP 2023-01-20 and DOC 2023-10-04).

Two runs matched byte for byte. See [output hashes](outputs.sha256) and [local ledger hashes](local.sha256). Keep keyed ledgers local. No live edits or merge.

The local draw ledgers encode draw inclusion as packed hexadecimal bits in draw order, most significant bit first. The R-083 local ledgers contain their keyed outcomes. Only hashes and aggregate evidence are published.
