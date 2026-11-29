# Habitat outage-budget lab

**Status:** Original zero-point lab in partial version 0.3.0; unreviewed and formative-only. Every row in `habitat-outage-budget.csv` is original synthetic data. No row is a physical measurement, an independent experiment, a reliability trial or a life-support result. This is not a life-support design, habitability assessment or emergency procedure.

## Learning objectives

1. Compute demand, delivered energy and unserved energy for a synthetic outage using load, duration, backup power and stored energy.
2. Distinguish a power-limited shortfall from an energy-limited shortfall and determine when stored energy is exhausted before the interval ends.
3. Evaluate outage-budget results against the calculator's assumptions without making reliability, habitability or life-support claims.

## Calculator and dataset

Open the [habitat outage budget calculator](#/tools/habitat-outage) and download [habitat-outage-budget.csv](habitat-outage-budget.csv). Work with a spreadsheet or a simple table reader; no executable project code is required. Preserve the original file and make a working copy for calculations. Every `data_status` field must remain `synthetic-original`.

The calculator uses the following declared model for one interval:

> demand (kWh) = load (kW) × duration (h).

> deliverable power (kW) = min(load, backup power limit).

> delivered energy (kWh) = min(usable stored energy, deliverable power × duration).

> unserved energy (kWh) = demand − delivered energy.

> stored energy remaining (kWh) = usable stored energy − delivered energy.

The model assumes a constant critical load, partial service is allowed, the store receives no recharge during the interval, and the stored energy is already the usable amount at the load after reserves and losses. It covers electricity only. The backup power limit caps how fast energy can be delivered; stored energy caps how long that delivery can continue. Those are different constraints.

## Fields

| Field | Meaning and use |
| --- | --- |
| `record_id`, `scenario` | Descriptive synthetic identity; not an independent-study identifier |
| `load_kw` | Declared constant critical electrical load |
| `duration_h` | Length of the synthetic outage interval |
| `backup_power_kw` | Maximum backup electrical power available at the load |
| `stored_energy_kwh` | Usable stored electrical energy available at the start of the interval |
| `data_status` | Provenance label; every row is `synthetic-original` |

## Worked example with the calculator defaults

The calculator opens with a 0.35 kW load, an 8 h outage, a 0.25 kW backup power limit and 3 kWh of usable stored energy. Demand is 0.35 × 8 = **2.8 kWh**. Deliverable power is min(0.35, 0.25) = 0.25 kW, so the power limit can deliver at most 0.25 × 8 = **2.0 kWh** over the interval. Stored energy is larger, so delivered energy is min(3.0, 2.0) = **2.0 kWh**. Unserved energy is 2.8 − 2.0 = **0.8 kWh**, and stored energy remaining is 3.0 − 2.0 = **1.0 kWh**.

The nonzero remaining energy does not mean the outage was fully served. The backup source could not deliver power fast enough, so 0.8 kWh of demand went unmet even though 1.0 kWh stayed in the store. Increasing only the stored energy would not close that gap; the power limit would still cap delivery.

## Six synthetic scenarios

| Record | Scenario | Load (kW) | Duration (h) | Backup power (kW) | Stored energy (kWh) |
| --- | --- | ---: | ---: | ---: | ---: |
| O01 | Power-limited partial service | 0.40 | 6 | 0.25 | 3.0 |
| O02 | Storage exhausted early | 0.50 | 8 | 0.60 | 2.0 |
| O03 | Ample backup, full service | 0.30 | 4 | 0.75 | 3.0 |
| O04 | Exact energy match | 0.20 | 5 | 0.20 | 1.0 |
| O05 | Zero-duration interval | 0.60 | 0 | 0.10 | 0.5 |
| O06 | Zero-load interval | 0.00 | 6 | 0.25 | 3.0 |

Compute every row in this order:

1. Multiply load by duration to obtain demand.
2. Take the smaller of load and backup power as deliverable power.
3. Multiply deliverable power by duration to obtain the power-cap energy.
4. Take the smaller of stored energy and power-cap energy as delivered energy.
5. Subtract delivered energy from demand for unserved energy.
6. Subtract delivered energy from stored energy for remaining energy.
7. State which constraint, if any, limited the result.

## Self-check

| Record | Demand (kWh) | Delivered (kWh) | Unserved (kWh) | Remaining (kWh) | Limiting condition |
| --- | ---: | ---: | ---: | ---: | --- |
| O01 | 2.4 | 1.5 | 0.9 | 1.5 | Backup power below load; stored energy remains |
| O02 | 4.0 | 2.0 | 2.0 | 0 | Stored energy exhausted after 4 h |
| O03 | 1.2 | 1.2 | 0 | 1.8 | None; backup power exceeds load and energy covers demand |
| O04 | 1.0 | 1.0 | 0 | 0 | Stored energy exactly meets demand |
| O05 | 0 | 0 | 0 | 0.5 | Zero-duration interval |
| O06 | 0 | 0 | 0 | 3.0 | Zero-load interval |

For O02, the power limit is above the load, so the source can deliver the full 0.5 kW. The 2.0 kWh store lasts 2.0/0.5 = 4 h. The remaining 4 h are unserved at 0.5 kW, which is 2.0 kWh. Remaining stored energy is zero. The exhaustion time is a property of this declared model, not a measured runtime.

For O03, the backup power limit is above the load, so the source delivers the load rather than its full rating. The interval needs 0.30 × 4 = 1.2 kWh, and the 3.0 kWh store covers it. Unserved energy is zero and 1.8 kWh remains. A larger backup rating alone does not create more stored energy.

## Reporting and boundaries

Report one row per scenario with demand, delivered energy, unserved energy, remaining energy, the limiting condition and the declared assumptions. These six rows reuse a small set of arithmetic templates and are not independent replicates. Do not pool them into a reliability distribution, failure rate, confidence interval or reserve-adequacy claim.

The exercise is electricity-only bookkeeping under a constant load and no recharge. It does not model temperature, air quality, water, waste, fire, medical needs, controls, conversion losses beyond the declared usable energy, or time-varying demand. A zero unserved result therefore does not establish backup adequacy, redundancy, reliability, sustainability, safe occupancy, habitability or life-support performance. Real reserve planning, load studies, protection coordination and emergency procedures require qualified engineering and local evidence that this lab does not supply.

Continue with the [closed-loop balance lesson](../modules/06-closed-loop-habitat-balances.md) for the surrounding energy and water ledgers, or with the [synthetic audit lab](habitat-audit-lab.md) for per-row residual checking.

## Common mistakes

- Treating the backup power rating as stored energy or as an energy quantity.
- Using the backup power limit in place of the load when computing demand.
- Reporting remaining stored energy as evidence that every demand was met.
- Assuming a large power rating can recharge or stretch a small store during the outage.
- Converting a zero unserved result into a reliability, habitability or life-support claim.

## Scope and sources

This is a synthetic arithmetic exercise, not a habitat operation, reliability study or engineering validation. [NASA ECLSS](https://www.nasa.gov/reference/environmental-control-and-life-support-systems-eclss) remains a link-only reference for the breadth of real engineered life-support subsystems, none of which is modeled here. [MIT OCW 1.040](https://ocw.mit.edu/courses/1-040-project-management-spring-2004/pages/syllabus/) is a link-only comparator for documenting assumptions, review and control decisions. The owner's [habitat-resource-sandbox](https://github.com/dylanstechmann/habitat-resource-sandbox) is a personal hobby and learning project linked only as a resource-simulation exploration; this lab and CSV import none of its code, parameters or data.
