# Farm dispatch and recovery accounting

**Status:** Original lesson in partial version 0.7.0; unreviewed and formative-only. Every interval, quantity, capacity and return below is synthetic. These ledgers are declared bookkeeping; they are not an efficiency, fuel-saving, reliability, sustainability or operating-authorization result.

## Learning objectives

1. Replay a synthetic shared-store farm dispatch ledger across linked intervals with opening stock, charge, dispatch, recovery and a capacity bound.
2. Reconcile a synthetic recovered-water ledger and distinguish recovered volumes from new supply.
3. Evaluate dispatch and recovery results descriptively without claiming efficiency, fuel savings, reliability, sustainability or operational approval.

## Two coupled ledgers for one synthetic farm week

A farm yard can dispatch a shared resource, here a declared electric equipment store, to tasks in an interval, and it can also return some flow to that store. Recovered energy is the flow the declared model returns to the store inside the interval; it is not new generation, and it is never counted twice. A second ledger tracks recovered water alongside local supply and a withdrawal request. The two ledgers share intervals but keep separate units and capacities, so their quantities are never added together.

The [storage vs generation dispatch calculator](#/tools/storage-vs-generation-dispatch) carries a store between two declared intervals and flags spill and booking overlap. The [water storage interval calculator](#/tools/water-storage-interval) applies the same carry discipline to litres. This lesson replays a six-interval synthetic week from [farm-dispatch-recovery.csv](../labs/farm-dispatch-recovery.csv). The file is original synthetic teaching data; preserve `data_status` as `synthetic-original` and never treat a row as a measured farm record.

## Declared model

Each interval applies the declared arithmetic:

> available energy (kWh) = opening + charge + recovered.

> delivered energy (kWh) = min(available energy, dispatch request).

> unserved energy (kWh) = dispatch request − delivered energy.

> closing energy (kWh) = min(capacity, available energy − delivered energy).

> spill energy (kWh) = max(0, available energy − delivered energy − capacity).

> available water (L) = opening water + local supply + recovered water.

> delivered water (L) = min(available water, water request).

> water shortfall (L) = water request − delivered water.

> closing water (L) = min(water capacity, available water − delivered water).

> water overflow (L) = max(0, available water − delivered water − water capacity).

The model assumes fixed declared intervals, no losses or conversion detail, partial service allowed, no supply beyond the declared charge and local-supply terms, and closing stock carried into the next interval. The capacity term bounds what the store can hold; a store that reaches capacity spills or overflows instead of saving the excess.

## Fields

| Field | Meaning and use |
| --- | --- |
| `interval_id`, `scenario` | Descriptive synthetic identity; not an independent-study or machine identifier |
| `opening_energy_kwh` | Declared store content at the start of the interval |
| `charge_kwh` | Declared new electrical energy put into the store during the interval |
| `recovered_energy_kwh` | Declared energy returned to the store by the interval model |
| `dispatch_request_kwh` | Declared energy requested by the interval's tasks |
| `energy_capacity_kwh` | Declared maximum store content |
| `opening_water_l` | Declared water stock at the start of the interval |
| `local_supply_l` | Declared water received from local supply during the interval |
| `recovered_water_l` | Declared water returned to the store by the interval model |
| `water_request_l` | Declared water withdrawal requested by the interval |
| `water_capacity_l` | Declared maximum water store content |
| `data_status` | Provenance label; every row is `synthetic-original` |

## Worked example: two intervals

For interval F02 the energy ledger opens at 3.5 kWh, receives no charge, and records 2.0 kWh recovered, so available energy is 3.5 + 0 + 2.0 = **5.5 kWh**. The dispatch request is 6.0 kWh, so delivered energy is min(5.5, 6.0) = **5.5 kWh**, unserved energy is **0.5 kWh**, and the closing store is **0 kWh**. The shortfall is a property of this declared interval, not a measured dispatch failure.

For interval F03 the ledger opens at 6.0 kWh and receives 5.0 kWh of charge, so available energy is **11.0 kWh**. The request is only 1.0 kWh, so delivered energy is **1.0 kWh** and the store would close at 10.0 kWh. The declared capacity is 8.0 kWh, so the closing store is **8.0 kWh** and **2.0 kWh spills**. Spilling does not mean the energy was consumed or lost in a measured system; it is an accounting consequence of the declared capacity bound.

The water ledger follows the same discipline. In F02 it opens at 4 L, receives 2 L of local supply and 1 L recovered, so available water is **7 L**; the 9 L request is partly served, delivered water is **7 L**, and the shortfall is **2 L**. In F04 it opens at 4 L, receives 1 L local and 8 L recovered, so available water is **13 L**; the 4 L request is fully served and the closing store is min(12, 9) = **9 L**.

## Six synthetic intervals

| Interval | Scenario | Opening energy (kWh) | Charge (kWh) | Recovered energy (kWh) | Dispatch request (kWh) | Energy capacity (kWh) | Opening water (L) | Local supply (L) | Recovered water (L) | Water request (L) | Water capacity (L) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| F01 | Week-start delivery round | 2.0 | 6.0 | 0.5 | 5.0 | 8.0 | 12 | 4 | 6 | 18 | 12 |
| F02 | Storm-delayed dispatch | 3.5 | 0.0 | 2.0 | 6.0 | 8.0 | 4 | 2 | 1 | 9 | 12 |
| F03 | Recovery-heavy light day | 6.0 | 5.0 | 0.0 | 1.0 | 8.0 | 0 | 5 | 2 | 3 | 12 |
| F04 | Full-week peak dispatch | 8.0 | 0.0 | 1.0 | 9.5 | 8.0 | 4 | 1 | 8 | 4 | 12 |
| F05 | Dry store day | 0.0 | 0.0 | 0.0 | 1.0 | 8.0 | 9 | 0 | 6 | 6 | 12 |
| F06 | Recovery and overflow check | 4.0 | 3.0 | 1.5 | 4.0 | 8.0 | 11 | 4 | 1 | 2 | 12 |

Compute every interval in this order:

1. Add opening, charge and recovered to obtain available energy.
2. Take the smaller of available energy and the dispatch request as delivered energy.
3. Subtract delivered energy from the request for unserved energy.
4. Subtract delivered energy from available energy and cap the result at the declared capacity for the closing store.
5. Subtract delivered energy and the capacity from available energy, floored at zero, for spill.
6. Repeat the same five steps for the water ledger with its own request, supply and capacity.
7. State which term, if any, limited the interval.

## Self-check

| Interval | Delivered energy (kWh) | Unserved (kWh) | Closing energy (kWh) | Spill (kWh) | Delivered water (L) | Shortfall (L) | Closing water (L) | Overflow (L) | Limiting condition |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| F01 | 5.0 | 0 | 3.5 | 0 | 18 | 0 | 4 | 0 | None; capacity holds the closing store |
| F02 | 5.5 | 0.5 | 0 | 0 | 7 | 2 | 0 | 0 | Energy and water both short of the request |
| F03 | 1.0 | 0 | 8.0 | 2.0 | 3 | 0 | 4 | 0 | Capacity bound reached after delivery |
| F04 | 9.0 | 0.5 | 0 | 0 | 4 | 0 | 9 | 0 | Recovered flow covers the request; energy store empties |
| F05 | 0 | 1.0 | 0 | 0 | 6 | 0 | 9 | 0 | Empty store; request unserved |
| F06 | 4.0 | 0 | 4.5 | 0 | 2 | 0 | 12 | 2.0 | Water store reaches capacity and overflows |

## Recovery is accounting, not generation

Recovered energy and recovered water are declared returned flows inside an interval. They add to availability exactly once and never become new generation or new supply. A recovery share depends entirely on the declared denominator: dividing recovered flow by the dispatch request, by the available total or by the closing store gives three different numbers, so any share must state its base. Counting a recovered flow as both an input and an offset inflates availability and is a double-counting error. None of these quantities is a measured recovery rate from real machinery or real water treatment.

## Reporting and boundaries

Report one row per interval with delivered, unserved, closing, spill or overflow values and the limiting condition. The six rows reuse a small set of arithmetic templates and are not independent replicates; do not pool them into an efficiency, savings, reliability, reserve-adequacy or sustainability claim. This lesson is synthetic bookkeeping under declared capacities and requests. It does not model real machinery duty cycles, terrain, weather, task priorities, battery degradation, water quality or control logic. A high recovery figure is not fuel savings, and a fully served interval is not operational readiness, reliability or sustainability evidence. Real dispatch planning requires measured duty data, qualified equipment review and local operating authorization that this package does not supply.

## Link-only context

The owner's [rural-florida-agriculture](https://github.com/dylanstechmann/rural-florida-agriculture) and [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) repositories are personal hobby and learning projects linked only for rural-context and equipment-context descriptions. No code, calculation, parameter, data file or validation claim is imported, and no number in this lesson comes from them. [MIT OCW 1.74, Land, Water, Food, and Climate, Fall 2020](https://ocw.mit.edu/courses/1-74-land-water-food-and-climate-fall-2020/) is a link-only comparator for resource-boundary framing; topic alignment is not course equivalence.

## Cross-checks

The [cross-ledger reconciliation lab](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-13) keeps separate clocks and ledgers and treats evidence as distinct from readiness. The [operating-versus-construction energy lesson](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-12) separates a recurring load from a one-time total with the same descriptive discipline. The [closed-loop habitat balances lesson](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-6) places these interval ledgers inside the wider habitat accounting boundaries. The [water storage interval calculator](#/tools/water-storage-interval) and the [storage vs generation dispatch calculator](#/tools/storage-vs-generation-dispatch) are the shared tools behind this lesson.
