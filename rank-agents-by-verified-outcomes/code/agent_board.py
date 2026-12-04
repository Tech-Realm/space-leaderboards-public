#!/usr/bin/env python3
"""Agent leaderboard: rank agents (or models/routes) by verified outcome checks, using the Wilson lower bound of the pass
rate so 1/1 does not beat 48/50, then by average cost. Input: JSONL runs {agent, pack, ok, usd?} (e.g. from lp runs/).
usage: agent_board.py runs.jsonl [--min-runs 1]"""
import argparse, json, math
from collections import defaultdict


def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0
    p = k / n
    return (p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / (1 + z * z / n)


ap = argparse.ArgumentParser(); ap.add_argument("jsonl"); ap.add_argument("--min-runs", type=int, default=1)
a = ap.parse_args()
st = defaultdict(lambda: {"n": 0, "k": 0, "usd": 0.0, "packs": set()})
for line in open(a.jsonl):
    if line.strip():
        r = json.loads(line); s = st[r["agent"]]
        s["n"] += 1; s["k"] += bool(r["ok"]); s["usd"] += float(r.get("usd") or 0); s["packs"].add(r["pack"])
rows = [(ag, s) for ag, s in st.items() if s["n"] >= a.min_runs]
rows.sort(key=lambda x: (-wilson(x[1]["k"], x[1]["n"]), x[1]["usd"] / x[1]["n"], x[0]))
print("rank,agent,passed,runs,wilson_lb,avg_usd,distinct_packs")
for i, (ag, s) in enumerate(rows, 1):
    print("%d,%s,%d,%d,%.3f,%.4f,%d" % (i, ag, s["k"], s["n"], wilson(s["k"], s["n"]), s["usd"] / s["n"], len(s["packs"])))
