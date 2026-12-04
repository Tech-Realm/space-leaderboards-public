# Evidence: rank-agents-by-verified-outcomes

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check rank-agents-by-verified-outcomes`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: wilson-ranking
    run: "python3 code/agent_board.py outcome/fixtures/runs.jsonl"
    expect_regex: "^1,steady,19,20"
  - name: one-lucky-run-does-not-win
    run: "python3 code/agent_board.py outcome/fixtures/runs.jsonl | tail -1"
    expect_regex: "lucky-one"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:51 | jsonl | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T17:59:38 | jsonl | default | darwin-a8f040c2 | PASS | 1.39 |
| 2026-12-04T17:59:39 | jsonl | default | darwin-a8f040c2 | PASS | 0.63 |
| 2026-12-04T17:59:39 | jsonl | default | darwin-a8f040c2 | PASS | 0.37 |
| 2026-12-04T18:12:18 | jsonl | default | darwin-a8f040c2 | PASS | 0.86 |
| 2026-12-04T18:12:18 | jsonl | default | darwin-a8f040c2 | PASS | 0.88 |
| 2026-12-04T18:12:19 | jsonl | default | darwin-a8f040c2 | PASS | 0.84 |

## Inputs (fixtures)

- `outcome/fixtures/runs.jsonl`

