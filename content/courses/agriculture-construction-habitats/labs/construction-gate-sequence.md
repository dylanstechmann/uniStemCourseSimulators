# Construction gate sequence lab

**Status:** Original zero-point lab worksheet in partial version 0.8.0; unreviewed and formative-only. Every gate in `construction-gate-sequence.csv` is original synthetic teaching data. This worksheet is declared dependency bookkeeping; it is not a construction schedule, a structural review, a member design or a fabrication authorization.

## What this lab adds

The [construction gates and staged build evidence lesson](../modules/10-construction-gates-and-staged-build-evidence.md) explains why dependency arithmetic and authorization are different questions. This worksheet replays the fifteen synthetic gates in [construction-gate-sequence.csv](construction-gate-sequence.csv) so the levels, earliest finishes and gate-status counts can be checked row by row. Work from a preserved copy and keep every `data_status` field as `synthetic-original`.

## Fields

| Field | Meaning and use |
| --- | --- |
| `gate_id`, `gate_title` | Descriptive synthetic identity; not a real project register entry |
| `predecessor_gate_ids` | Declared finish-to-start gates that must complete first; empty for root gates |
| `duration_days` | Declared duration attributed to the gate |
| `eligible_for_fabrication` | Declared eligibility marker; `false` for every row |
| `gate_status` | Declared review status; `UNRESOLVED` for every row |
| `evidence_kind` | Declared record type the gate would need |
| `data_status` | Provenance label; every row is `synthetic-original` |

## Replay steps

1. Copy the CSV and keep the original unchanged.
2. Find the root gates, whose predecessor list is empty, and set their level to 1 and their earliest finish to their declared duration.
3. For every remaining gate, set its level to one plus the highest level among its predecessors.
4. Set its earliest finish to its declared duration plus the largest earliest finish among its predecessors.
5. Repeat until every gate has a level and an earliest finish; the largest earliest finish is the declared completion of the ledger.
6. Count the gates whose `gate_status` is `UNRESOLVED` and the gates whose `eligible_for_fabrication` is `true`.
7. Report the result per gate with the declared assumptions; do not convert the chain into a schedule commitment or a readiness finding.

## Self-check

| Gate | Level | Earliest finish (days) | Status | Eligible |
| --- | ---: | ---: | --- | --- |
| BG-001 | 1 | 2 | UNRESOLVED | false |
| BG-002 | 1 | 3 | UNRESOLVED | false |
| BG-003 | 1 | 1 | UNRESOLVED | false |
| BG-004 | 2 | 7 | UNRESOLVED | false |
| BG-005 | 2 | 5 | UNRESOLVED | false |
| BG-006 | 2 | 4 | UNRESOLVED | false |
| BG-007 | 3 | 10 | UNRESOLVED | false |
| BG-008 | 4 | 12 | UNRESOLVED | false |
| BG-009 | 5 | 13 | UNRESOLVED | false |
| BG-010 | 5 | 14 | UNRESOLVED | false |
| BG-011 | 6 | 18 | UNRESOLVED | false |
| BG-012 | 7 | 19 | UNRESOLVED | false |
| BG-013 | 7 | 20 | UNRESOLVED | false |
| BG-014 | 8 | 23 | UNRESOLVED | false |
| BG-015 | 9 | 25 | UNRESOLVED | false |

The declared completion is 25 days along the chain BG-002 → BG-004 → BG-007 → BG-008 → BG-010 → BG-011 → BG-013 → BG-014 → BG-015. Gate-status counts are fifteen unresolved, zero resolved and zero eligible for fabrication.

## Common mistakes

- Taking the smaller predecessor finish instead of the larger one when computing an earliest finish.
- Counting the number of rows as the dependency depth instead of following predecessor chains.
- Treating a closed dependency chain as a readiness finding or a schedule commitment.
- Reading `eligible_for_fabrication: false` as a temporary placeholder instead of a declared non-authorization.
- Pooling the fifteen linked rows into a progress or risk statement.

## Scope and boundaries

This worksheet is synthetic dependency bookkeeping under declared durations and finish-to-start predecessors. It does not model crews, resources, calendars, lags, overlapping work, weather, cost or site conditions, and it supplies no member sizing, structural calculation, construction schedule or inspection procedure. All fifteen gates remain unresolved and none is eligible for fabrication; nothing here authorizes physical work. The owner repositories named in the lesson (open-construction-equipment, habitat-resource-sandbox and humanoid-robotics) are personal hobby and learning projects linked only for context, and no drawing, fixture, schedule, pose or result is imported. The package remains partial, unreviewed and formative-only.
