# rank-sales-reps-from-crm

Rank sales reps by closed-won amount per month with win rate, straight from a CRM deals export

## Goal
The team sees who closed the most this month, with win rate, from the CRM's own data.

## Steps
1. Export deals with owner, amount, stage, closed date (crm/run-a-crm-pipeline export-csv deals, or Twenty/EspoCRM export).
2. `sales_board.py deals.csv --month YYYY-MM` -> CSV ranking.
3. Post the top 3 to the team channel (sharing-and-notifications) after review.

## Edge cases
- Deals without a close date are ignored.
- Currency mix: convert before ranking.

## Don'ts
- Don't publish individual figures outside the team.
