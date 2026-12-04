#!/usr/bin/env python3
"""Leaderboards: signed score ingestion, anti-cheat basics, ranking (competition/dense), seasons, export. stdlib + sqlite.

usage: leaderboard.py --db F ingest scores.jsonl [--secret-env LB_HMAC_SECRET] [--board B]
       leaderboard.py --db F top [--board B] [--season S] [--n 10] [--mode competition|dense] [--csv]
       leaderboard.py --db F rejected | selftest
Scores: {"board","season","player","score","ts","nonce","sig"}  sig = HMAC-SHA256(secret, "board|season|player|score|ts|nonce")
Anti-cheat: bad/missing sig, replayed nonce, score above board max, > N submissions/min per player, z-score outlier vs the
player's own history (flagged for review, not auto-banned).
"""
import argparse, csv, hashlib, hmac, io, json, math, os, sqlite3, sys

RULES = {"max_score": 1_000_000, "per_min": 10, "z_flag": 4.0}


def db(path):
    c = sqlite3.connect(path)
    c.executescript("""create table if not exists scores(board text, season text, player text, score real, ts real, nonce text unique, flagged int);
    create table if not exists rejected(board text, player text, score real, ts real, why text);""")
    return c


def sign(secret, s):
    msg = "|".join(str(s[k]) for k in ("board", "season", "player", "score", "ts", "nonce"))
    return hmac.new(secret.encode(), msg.encode(), hashlib.sha256).hexdigest()


def ingest(c, rows, secret, rules=RULES):
    acc = rej = 0
    for s in rows:
        why = None
        if secret and not hmac.compare_digest(sign(secret, s), str(s.get("sig", ""))):
            why = "bad-signature"
        elif c.execute("select 1 from scores where nonce=?", (s["nonce"],)).fetchone():
            why = "replay"
        elif not (0 <= float(s["score"]) <= rules["max_score"]):
            why = "out-of-range"
        elif c.execute("select count(*) from scores where player=? and board=? and ts>?", (s["player"], s["board"], s["ts"] - 60)).fetchone()[0] >= rules["per_min"]:
            why = "rate-limit"
        if why:
            c.execute("insert into rejected values(?,?,?,?,?)", (s["board"], s["player"], s["score"], s["ts"], why))
            rej += 1
            continue
        hist = [r[0] for r in c.execute("select score from scores where player=? and board=?", (s["player"], s["board"]))]
        flag = 0
        if len(hist) >= 5:
            m = sum(hist) / len(hist)
            sd = math.sqrt(sum((x - m) ** 2 for x in hist) / len(hist)) or 1.0
            flag = int((float(s["score"]) - m) / sd > rules["z_flag"])
        c.execute("insert into scores values(?,?,?,?,?,?,?)", (s["board"], s["season"], s["player"], float(s["score"]), s["ts"], s["nonce"], flag))
        acc += 1
    c.commit()
    return acc, rej


def top(c, board, season=None, n=10, mode="competition", include_flagged=False):
    q = "select player, max(score) from scores where board=?" + ("" if include_flagged else " and flagged=0")
    args = [board]
    if season:
        q += " and season=?"
        args.append(season)
    rows = sorted(c.execute(q + " group by player", args).fetchall(), key=lambda r: (-r[1], r[0]))
    out, rank, prev, dense = [], 0, None, 0
    for i, (p, s) in enumerate(rows, 1):
        if s != prev:
            rank, dense, prev = i, dense + 1, s
        out.append({"rank": rank if mode == "competition" else dense, "player": p, "score": s})
    return out[:n]


def to_csv(rows):
    b = io.StringIO()
    w = csv.DictWriter(b, fieldnames=["rank", "player", "score"])
    w.writeheader()
    w.writerows(rows)
    return b.getvalue()


def contributor_scores(events, weights=None):
    """LogicPacks contributor board: points per verified outcome by level + reviews. events: {user, kind, level?}"""
    weights = weights or {"L1": 1, "L2": 3, "L3": 5, "L4": 8, "review": 1, "review_accepted": 2}
    pts = {}
    for e in events:
        k = e["level"] if e["kind"] == "outcome" else e["kind"]
        pts[e["user"]] = pts.get(e["user"], 0) + weights.get(k, 0)
    return sorted(({"player": u, "score": s} for u, s in pts.items()), key=lambda r: (-r["score"], r["player"]))


def selftest(path, secret="test-secret-not-real"):
    if os.path.exists(path):
        os.remove(path)
    c = db(path)
    base = 1_700_000_000
    rows = []
    for i, (p, sc) in enumerate([("ana", 50), ("ben", 70), ("cy", 70), ("dee", 40), ("ana", 90)]):
        s = {"board": "game", "season": "s1", "player": p, "score": sc, "ts": base + i * 100, "nonce": "n%d" % i}
        s["sig"] = sign(secret, s)
        rows.append(s)
    bad = dict(rows[0], nonce="x1", sig="00")
    replay = dict(rows[1])
    huge = dict(rows[2], nonce="x2", score=10**9); huge["sig"] = sign(secret, huge)
    acc, rej = ingest(c, rows + [bad, replay, huge], secret)
    assert (acc, rej) == (5, 3), (acc, rej)
    t = top(c, "game", "s1")
    assert [r["player"] for r in t] == ["ana", "ben", "cy", "dee"] and [r["rank"] for r in t] == [1, 2, 2, 4], t
    assert [r["rank"] for r in top(c, "game", "s1", mode="dense")] == [1, 2, 2, 3]
    s2 = {"board": "game", "season": "s2", "player": "dee", "score": 10, "ts": base + 999, "nonce": "s2a"}
    s2["sig"] = sign(secret, s2); ingest(c, [s2], secret)
    assert [r["player"] for r in top(c, "game", "s2")] == ["dee"], "season reset"
    burst = []
    for i in range(12):
        s = {"board": "game", "season": "s1", "player": "eve", "score": 1, "ts": base + 5000 + i, "nonce": "b%d" % i}
        s["sig"] = sign(secret, s); burst.append(s)
    a2, r2 = ingest(c, burst, secret)
    assert r2 == 2, r2
    whys = sorted(set(r[0] for r in c.execute("select why from rejected")))
    assert whys == ["bad-signature", "out-of-range", "rate-limit", "replay"], whys
    cb = contributor_scores([{"user": "u1", "kind": "outcome", "level": "L2"}, {"user": "u2", "kind": "review"}, {"user": "u1", "kind": "review_accepted"}])
    assert cb[0] == {"player": "u1", "score": 5}
    print(to_csv(t).strip())
    print("rejected:", ",".join(whys))
    print("RESULT OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default="board.db")
    ap.add_argument("cmd")
    ap.add_argument("args", nargs="*")
    ap.add_argument("--board", default="main")
    ap.add_argument("--season")
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--mode", default="competition")
    ap.add_argument("--csv", action="store_true")
    ap.add_argument("--secret-env", default="LB_HMAC_SECRET")
    a = ap.parse_args()
    if a.cmd == "selftest":
        return selftest(a.db)
    c = db(a.db)
    if a.cmd == "ingest":
        rows = [json.loads(l) for l in open(a.args[0]) if l.strip()]
        print(json.dumps(dict(zip(("accepted", "rejected"), ingest(c, rows, os.environ.get(a.secret_env, ""))))))
    elif a.cmd == "top":
        t = top(c, a.board, a.season, a.n, a.mode)
        sys.stdout.write(to_csv(t) if a.csv else json.dumps(t, indent=1) + "\n")
    elif a.cmd == "rejected":
        for r in c.execute("select * from rejected"):
            print(r)
    elif a.cmd == "contributors":
        ev = [json.loads(l) for l in open(a.args[0]) if l.strip()]
        rows = contributor_scores(ev)
        for i, r in enumerate(rows, 1):
            r["rank"] = i
        sys.stdout.write(to_csv(rows))


if __name__ == "__main__":
    main()
