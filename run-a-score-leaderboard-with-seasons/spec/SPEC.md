# run-a-score-leaderboard-with-seasons

Run a leaderboard: ingest signed scores, rank them (competition or dense ranking), reset per season and export CSV

## Goal
Players see a correct ranked board per season, ties handled (1,2,2,4), and the board exports to CSV.

## Steps
1. Pick the board and season keys (e.g. board=game, season=2026-12).
2. Clients submit {board, season, player, score, ts, nonce, sig} with sig = HMAC(LB_HMAC_SECRET, fields) computed server-side by the game server.
3. `leaderboard.py ingest scores.jsonl` then `top --board B --season S [--mode dense] --csv`.
4. New season = new season key; old seasons stay queryable.

## Edge cases
- Equal scores: competition ranking (1,2,2,4) by default; dense (1,2,2,3) on request.
- Best score per player counts (max); change to sum for cumulative boards.

## Don'ts
- Don't sign scores in the browser (the secret would leak).
- Don't delete old seasons.
