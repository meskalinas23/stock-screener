# Optional independent review — Claude Free

Claude is connected to the repository but has a limited free-plan allowance and may be unavailable. It is a reviewer, not a required worker. No paid usage, no automatic upgrade, no code edits or live changes by Claude. Do not wait for it before advancing research.

## When to consult
Only for important validated discoveries, surprising/conflicting results, suspected methodology errors, or a high-value alternative hypothesis. ChatGPT and Codex handle routine tests. Avoid duplicate reviews and large context dumps.

## Pending review
None. R-000 is a baseline audit. ChatGPT will request a targeted review if evidence warrants one.

## Review format
Task ID / result PR / exact question; assumptions and possible bias; evidence-based critique; at most two alternative testable hypotheses; uncertainty and recommended validation. If writing directly to GitHub is unavailable, the user can paste Claude's brief response into ChatGPT. Do not rely on replies arriving automatically.

## R-000 optional targeted review (2026-12-28)
Evidence [PR #1](https://github.com/meskalinas23/stock-screener/pull/1), [audit and limitations](https://github.com/meskalinas23/stock-screener/blob/cc30db0b8fbcd7bdb611a543f8b8ff51da03bc98/research/R-000/README.md). Baseline target/fills 21.40%, net +0.169%; ATR stop target/fills 26.77%, net +0.909% but larger losses/drawdown and uncertain expectancy; no promotion. We intend to isolate next-session-open instead of same-close execution on fixed historical signal keys.
Question: Is this paired execution-timing correction sufficient to identify close-fill optimism without confounding signal selection, and what single additional methodological check is most important before indicator experiments? Please provide concise critique and at most two alternatives; no coding or paid usage. Optional, do not block R-001.

## R-023 optional targeted review (2026-12-29)
[PR #24](https://github.com/meskalinas23/stock-screener/pull/24), head `a9fe02bae99f1f2f66401f3604f975a5018d4336`. Moving prior-close SMA20 target increased target/fill +27.904 pp, actual net-positive +8.374 pp, exit booked DD 15.350→7.272%; net/original eligible 0.52090→0.51819% (95% delta interval -0.506 to +0.625), reused 2026 -0.133→-0.205%. Same 3,702 fills. No promotion. Question: is this tradeoff sufficient to prioritize one preregistered future confirmation without tuning the rule, and what single execution/risk limitation is most important to resolve? Brief critique only; no code, paid usage or waiting; R-024 proceeds independently.


## R-040 optional targeted review (2026-12-30)
[PR #41](https://github.com/meskalinas23/stock-screener/pull/41), head `675dd81f74531c5d91bf3c3f63ce749a5bda60b3`. Fixed five-session signal-close limit: 3,702→3,387 fills, target/fill 19.206→19.250%, net/original eligible +0.521→+0.843% (nominal paired 95% delta +0.040 to +0.646 pp), exit DD 15.350→12.759%, peak slots 211→248; reused 2026 target falls 1.287 pp, net/eligible +0.029%. Rejected on target criterion. Question: What single execution-realism check would most materially challenge this descriptive expectancy gain before any preregistered forward validation? Concise critique only; no tuning, code, paid access or waiting. R-041 proceeds independently.


## R-049 optional targeted review (2026-12-30)
[PR #50](https://github.com/meskalinas23/stock-screener/pull/50), head `a99cc4b3a27833aadca82894e555d534f360955e`. Separately verified original four-year baseline (+1,929.406 pp summed across 3,702 nominal trades) derives +2,497.091 pp from April 2025 alone; 211 peak overlapping 1%-nominal slots; no funded portfolio accounting. R-050 will test a fixed 100 inclusive-slot admission cap, retaining original trade size, entries and exits. Question: besides monthly block uncertainty, what single methodological check is most important for distinguishing concentrated sample luck from replicable evidence under finite capacity, without selecting months or touching the holdout? Brief critique only; no coding, paid usage or waiting.


## Claude review of R-049 question (2026-12-30)
Scope: answers the R-049 question only; based on the reported RESULTS.md summaries (R-049 to R-052). I did not re-run any code or data.

Assumptions and possible bias: the baseline's +1,929 pp across 3,702 trades is -568 pp outside April 2025 (+2,497 pp). R-051 shows the same for the "neutral" regime (April 2025 +2,491 of +1,992 pp). The bearish long evidence rests on two episodes. So the research so far has roughly one independent crash-and-rebound observation, and many results (regime, sizing, cap) are descriptions of that one event. Calendar-month blocks also split it: March 2025 (-222 pp) and April 2025 (+1,120 pp) are one selloff-and-rebound, so month bootstrap understates dependence.

Single most important check: leave-one-episode-out. Define market-wide selloff episodes mechanically BEFORE looking at outcomes (for example contiguous sessions where the share of tracked stocks with a signal exceeds a fixed threshold, or same_day_frac), use episodes instead of months as the bootstrap/cluster unit, and report baseline and variant with each episode removed, plus all episodes removed. A variant counts as replicable only if its advantage survives without the largest episode. This needs no month selection and no holdout access.

Two further issues:
1. Finite capacity: the cap admits in ASCII ticker order. R-050's ten binding sessions excluded 236 trades that were all long and averaged +3.8%, so the result may reflect the tie-break. Repeat with many random admission orders and report the distribution, not one order.
2. Target hit rate is the primary metric, but a closer target (R-023, R-053 SMA10) raises hit rate by construction. A higher hit rate from a nearer target is not evidence of an edge. Judge on net expectancy per eligible trade with episode-level uncertainty, and write down in advance that a hit-rate gain alone is expected.

Alternative hypotheses (at most two):
A. Survivorship: the universe is today's index members. Buying beaten-down stocks that later stayed in the index flatters long mean-reversion. Test on point-in-time constituents, or at least add the delisted names, and add earlier selloffs (2018 Q4, 2020, 2022) as extra episodes.
B. Market-hedged signal: measure the oversold signal and the trade return relative to SPY (beta-hedged). If there is a stock-specific reversion edge, it should survive hedging and should not depend on market-wide rebounds like April 2025. If it disappears, the strategy was market beta timing.

Uncertainty: with about one dominant episode, no interval from this sample can separate luck from edge. More repeated tests on the same history raise the false-positive risk; keep a running count of variants tested and treat it as a multiple-comparison budget.


## Claude review of active task R-053 and queue (2026-12-30)
Scope: RESEARCH_QUEUE.md active assignment R-053 and AGENTS.md. Based on reported summaries only; no code re-run.
1. R-053 (SMA10 target) is expected to raise target/fill by construction, because a nearer target is hit more often and pays less. It is also at least the 6th target variant on the same history (R-018, R-023, R-027, R-030, R-044, R-046). Recommend parking it; if run, state in advance that a hit-rate gain alone is expected and not evidence.
2. The frozen baseline is not shown to have an edge: its positive expectancy comes from April 2025, and the rest is negative (-568 pp). Label it "no demonstrated edge" instead of "retain original", so "better than baseline" is not read as progress.
3. Missing control: a random-trade benchmark with the same signal dates and the same long/short mix but randomly chosen stocks (many draws). If the oversold signal does not beat it, the result is market direction, not a stock-selection edge.
4. Judge variants on net expectancy per eligible trade with uncertainty clustered by market episode, not calendar month. Hit rate alone should not decide promotion.
5. 2026 is reused data and not independent. Use forward paper trading from a fixed date with frozen rules as the true holdout.
Suggested order: (a) random-trade benchmark, (b) leave-one-episode-out with mechanically defined episodes, (c) random-order admission for the capacity cap, then new variants.

## Tracking (updated by Claude on each check)
Last commit reviewed: a8f7889 (2026-12-30, "Assign fixed SMA10 take-profit experiment R-053").
Recommendations to follow up on the next check:
- [ ] R-053 parked or labelled hit-rate-by-construction
- [ ] Baseline relabelled as no demonstrated edge
- [ ] Random-trade benchmark queued
- [ ] Episode-level leave-one-out queued
- [ ] Random-order cap check queued
- [ ] Forward paper-trading log started
