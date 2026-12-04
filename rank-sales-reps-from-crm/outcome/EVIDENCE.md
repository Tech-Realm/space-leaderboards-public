# Evidence: rank-sales-reps-from-crm

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check rank-sales-reps-from-crm`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: monthly-sales-board
    run: "python3 code/sales_board.py outcome/fixtures/deals.csv --month 2026-11"
    expect_regex: "^1,omar,1500.00,2,67"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:51 | csv | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:59:41 | csv | default | darwin-a8f040c2 | PASS | 0.88 |
| 2026-12-04T17:59:41 | csv | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:59:42 | csv | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T18:12:20 | csv | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T18:12:20 | csv | default | darwin-a8f040c2 | PASS | 0.29 |
| 2026-12-04T18:12:21 | csv | default | darwin-a8f040c2 | PASS | 0.24 |

## Inputs (fixtures)

- `outcome/fixtures/deals.csv`

