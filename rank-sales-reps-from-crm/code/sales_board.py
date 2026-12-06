#!/usr/bin/env python3
"""Sales leaderboard from a CRM deals export: rank reps by closed-won amount per month (season), with win rate.
usage: sales_board.py deals.csv [--month YYYY-MM]    deals.csv: id,owner,amount,stage,closed (YYYY-MM-DD or empty)"""
import argparse, csv
from collections import defaultdict

ap = argparse.ArgumentParser(); ap.add_argument("csv"); ap.add_argument("--month")
a = ap.parse_args()
won, closed = defaultdict(float), defaultdict(int)
wins = defaultdict(int)
for r in csv.DictReader(open(a.csv)):
    if r["stage"] not in ("won", "lost") or (a.month and not r["closed"].startswith(a.month)):
        continue
    closed[r["owner"]] += 1
    if r["stage"] == "won":
        won[r["owner"]] += float(r["amount"]); wins[r["owner"]] += 1
rows = sorted(closed, key=lambda o: (-won[o], o))
print("rank,owner,won_amount,deals_won,win_rate_pct")
rank, prev = 0, None
for i, o in enumerate(rows, 1):
    if won[o] != prev:
        rank, prev = i, won[o]
    print("%d,%s,%.2f,%d,%.0f" % (rank, o, won[o], wins[o], 100 * wins[o] / closed[o]))
