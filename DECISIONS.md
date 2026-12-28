# Research decisions

ChatGPT records the reason for every accept, reject or inconclusive decision. A research candidate is not a live strategy change. The user must approve any deployment.

## Initial state
- No new strategy variant accepted or rejected by this coordination system.
- Existing live strategy remains unchanged.
- First step: R-000 audit existing evidence before selecting a new experiment.

## Decision record format
Task ID; evidence PR/commit; previous candidate ref; decision (ACCEPT_RESEARCH / REJECT / INCONCLUSIVE / BLOCKED); validated probability and uncertainty; net expectancy and risk tradeoffs; limitations; resulting candidate ref; reason for next experiment.

## R-000 — INCONCLUSIVE for promotion; audit completed (2026-12-28)
- Evidence [PR #1](https://github.com/meskalinas23/stock-screener/pull/1) / `cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98`; [metrics](https://github.com/meskalinas23/stock-screener/blob/cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98/research/R-000/metrics.md).
- Prior and retained research comparison candidate: `21d99432958f836a54cce92f23eb98af24da1427`, original signal-close/5% stop/SMA20 target. This is a descriptive benchmark, not an executable or independently profitable strategy.
- Baseline validation target-before-stop/all fills 21.40%, decided 25.85%; net +0.169% with interval spanning zero. 2 ATR stop improves target/fills to 26.77% and mean to +0.909%, but uncertainty overlaps zero, average loss grows from -5.48% to -9.77%, proxy drawdown rises ~83%, and no independent holdout or realistic close fill. Do not promote. All delayed entries have negative validation means; reject as improvements on available evidence, not definitive universal failure. Very tight retest fails nearly every recorded fill. No variant added to candidate.
- R-000 aggregation has been independently checked, original OHLCV fills have not. The same-close fill after complete closing data is the highest-priority correctable issue. R-001 isolates next-session-open execution on the original frozen signal cohort; no new indicators yet. Future volume/support filters should each be tested independently against the same base before combining, if the baseline execution is credible. Questions: Does execution timing materially alter target/fill and expectancy? Could expiry exclusion or correlated signal clusters explain apparent improvements? What new information is needed to make a real comparison?
- Review cycle 1 of 3 complete; no deployment or merge. 

## R-001 — REJECT as performance improvement; execution sensitivity audit completed (2026-12-28)
- Evidence [PR #2](https://github.com/meskalinas23/stock-screener/pull/2), `cc463e5c07a26d2aa44b6b18494fc0d0e29f787b`. Prior and retained comparison candidate `21d99432958f836a54cce92f23eb98af24da1427`; original same-close benchmark remains descriptive, not approved executable strategy. Next-open becomes a diagnostic execution arm, not a promoted strategy.
- Validation target/fills 21.40% vs 20.38%, net +0.169% vs -0.157%, DD proxy 4.107% vs 4.877%; paired confidence intervals include zero and validation deteriorates. Development improved, indicating regime dependence, not robust benefit. No promotion; no live change. Data aggregation and control reconciliation independently checked; raw bars still not archived.
- Next assignment R-002 doubles historical signal window to 1,008 trading sessions (approximately four years) per user direction, using the unchanged code/rules and fixed universe for both horizons, evaluating the same-close benchmark and next-open diagnostic separately. No added indicator or parameter tuning. A wider period should reveal whether the weak two-year evidence generalizes; mark current-constituent survivorship, overlapping positions and lack of untouched holdout. Separate earlier history from reused 2024–26 samples, preserve future final holdout. Questions: Does the longer period alter the apparent expectancy? Is the sign consistent across years/directions? How much is survivorship, overlap or cohort drift? 
- Review cycle 2 of 3 complete. R-002 will be the final pilot assignment; pause queue after review, not the event trigger.
