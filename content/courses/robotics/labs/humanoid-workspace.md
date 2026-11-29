# Shared-workspace audit lab: humanoid concept tasks

**Status:** Original zero-point lab in partial version 0.8.1; unreviewed and formative-only. Every row in `humanoid-workspace.csv` is invented synthetic data. No row is a measured robot run, a human factors study, a safety case or a construction record.

## Learning objectives

1. Compute same-zone conflict pairs, overlap minutes, idle time and naive robot utilization from a synthetic task schedule.
2. Verify clearance, e-stop and handoff-evidence completeness and identify tasks that cannot be released.
3. Report findings per scenario and explain why schedule arithmetic and simulation-only autonomy are not safety certification.

## Dataset and declared rules

Download [humanoid-workspace.csv](humanoid-workspace.csv) and keep the original file unchanged. Every `data_status` field must remain `synthetic-original`. The reference SHA-256 of the distributed file is `e0349973267b5f41c481525ddca15c889ddc170ff7e5e64e5733ea72c0a7a5af`; it covers the bytes as distributed, including line endings.

The declared shift runs from minute 0 to minute 480. Each task occupies the half-open interval [start_min, start_min + duration_min). Two tasks conflict when their intervals overlap and their `zone` values are equal. A conflict pair counts once. Total overlap minutes sum the overlapping duration of every conflicting pair; they are not wall-clock minutes during which any conflict is active, because two different zones can overlap at the same time.

Idle time is the part of the declared shift not covered by any task interval. Naive robot utilization is the sum of `duration_min` for rows whose `operator_class` is `humanoid-concept`, divided by 480 minutes. It is naive because a robot task that overlaps a human task in the same zone is not exclusive machine time.

A row is **fully gated** when `clearance_check` is `PASS`, `estop_check` is `PASS` and `evidence_status` is `complete`. A row that fails any of those conditions is blocked. Blocking a row does not remove its interval from the conflict or idle arithmetic; the audit keeps the schedule visible.

## Fields

| Field | Meaning and use |
| --- | --- |
| `task_id` | Descriptive synthetic identity; not a real work order |
| `start_min`, `duration_min` | Half-open interval in minutes from the declared shift start |
| `zone` | Access zone label; only equal labels can create a zone conflict |
| `operator_class` | `human` or `humanoid-concept`; the latter is a paper concept |
| `task_type` | Inspection carry, tool handoff, valve operation or maintenance lift |
| `clearance_check` | Declared synthetic check, not a measured clearance proof |
| `estop_check` | Declared synthetic record, not a validated protective function |
| `evidence_status` | `complete` or `incomplete`; incomplete blocks release in this exercise |
| `data_status` | Provenance label; every row is `synthetic-original` |

## Work sequence

1. Convert each row to an interval and tabulate its end minute.
2. Compare every pair of rows. Count a conflict only when the intervals overlap and the zones match.
3. Sum the overlap duration for each conflicting pair.
4. Union the eight intervals and subtract the union length from 480 minutes.
5. Sum the robot-concept task minutes and divide by 480.
6. Count rows that satisfy all three release conditions.
7. List the blocked rows and the specific failed condition for each.

## Worked example

T01 runs from 0 to 60 in zone A and T02 runs from 45 to 105 in zone A. Their overlap is 60 − 45 = 15 minutes, so the pair is one conflict. T02's evidence is incomplete, so T02 is blocked even though its clearance and e-stop records say `PASS`. The pair still contributes 15 minutes to the conflict total; a blocked task is not silently removed.

The four conflict pairs are T01/T02, T03/T04, T05/T06 and T07/T08, each 15 minutes. The conflict-pair count is **4** and the total pair-overlap is **60 minutes**. The task union is 420 minutes, so idle time is 480 − 420 = **60 minutes**. Robot-concept task time is 4 × 60 = 240 minutes, so naive utilization is 240/480 × 100 = **50%**.

Five rows are fully gated: T01, T03, T06, T07 and T08. T02 is blocked by incomplete evidence, T04 by a failed clearance check, and T05 by a failed e-stop check and incomplete evidence. Three rows are therefore not releasable.

## Self-check

| Task | Start | End | Zone | Operator class | Clearance | E-stop | Evidence | Release status |
| --- | ---: | ---: | --- | --- | --- | --- | --- | --- |
| T01 | 0 | 60 | A | human | PASS | PASS | complete | Fully gated |
| T02 | 45 | 105 | A | humanoid-concept | PASS | PASS | incomplete | Blocked: evidence |
| T03 | 120 | 180 | B | human | PASS | PASS | complete | Fully gated |
| T04 | 165 | 225 | B | humanoid-concept | FAIL | PASS | complete | Blocked: clearance |
| T05 | 240 | 300 | C | human | PASS | FAIL | incomplete | Blocked: e-stop and evidence |
| T06 | 285 | 345 | C | humanoid-concept | PASS | PASS | complete | Fully gated |
| T07 | 360 | 420 | D | human | PASS | PASS | complete | Fully gated |
| T08 | 405 | 465 | D | humanoid-concept | PASS | PASS | complete | Fully gated |

| Summary quantity | Value |
| --- | ---: |
| Conflict pairs | 4 |
| Total pair-overlap minutes | 60 |
| Occupied union minutes | 420 |
| Idle minutes | 60 |
| Robot-concept task minutes | 240 |
| Naive robot utilization | 50% |
| Fully gated rows | 5 |
| Blocked rows | 3 |

The overlaps are synthetic scheduling cases, not independent incidents. Do not pool them into a failure rate, a confidence interval or a claim about human-robot collaboration. The four 15-minute overlaps reuse the same arithmetic template and are deliberately correlated with the task layout.

## Reporting contract

Report one row per task and one summary table per scenario. State the conflict definition, the half-open interval convention, the shift length and the release rule. Keep blocked tasks in the schedule. Do not report a conflict pair twice, do not treat different-zone overlap as a zone conflict and do not call the naive utilization an availability or productivity measurement.

The [programming contracts exercise](../../programming/modules/08-contracts-parsing-and-pure-functions.md) separates interval duration from accumulated sampled intervals and treats parsing rules as explicit contracts ([programming-8](#/course/programming/lesson/programming-8)). The [statistics pseudoreplication exercise](../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md) keeps correlated rows from becoming independent replicates ([statistics-9](#/course/statistics/lesson/statistics-9)). This lab follows both rules: the CSV rows are a schedule, not a sample, and the four overlaps are reported descriptively.

## Boundaries

This is a scheduling and evidence-completeness exercise. It does not model humanoid balance, walking, arm contact, grasp slip, stopping distance, sensor fields of view, communication delay, operator workload or emergency response. A `PASS` cell is not a measurement and an `estop_check` is not a validated protective function. Simulation-only autonomy is not safety certification, and this lab is not construction authorization. The [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) register remains concept-only with unresolved BG gates; the [machine-cad-agent](https://github.com/dylanstechmann/machine-cad-agent) Pocket Pal concept has no hardware or manufacturing release. No owner-repository code, CAD, row or parameter is imported.

Return to the [humanoid operations lesson](../modules/22-humanoid-robot-operations-and-shared-workspace-safety.md) for the form-factor and supervisory-control context.
