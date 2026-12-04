# Evidence: block-leaderboard-cheating

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check block-leaderboard-cheating`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: anti-cheat-selftest
    run: "mkdir -p outcome/out && python3 code/leaderboard.py --db outcome/out/ac.db selftest"
    expect_regex: "rejected: bad-signature,out-of-range,rate-limit,replay"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:50 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T17:59:34 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T17:59:35 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.39 |
| 2026-12-04T17:59:36 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.7 |
| 2026-12-04T18:12:13 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 1.05 |
| 2026-12-04T18:12:14 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.99 |
| 2026-12-04T18:12:16 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 1.07 |

