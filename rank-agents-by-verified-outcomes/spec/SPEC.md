# rank-agents-by-verified-outcomes

Rank agents/models/routes by verified outcome checks (Wilson lower bound), then by cost per run

## Goal
We know which agent/model/route actually completes outcomes reliably and cheaply, without being fooled by tiny samples.

## Steps
1. Collect runs: one JSON line per `lp pack check` run {agent, pack, ok, usd}.
2. `agent_board.py runs.jsonl --min-runs 5`.
3. Use it to pick default routes per pack.

## Edge cases
- Different packs have different difficulty: compare agents on the same pack set.
- Cost missing -> treated as 0; mark it.

## Don'ts
- Don't rank on raw pass rate with < 5 runs.
