# Construction gates and staged build evidence

**Status:** Original lesson in partial version 0.8.0; unreviewed and formative-only. Every gate, predecessor, duration and status below is synthetic. This is declared dependency bookkeeping, not a construction schedule, a structural review, a member design or a fabrication authorization.

## Learning objectives

1. Reconstruct multi-level dependency chains and earliest completion from a synthetic staged-build gate ledger.
2. Count unresolved gates and explain why a closed dependency chain does not resolve a gate or authorize fabrication.
3. Evaluate staged build evidence against the package's no-schedules, no-member-sizing and no-authorization boundary.

## Gates answer two different questions

A staged build ledger mixes two questions that must stay separate. The first is bookkeeping: which declared gate must precede which, at what level, and when could it finish under the declared durations? The second is authorization: has a qualified human actually reviewed and released the work? A predecessor list and a duration answer the first question only. A gate marked `UNRESOLVED` has no recorded human resolution, and `eligible_for_fabrication: false` means the declared ledger does not authorize fabrication. In the synthetic ledger every gate carries both markers, so the arithmetic can close while nothing is authorized.

## Declared model

> level(gate) = 1 when the gate has no predecessor, else 1 + max(level of its predecessors).

> earliest finish (days) = duration + max(earliest finish of its predecessors), or duration when there are no predecessors.

> unresolved gates = number of gates whose `gate_status` is `UNRESOLVED`.

> eligible gates = number of gates whose `eligible_for_fabrication` is `true`.

The model assumes declared finish-to-start predecessors, fixed declared durations, no resource limits, no calendars, no lags and no overlapping windows. It computes dependency order and earliest completion only; it does not schedule crews, size members or release work.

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

## Worked example

Gate BG-011 follows BG-009 (level 5, earliest finish 13 days) and BG-010 (level 5, earliest finish 14 days) with a declared duration of 4 days. Its level is 1 + 5 = **6**, and its earliest finish is 4 + max(13, 14) = **18 days**. The larger predecessor governs; using the smaller one would understate the chain.

Gate BG-015 follows BG-014 (earliest finish 23 days) with a declared duration of 2 days, so its earliest finish is 2 + 23 = **25 days**. The longest chain to BG-015 runs BG-002 → BG-004 → BG-007 → BG-008 → BG-010 → BG-011 → BG-013 → BG-014 → BG-015, with declared durations 3 + 4 + 3 + 2 + 2 + 4 + 2 + 3 + 2 = **25 days**. A shorter chain exists through BG-009, so the maximum governs.

## Fifteen synthetic gates

| Gate | Title | Predecessors | Duration (days) | Status | Eligible |
| --- | --- | --- | ---: | --- | --- |
| BG-001 | Site boundary and access evidence | — | 2 | UNRESOLVED | false |
| BG-002 | Geotechnical review request | — | 3 | UNRESOLVED | false |
| BG-003 | Material delivery plan | — | 1 | UNRESOLVED | false |
| BG-004 | Foundation concept review | BG-001, BG-002 | 4 | UNRESOLVED | false |
| BG-005 | Utility routing review | BG-002 | 2 | UNRESOLVED | false |
| BG-006 | Staging and laydown plan | BG-003 | 3 | UNRESOLVED | false |
| BG-007 | Level-1 frame sequence review | BG-004, BG-005 | 3 | UNRESOLVED | false |
| BG-008 | Level-1 floor framing review | BG-007 | 2 | UNRESOLVED | false |
| BG-009 | Level-2 frame sequence review | BG-008 | 1 | UNRESOLVED | false |
| BG-010 | Level-2 floor framing review | BG-008 | 2 | UNRESOLVED | false |
| BG-011 | Envelope and weatherproofing review | BG-009, BG-010 | 4 | UNRESOLVED | false |
| BG-012 | Level-3 frame sequence review | BG-011 | 1 | UNRESOLVED | false |
| BG-013 | Systems rough-in review | BG-011 | 2 | UNRESOLVED | false |
| BG-014 | Integrated staged-build review | BG-012, BG-013 | 3 | UNRESOLVED | false |
| BG-015 | Fabrication-readiness evidence review | BG-014 | 2 | UNRESOLVED | false |

The [construction-gate-sequence.csv](../labs/construction-gate-sequence.csv) file is the machine-readable form of this table and is served as a learner resource. The lab worksheet `labs/construction-gate-sequence.md` documents the same replay steps with the field definitions and common mistakes; work from a preserved copy and keep every `data_status` field as `synthetic-original`.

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

## Evidence is not authorization

All fifteen gates stay `UNRESOLVED` and none is eligible for fabrication. The dependency chain, the nine levels and the 25-day declared completion are properties of the synthetic ledger; they are not a schedule commitment, a readiness finding or an authorization. A review request recorded as a row is not a review decision, and a closed predecessor chain is not a human release. The owner [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) repository is a personal hobby and learning project; its concept-review vocabulary (`eligible_for_fabrication: false`, an unresolved gate ledger) is restated here descriptively as link-only context, and no drawing, calculation, parameter or result is imported. The synthetic BG-001 through BG-015 identifiers are newly authored for this lesson. The owner [habitat-resource-sandbox](https://github.com/dylanstechmann/habitat-resource-sandbox) repository explores multi-level habitat construction and the owner [humanoid-robotics](https://github.com/dylanstechmann/humanoid-robotics) repository explores humanoid operations; both are linked only, with no fixture, schedule, pose, pin or result imported. [MIT OCW 1.040 Project Management, Spring 2004](https://ocw.mit.edu/courses/1-040-project-management-spring-2004/pages/syllabus/) is a link-only comparator for planning and control topics at a broader level.

## Reporting and boundaries

Report each gate with its declared predecessors, level, duration and unresolved status instead of pooling the chain into a readiness claim. The fifteen rows reuse a small arithmetic template and are not independent replicates; do not aggregate them into a schedule risk, progress or maturity claim. This lesson does not provide member sizing, site-specific structural calculations, construction schedules, resource-loaded programs, inspection procedures or fabrication authorization. A closed dependency chain and a declared completion day are properties of the synthetic numbers, not evidence about any real building, habitat or staged build. Qualified design review, permitting, inspection and authorization remain outside the package.

## Cross-checks

The [conceptual load paths, work breakdown and dependencies lesson](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-5) introduces finish-to-start arithmetic and human review gates. The [cross-ledger reconciliation lab](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-13) keeps recorded evidence separate from readiness, and the [farm dispatch and recovery accounting lesson](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-14) applies the same descriptive discipline to interval ledgers.
