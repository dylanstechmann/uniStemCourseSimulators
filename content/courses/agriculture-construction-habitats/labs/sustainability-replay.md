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

## Reporting contract

Report one table per scenario with the declared initial reserves, the interval inputs, the served and unserved requests, the storage and reserve ends, and the floor status. State the priority order and coefficients. Keep the scenarios separate. Do not combine the three scenarios into a sustainability score, a reliability estimate or a confidence interval. The nine rows are linked by carried reserves and reuse arithmetic templates; they are not independent replicates. A descriptive statement such as “one of three scenarios crossed a floor” is appropriate; a pooled interval or a Wilson interval is not.

## Boundaries

This lab is synthetic bookkeeping under a shared energy budget. It does not model resource quality, treatment performance, nutrition, spare reliability, storage losses, degradation, demand growth, environmental effects, economics, labor, governance, maintenance or emergency response. This lab is not a sustainability assessment. A passing ledger is not sustainability evidence, reserve adequacy, self-sufficiency, resilience, safe occupancy, habitability or life-support performance. The [habitat-resource-sandbox](https://github.com/dylanstechmann/habitat-resource-sandbox) shared bus is link-only conceptual context; no code, profile or result is imported. [NASA ECLSS](https://www.nasa.gov/reference/environmental-control-and-life-support-systems-eclss) is a link-only reference for the breadth of real life-support subsystems, none of which is modeled here.

Return to the [closed-loop sustainability lesson](../modules/07-closed-loop-sustainability-and-resource-reserves.md) for the model derivation and the sustainability-claim boundary. The [programming contracts exercise](../../programming/modules/08-contracts-parsing-and-pure-functions.md) and [statistics pseudoreplication exercise](../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md) provide the interval-contract and independence rules used in the reporting contract.
