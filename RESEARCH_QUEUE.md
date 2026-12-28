# Research queue

Only ChatGPT (research director) assigns experiments here. Codex reads this file from main and handles exactly one task at a time. After reporting a result PR it waits for a new task ID.

## Active assignment — R-000
Status: READY
Type: baseline audit (not a new indicator)
Baseline reference: current existing stock-screener backfill and lab; record the exact source commit used.

### Objective
Verify the current mean-reversion baseline and the already-requested confirmation-entry / stop / retest experiments (including Section 6 if present). We must understand the existing results before choosing the next single modification.

### Work
- Inspect backfill.py and docs/lab.html; identify the baseline, confirmation variants, section 6 variants, exact eligibility, execution/exit logic, split dates, costs, and sample sizes.
- Compare existing baseline and each completed variant on the same evaluation period. Report win probability, expectancy, uncertainty and any leakage, fill or duplicate-signal concerns.
- Reuse existing results if reproducible and current. Rerun only if needed to validate inconsistent or missing results; do not invent data.
- If an earlier Codex job is still active, finish it safely or wait; do not run a conflicting duplicate. No new indicator in this task.
- Publish evidence in a PR titled "Research result: R-000". Include the comparison metrics specified in AGENTS.md and clear limitations. Do not deploy or merge experimental code.

### Completion
A reproducible audit of existing results, or a documented blocker. ChatGPT will review and choose R-001 only after R-000 is reported.

Next assignment: not yet chosen; depends on R-000.
