<!-- lp:generated:start -->
# Leaderboards (games, sales, agents, contributors) (public packs): pack index

Space `leaderboards-public` · category enterprise · visibility public-approved · owner waleed

## enterprise

### block-leaderboard-cheating 1.0.0

Reject forged, replayed, out-of-range and burst score submissions and flag statistical outliers for review

Goal: Cheated scores never reach the board; suspicious ones are flagged for a human, not silently banned.

- path: `block-leaderboard-cheating/`
- keys: LB_HMAC_SECRET
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via stdlib-sqlite · reliability 7/7

### rank-agents-by-verified-outcomes 1.0.0

Rank agents/models/routes by verified outcome checks (Wilson lower bound), then by cost per run

Goal: We know which agent/model/route actually completes outcomes reliably and cheaply, without being fooled by tiny samples.

- path: `rank-agents-by-verified-outcomes/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via jsonl · reliability 7/7

### rank-sales-reps-from-crm 1.0.0

Rank sales reps by closed-won amount per month with win rate, straight from a CRM deals export

Goal: The team sees who closed the most this month, with win rate, from the CRM's own data.

- path: `rank-sales-reps-from-crm/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via csv · reliability 7/7

### run-a-score-leaderboard-with-seasons 1.0.0

Run a leaderboard: ingest signed scores, rank them (competition or dense ranking), reset per season and export CSV

Goal: Players see a correct ranked board per season, ties handled (1,2,2,4), and the board exports to CSV.

- path: `run-a-score-leaderboard-with-seasons/`
- keys: LB_HMAC_SECRET
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib-sqlite · reliability 7/7
<!-- lp:generated:end -->
