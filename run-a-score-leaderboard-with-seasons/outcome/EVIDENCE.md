# Evidence: run-a-score-leaderboard-with-seasons

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check run-a-score-leaderboard-with-seasons`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: engine-selftest
    run: "mkdir -p outcome/out && python3 code/leaderboard.py --db outcome/out/lb.db selftest"
    expect_regex: "RESULT OK"
  - name: ranking-with-ties
    run: "python3 code/leaderboard.py --db outcome/out/lb.db top --board game --season s1 --csv"
    expect_regex: "2,cy,70.0"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:52 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T17:59:43 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.67 |
| 2026-12-04T17:59:44 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.66 |
| 2026-12-04T17:59:44 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.59 |
| 2026-12-04T18:12:21 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.81 |
| 2026-12-04T18:12:22 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 1.09 |
| 2026-12-04T18:12:24 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 2.01 |

