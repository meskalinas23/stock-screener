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
