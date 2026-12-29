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
