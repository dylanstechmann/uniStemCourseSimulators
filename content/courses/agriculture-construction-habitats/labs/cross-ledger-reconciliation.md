# Cross-ledger reconciliation lab: separate clocks, coverage gaps and evidence versus readiness

**Status:** Original zero-point lab in partial version 0.6.1; unreviewed and formative-only. Every row in `cross-ledger-reconciliation.csv` is original synthetic teaching data. The owner repositories named below are personal hobby and learning projects, linked only for context; no owner file, byte, profile, route, track or result is imported into this package, and nothing here is construction, reliability, coverage-confirmation or life-support instruction.

## Learning objectives

1. Reconcile synthetic evidence streams that use different clocks, windows and ledger units without pooling unlike quantities.
2. Identify a coverage gap from aggregate survey counts with unlocated skips and explain why confirmation fails.
3. Distinguish recorded evidence from readiness by reading a fail-closed pin rejection, unresolved human gates and a false fabrication flag.

## The reconciliation worksheet

Download [cross-ledger-reconciliation.csv](cross-ledger-reconciliation.csv) and keep the original file unchanged. Every row is a one-line summary of one synthetic stream: a clock, a ledger kind, a ledger unit, a headline total, missing-record and skip counts, gate counts and a readiness label. The `data_status` field must remain `synthetic-original` in every working copy.

A **clock** is the window over which a stream records values. A **ledger** is the record of quantities inside a declared boundary. Streams here never share a clock by default: the farm rows cover a three-day storm window, the habitat rows cover a six-day reserve replay, the equipment row covers a seven-day operating cycle, the survey rows cover tracks measured in seconds, and the sweep row counts symbolic cells rather than time at all.

| Rows | Stream family and reviewed summary restated | Link-only owner context |
| --- | --- | --- |
| S1, S2 | Three-day storm backlog with deferred yard-task records; a day that declares no records is marked missing, never zero | [rural-florida-agriculture](https://github.com/dylanstechmann/rural-florida-agriculture) |
| S3, S4 | Six-day reserve replay of a shared energy bus; the stress profile raises the Earth maintenance and lift reserve from 0.2 kW to 4.0 kW | [habitat-resource-sandbox](https://github.com/dylanstechmann/habitat-resource-sandbox) |
| S5 | Seven-day recurring operating cycle for a compact loader concept; one-time construction energy is excluded and unmutated | [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) |
| S6, S7 | Corridor coverage surveys with identical aggregate counts and different skip spacing, plus downstream unconfirmed review-queue and inert custody bookkeeping | [follow-me-drone-agent](https://github.com/dylanstechmann/follow-me-drone-agent), [aerial-workload-study](https://github.com/dylanstechmann/aerial-workload-study) |
| S8 | Symbolic manual, fixed-arm and humanoid variant sweep with zero checked poses | [humanoid-robotics](https://github.com/dylanstechmann/humanoid-robotics) |

## Step 1: normalize inside one stream only

Convert a stream's headline total to a rate only inside that stream's own clock, and say so. For S4, 787.515 kWh of unserved shared-bus energy over six days is 787.515 / 6 = **131.2525 kWh per day** of that declared replay. For S5, 52.799999 kWh delivered over seven days is **7.542857 kWh per day** of the recurring operating ledger. Those two daily rates sit in different ledgers with different boundaries; they are not comparable until a mapping exists, and they are never added.

Missing records are not zero records. In S2, one storm day declares no yard-task list, so its record count is missing rather than empty. The row's headline of 3 task records covers the two declared days only, and the row is labeled `incomplete-totals`. Writing zero for the missing day would invent a quiet day that the producer never recorded. The same discipline applies to any absent reading: mark it missing, keep it out of totals and state what remains unknown.

## Step 2: a cross-stream join needs an explicit reviewed mapping

The six-day habitat deficit (S3, S4) and the three-day farm backlog (S1, S2) cannot be added into a single nine-day ledger. Their clocks are different lengths, their ledgers hold different quantities (shared-bus energy in kWh against deferred task records), their boundaries are different systems, and no producer emitted a joined record. Adding the headline figures would fabricate a nine-day total that no stream recorded and no reviewer approved.

A join becomes defensible only through an explicit mapping: a declared common window, a unit and boundary reconciliation, a statement of what the joined total means, and human review of that mapping. Absent all four, the correct reporting outcome is "no join" with the streams reported separately. The same rule blocks every other pairwise combination in this worksheet, including the recurring operating ledger against any construction total.

## Step 3: coverage gaps and unlocated skips

Rows S6 and S7 restate two corridor surveys that report identical aggregate counts: ten fixes, two skipped points and one gap over the declared threshold, with the same longest gap. The aggregates still differ in what they hide. In S6 the two dropped points are adjacent, so the track loses one contiguous stretch; in S7 they are separated, so the track loses two isolated stretches. The fix spans differ as well, so the mean inter-fix gap differs even though every reported count matches.

The aggregates cannot localize a gap because skipped points are unlocated: no skip position is exposed, only counts. A survey is confirmed only when the skipped count is zero; with unlocated skips present, both rows stay `coverage-unconfirmed`. Identical aggregate counts therefore support no coverage statement at all, and a mean over unlocated gaps describes bookkeeping, not ground truth.

### Downstream S6 and S7 review queue and inert custody receipts

To separate count bookkeeping from downstream review and chain-of-custody records, inspect the following original synthetic review-and-custody table for S6 and S7 (kept separate from `cross-ledger-reconciliation.csv`, which remains unchanged with its eight rows S1–S8). All identifiers and states are newly authored synthetic teaching data with zero bytes imported from any owner repository:

| Anonymous job ID | Stream | Due minute | Relative check minute | `evidence_recorded` | Simulated review action | Review status | Inert custody receipt check | Gap location |
| --- | --- | ---: | ---: | --- | --- | --- | --- | --- |
| `gap-cluster-01` | S6 | 10 | 25 | `false` | `acknowledged_in_simulation` | `unconfirmed` (queued) | `eligible_inert_custody_receipt` | `unknown` (`unlocated`) |
| `gap-spread-01` | S7 | 10 | 25 | `false` | `acknowledged_in_simulation` | `unconfirmed` (queued) | `eligible_inert_custody_receipt` | `unknown` (`unlocated`) |

Even though both jobs pass the requested evidence due minute (`10`) and are inspected at relative check minute `25`, nothing in this table resolves the coverage gap or confirms either survey:

1. **Equal aggregates and different durations do not localize skips:** S6 (`11` s) and S7 (`12` s) share identical aggregate counts (`10` fixes, `2` skips, `1` over-threshold gap and a `3.0` s maximum gap), yet `gap_location` stays `unknown` (`unlocated`) for both `gap-cluster-01` and `gap-spread-01`.
2. **Elapsed time and simulated acknowledgment do not create evidence:** At relative check minute `25`, `evidence_recorded: false` still holds. The simulated review action `acknowledged_in_simulation` records only that a simulated queue entry was acknowledged; it leaves both jobs `unconfirmed` and queued rather than accepted or resolved.
3. **An inert custody receipt is bookkeeping, not confirmation or gate resolution:** Passing the custody check (`eligible_inert_custody_receipt`) verifies only that an inert custody receipt satisfies bookkeeping eligibility rules. It does not localize skipped points, confirm survey coverage, resolve a human review gate or establish operational readiness.

## Step 4: evidence is not readiness

Every row is evidence in the narrow sense that a producer recorded it. Readiness is a different claim, and this worksheet holds none of it. The S4 stress export is rejected fail-closed by its consumer because its pinned profile digest does not match the reviewed profile; it stays rejected until a human re-pins the profile, and no replay run clears that by itself. S5 carries fifteen unresolved human gates and zero resolved gates, so its ledger is bookkeeping while construction and physical work remain unauthorized. S8 checks no poses and reports no fabrication eligibility, so its manual, fixed-arm and humanoid comparison is symbolic only. A recorded receipt, a closed arithmetic balance or a green run is evidence at most; readiness would require resolved gates, accepted pins and granted authorizations that none of these streams shows.

## Work sequence

1. Read each row's clock, ledger kind, unit and headline total.
2. Normalize each stream only within its own clock and state the rate in its own units.
3. Mark missing records and skips explicitly; never convert them to zero.
4. Attempt each cross-stream join; record "no join" unless a declared mapping and human review exist.
5. For each survey, check the confirmation rule; report coverage as unconfirmed while skips are unlocated.
6. For each stream, record the readiness state and the exact blocker: a pin rejection, unresolved gates or a false fabrication flag.

## Self-check

| Row | Own-clock value | Join status | Coverage status | Readiness status |
| --- | --- | --- | --- | --- |
| S1 | 4 task records over 3 declared days | none | not a survey | reviewed receipt; no gates |
| S2 | 3 task records over 2 declared days; 1 day missing | none | not a survey | evidence only; totals incomplete |
| S3 | 240.315 / 6 = 40.0525 kWh per day | none | not a survey | descriptive bookkeeping export |
| S4 | 787.515 / 6 = 131.2525 kWh per day | none | not a survey | rejected fail-closed until a human re-pins |
| S5 | 52.799999 / 7 = 7.542857 kWh per day | none | not a survey | 15 gates unresolved, 0 resolved |
| S6 | 10 fixes over an 11 s span; mean gap 11 / 9 = 1.2222 s | none | unconfirmed; skips unlocated | evidence only |
| S7 | 10 fixes over a 12 s span; mean gap 12 / 9 = 1.3333 s | none | unconfirmed; skips unlocated | evidence only |
| S8 | 36 symbolic cells; 0 poses checked | none | not a survey | fabrication blocked |

The three required explanations: first, the six-day habitat deficit and the three-day farm backlog cannot be joined because their windows, ledgers, boundaries and units differ and no reviewed mapping exists, so adding them would fabricate an unrecorded total. Second, identical aggregate coverage counts with unlocated skips cannot confirm a survey because the aggregate hides whether the loss was contiguous or isolated, exposes no skip positions, and confirmation requires zero skips. Third, a fail-closed pin rejection, fifteen unresolved gates and a false fabrication flag each show that recorded evidence is not readiness: the pins, gates and authorizations that readiness needs are absent. Fourth, for the downstream S6/S7 queue (`gap-cluster-01` and `gap-spread-01`), equal aggregates (`10` fixes, `2` skips, `1` over-threshold gap, `3.0` s max gap), different durations (`11` s versus `12` s), passage of due minute `10` to relative check minute `25`, `acknowledged_in_simulation` while `evidence_recorded: false`, and an `eligible_inert_custody_receipt` do not establish gap localization (`unknown`/`unlocated`), survey acceptance/confirmation (`unconfirmed`, queued) or human-gate resolution.

## Reporting contract

Report one row per stream with its clock, ledger, own-clock value, join status, coverage status and readiness status. Keep every stream separate. Do not add headline totals across rows, do not convert missing records or skips to zero, and do not turn a recorded receipt into a readiness, coverage or sustainability claim. A descriptive statement such as "one of eight rows is rejected fail-closed and none is joinable" is appropriate; a pooled cross-stream total is not.

## Common mistakes

- Adding headline totals from different clocks and ledgers into one figure.
- Normalizing every stream to "per day" and then treating the rates as comparable.
- Recording a missing task day or a skipped survey point as zero.
- Treating identical aggregate counts as duplicate evidence or as confirmed coverage.
- Reading a passing ledger or an unchanged replay as a resolved gate, an accepted pin or fabrication readiness.
- Treating `acknowledged_in_simulation` at relative check minute `25` (with `evidence_recorded: false`) or `eligible_inert_custody_receipt` as gap localization, survey confirmation or a resolved human gate.

## Continue with

The [sustainability replay lab](sustainability-replay.md) develops coupled reserves inside one shared energy budget; the [operating energy lesson](../modules/08-recurring-operating-energy-and-one-time-construction-energy.md) separates recurring loads from one-time construction energy; and the robotics [shared-workspace audit lab](../../robotics/labs/humanoid-workspace.md) develops human-gate and evidence-completeness bookkeeping.

## Scope and sources

This is a synthetic reconciliation exercise, not data integration, coverage confirmation, reliability analysis, construction authorization or life-support work. [NASA ECLSS](https://www.nasa.gov/reference/environmental-control-and-life-support-systems-eclss) is link-only context for real life-support subsystems. [MIT OCW 1.040](https://ocw.mit.edu/courses/1-040-project-management-spring-2004/pages/syllabus/) is a link-only comparator for review and control discipline. The owner repositories linked above — including [follow-me-drone-agent](https://github.com/dylanstechmann/follow-me-drone-agent), [aerial-workload-study](https://github.com/dylanstechmann/aerial-workload-study) and [humanoid-robotics](https://github.com/dylanstechmann/humanoid-robotics) — are personal hobby and learning projects provided strictly as link-only context; zero source, fixture, receipt, coordinate or site bytes are imported into this package, and linking implies no review, equivalence, coverage confirmation or endorsement.
