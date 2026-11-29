# Sustainability replay lab: coupled reserves under a shared energy budget

**Status:** Original zero-point lab in partial version 0.4.1; unreviewed and formative-only. Every row in `sustainability-replay.csv` is invented synthetic data. No row is a measured resource flow, an independent trial, a sustainability assessment or a life-support result.

## Learning objectives

1. Replay a coupled energy, water, food and spares ledger across linked intervals with carried reserves and explicit floors.
2. Compute served and unserved requests under a declared priority order and identify the first reserve-floor crossing in each scenario.
3. Report results per scenario and explain why passing ledgers are not sustainability evidence.

## Dataset and declared model

Download [sustainability-replay.csv](sustainability-replay.csv) and keep the original file unchanged. Every `data_status` field must remain `synthetic-original`. The reference SHA-256 of the distributed file is `01271bb09c08b8beb99b8e8d2cde0d7f178f28d741cdcaec19f3405b2f0b9be3`; it covers the bytes as distributed, including line endings.

The lab uses one shared electricity budget. Water treatment consumes 0.10 kWh per litre served, food production consumes 1.00 kWh per kilogram served and spares fabrication consumes 1.00 kWh per unit served. The declared priority order is water, then food, then spares. The order is an illustrative scheduling choice, not a safety ranking or an emergency procedure.

For each interval:

> available = storage start + generation.

> served water = min(water request, available / 0.10); subtract 0.10 × served water from available.

> served food = min(food request, available / 1.00); subtract 1.00 × served food from available.

> served spares = min(spares request, available / 1.00); subtract 1.00 × served spares from available.

> storage end = remaining available.

Then carry each reserve:

> water end = water start + water input − served water.

> food end = food start + food input − served food.

> spares end = spares start + spares input − served spares.

A floor is crossed when the end reserve is strictly below the declared floor. Ending exactly at the floor is not a crossing. Unserved requests are reported in their own units. The kWh-equivalent total uses the same coefficients and is an accounting comparison only; it does not make litres, kilograms and spare units interchangeable in real operations.

## Initial reserves

| Scenario | Energy (kWh) | Water (L) | Food (kg) | Spares (units) | Energy floor | Water floor | Food floor | Spares floor |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S01 balanced | 12.0 | 60.0 | 20.0 | 8.0 | 4.0 | 20.0 | 8.0 | 3.0 |
| S02 stress | 6.0 | 50.0 | 15.0 | 6.0 | 3.0 | 15.0 | 6.0 | 2.0 |
| S03 recovery | 8.0 | 40.0 | 10.0 | 4.0 | 2.0 | 12.0 | 4.0 | 1.0 |

The floor columns are repeated on every CSV row for convenient checking; they do not change within a scenario.

## Work sequence

1. Start each scenario from its initial reserves.
2. For interval 1, add generation and resource inputs, then serve water, food and spares in the declared order.
3. Record served, unserved, energy used, storage end and each reserve end.
4. Compare each reserve end with its floor and record the first crossing in the scenario.
5. Carry the end reserves into the next interval and repeat.
6. Report each scenario separately; do not pool the linked intervals.

## Worked example: S02 interval 2

S02 interval 1 ends with 1.0 kWh storage, 38 L water, 12 kg food and 5 spare units. In interval 2, generation is 3.0 kWh, so available energy is 4.0 kWh. The 20 L water request uses 2.0 kWh, leaving 2.0 kWh. The 4 kg food request can use only 2.0 kWh, so 2.0 kg are served and 2.0 kg are unserved. No energy remains for the two requested spares, so both are unserved. Storage ends at 0 kWh.

The reserve updates are: water 38 + 5 − 20 = 23 L; food 12 + 2 − 2 = 12 kg; spares 5 + 1 − 0 = 6 units. The energy floor of 3.0 kWh is already crossed because storage ends at 0. The water, food and spares floors are not crossed in this interval. The 4.0 kWh-equivalent of unserved requests in this interval is 2.0 kg food plus 2.0 spare units.

## Worked example: S02 interval 3

Interval 3 starts at 0 kWh storage. Generation is 5.0 kWh. The 20 L water request uses 2.0 kWh, leaving 3.0 kWh. The 3 kg food request uses 3.0 kWh, leaving 0 kWh, so the one requested spare is unserved. Water reserve is 23 + 6 − 20 = 9 L, which is below the 15 L floor. Food reserve is 12 + 3 − 3 = 12 kg, and spares reserve is 6 + 2 − 0 = 8 units. The scenario therefore has an energy-floor crossing in intervals 1–3 and a water-floor crossing in interval 3. The unserved kWh-equivalent in interval 3 is 1.0.

## Self-check by interval

| Scenario | Interval | Served water (L) | Served food (kg) | Served spares | Unserved kWh-eq | Storage end (kWh) | Water end (L) | Food end (kg) | Spares end | Floors crossed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| S01 | 1 | 15 | 4 | 2 | 0 | 14.5 | 65 | 21 | 8 | none |
| S01 | 2 | 25 | 6 | 2 | 0 | 12.0 | 50 | 18 | 7 | none |
| S01 | 3 | 20 | 5 | 2 | 0 | 9.0 | 35 | 15 | 6 | none |
| S02 | 1 | 20 | 5 | 2 | 0 | 1.0 | 38 | 12 | 5 | energy |
| S02 | 2 | 20 | 2 | 0 | 4.0 | 0 | 23 | 12 | 6 | energy |
| S02 | 3 | 20 | 3 | 0 | 1.0 | 0 | 9 | 12 | 8 | energy, water |
| S03 | 1 | 15 | 3 | 2 | 0 | 7.5 | 35 | 10 | 3 | none |
| S03 | 2 | 15 | 2 | 2 | 0 | 7.0 | 28 | 10 | 2 | none |
| S03 | 3 | 15 | 3 | 2 | 0 | 5.5 | 19 | 9 | 1 | none |

The S02 total unserved kWh-equivalent is 0 + 4.0 + 1.0 = 5.0. S02 is the only scenario that crosses a floor. S01 and S03 stay above every floor; S03 ends exactly at the spares floor in interval 3, which is not a crossing under the strict rule.

## Formative extension: storage vs generation, same-zone bookings and custody gates

Use the stateless [Storage vs generation & booking custody](#/tools/storage-vs-generation-dispatch) study tool alongside the [Shared workspace timing](#/tools/workspace-overlap) calculator to test two questions that do not change protected assessments or the synthetic CSV above:

1. **Where storage and generation each change the modeled outcome.** Start from the tool’s default two-interval synthetic case: opening storage 2 kWh, storage capacity 4 kWh, interval 1 generation 12 kWh against 5 kWh core load, and interval 2 generation 1 kWh against 7 kWh core load. Interval 1 fills the 4 kWh store and spills 5 kWh, leaving interval 2 with 5 kWh available and 2 kWh unmet.
   - Raising interval 1 generation from 12 kWh to 14 kWh at a fixed 4 kWh capacity increases spilled energy from 5 kWh to 7 kWh and leaves the 2 kWh interval-2 shortfall unchanged, because storage is already full.
   - Raising storage capacity from 4 kWh to 6 kWh carries 6 kWh into interval 2, cuts spilled energy from 5 kWh to 3 kWh and reduces interval-2 unmet load from 2 kWh to 0 kWh.
   - Raising interval 2 generation from 1 kWh to 3 kWh at 4 kWh storage also reduces interval-2 unmet load to 0 kWh directly, without reducing interval-1 spill.
2. **Why two apparent crew-compatible bookings still conflict, and why custody gates stay explicit.** Suppose an inert task requiring 3 kWh is proposed to run on interval-1 spilled energy during the half-open window [60, 120) in an exclusive work zone, while another crew-assigned task holds [105, 165) in the same zone. Even though the 3 kWh request fits inside the 5 kWh spill (margin +2 kWh) and two separate operators appear crew-compatible, the same-zone overlap is 15 minutes (105 to 120), so the bookings still conflict under the exclusive-zone rule (see the [humanoid shared-workspace audit](../../robotics/labs/humanoid-workspace.md)). Shifting the second booking to [120, 180) resolves the half-open overlap to 0 minutes because adjacent intervals [60, 120) and [120, 180) touch without overlapping. Even with non-negative spill margin and zero overlap, synthetic bookkeeping release remains blocked until the full custody sequence (**acquire → release → human review**) is recorded.

**Scope note:** This formative exercise is zero-point arithmetic and custody bookkeeping only. Protected assessments stay outside the exercise, and passing every check provides zero physical actuation, safety certification, construction authorization or sustainability proof.

## Reporting contract

Report one table per scenario with the declared initial reserves, the interval inputs, the served and unserved requests, the storage and reserve ends, and the floor status. State the priority order and coefficients. Keep the scenarios separate. Do not combine the three scenarios into a sustainability score, a reliability estimate or a confidence interval. The nine rows are linked by carried reserves and reuse arithmetic templates; they are not independent replicates. A descriptive statement such as “one of three scenarios crossed a floor” is appropriate; a pooled interval or a Wilson interval is not.

## Boundaries

This lab is synthetic bookkeeping under a shared energy budget. It does not model resource quality, treatment performance, nutrition, spare reliability, storage losses, degradation, demand growth, environmental effects, economics, labor, governance, maintenance or emergency response. This lab is not a sustainability assessment. A passing ledger is not sustainability evidence, reserve adequacy, self-sufficiency, resilience, safe occupancy, habitability or life-support performance. The [habitat-resource-sandbox](https://github.com/dylanstechmann/habitat-resource-sandbox) shared bus is link-only conceptual context; no code, profile or result is imported. [NASA ECLSS](https://www.nasa.gov/reference/environmental-control-and-life-support-systems-eclss) is a link-only reference for the breadth of real life-support subsystems, none of which is modeled here.

Return to the [closed-loop sustainability lesson](../modules/07-closed-loop-sustainability-and-resource-reserves.md) for the model derivation and the sustainability-claim boundary. The [programming contracts exercise](../../programming/modules/08-contracts-parsing-and-pure-functions.md) and [statistics pseudoreplication exercise](../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md) provide the interval-contract and independence rules used in the reporting contract.
