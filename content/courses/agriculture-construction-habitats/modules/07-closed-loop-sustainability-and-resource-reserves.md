# Closed-loop sustainability and resource reserves

**Status:** Original lesson in partial version 0.4.1; unreviewed and formative-only. Every scenario, reserve, floor, input, request and result below is synthetic. This is not a sustainability assessment, a reserve-adequacy study, a life-support design or an operating procedure.

## Learning objectives

1. Reconcile coupled energy, water, food and spares reserves across intervals with explicit inputs, served requests and reserve floors.
2. Apply a declared priority order and a shared energy budget to compute served and unserved requests, including a reserve-floor crossing.
3. Evaluate reserve-floor results descriptively per scenario without claiming sustainability, reliability, habitability or life-support performance.

## A passing ledger is not sustainability evidence

A resource ledger can close, a reserve can stay above its floor and a priority rule can serve every request in a toy model. None of those outcomes establishes that a real settlement, habitat or farm is sustainable. Sustainability would require evidence about demand over time, resource quality, environmental effects, replacement and repair capacity, social and economic arrangements, failure modes, uncertainty and the boundaries of the analysis. This lesson supplies none of that. It teaches arithmetic and claim discipline.

The word “closed” is also misleading if it hides flows. The synthetic model below still receives generation, water, food and spares from outside each interval, and it still has unmodeled losses and dependencies. A return flow is not a closed system. The ledger records what the declared quantities do; it does not show that a real loop could continue indefinitely.

## A coupled reserve model

The exercise uses one shared electricity budget to serve three resource requests. Water treatment, food production and spares fabrication each consume electricity at a declared coefficient:

> water treatment: 0.10 kWh per litre served.

> food production: 1.00 kWh per kilogram served.

> spares fabrication: 1.00 kWh per unit served.

The declared priority order is **water, then food, then spares**. This is an illustrative scheduling choice for the exercise, not a safety ranking or an emergency load-shedding policy. A real system would need validated criticality, protection, controls and operator procedures.

For each scenario and interval:

> available energy = storage start + generation.

> served water = min(water request, available energy / 0.10).

> energy used for water = 0.10 × served water; subtract it from available energy.

> served food = min(food request, remaining energy / 1.00).

> energy used for food = 1.00 × served food; subtract it from available energy.

> served spares = min(spares request, remaining energy / 1.00).

> energy used for spares = 1.00 × served spares; subtract it from available energy.

> storage end = remaining available energy.

Each resource reserve then carries forward:

> water end = water start + water input − served water.

> food end = food start + food input − served food.

> spares end = spares start + spares input − served spares.

A **reserve floor** is a declared minimum. A floor is crossed when the end reserve is strictly below the floor. The floor is not a guarantee of safety, quality or continuity. It is a bookkeeping threshold chosen for the exercise.

Unserved requests are reported in their own units and, for comparison only, in **kWh-equivalent** using the same coefficients. That comparison is an accounting convention, not a claim that a litre of water, a kilogram of food and a spare unit are interchangeable in real operations.

## Worked example: an energy-limited interval

Consider synthetic scenario S02, interval 2. Storage starts at 1.0 kWh and generation is 3.0 kWh, so available energy is 4.0 kWh. The water request is 20 L, which needs 2.0 kWh; all 20 L are served and 2.0 kWh remain. The food request is 4 kg, which would need 4.0 kWh, but only 2.0 kWh remain, so 2.0 kg are served and 2.0 kg are unserved. No energy remains for the two requested spares, so both spare units are unserved. Storage ends at 0 kWh, below the 3.0 kWh energy floor.

The interval therefore has a reserve-floor crossing and two kinds of unserved request. It does not show that the real system would fail in this order; the priority order is declared, not discovered. It also does not show that serving water first is ethically or operationally correct.

## Worked example: a water-floor crossing

In S02, interval 3, storage starts at 0 kWh and generation is 5.0 kWh. The water request is 20 L, using 2.0 kWh, so 3.0 kWh remain. The food request is 3 kg, using 3.0 kWh, so 0 kWh remain and the one requested spare is unserved. Water reserve starts at 23 L, receives 6 L and serves 20 L, ending at 9 L. The water floor is 15 L, so the water reserve floor is crossed even though every litre requested in that interval was served. A served request and a healthy-looking reserve can coexist with a floor violation caused by earlier drawdown and limited input.

## Three synthetic scenarios

The lab file contains three scenarios of three intervals each. Initial reserves are stated in the lab. S01 is a balanced case that stays above every floor. S02 is a stress case with an early energy-floor crossing and a later water-floor crossing. S03 is a recovery case that stays above every floor, with the spares reserve ending exactly at its floor in the final interval. Ending exactly at a floor is not a crossing under the declared strict rule.

The intervals within a scenario are linked by carried reserves, so they are not independent observations. The three scenarios reuse the same arithmetic templates and are not independent replicates either. Report each scenario and interval separately. Do not pool the nine rows into a sustainability score, a confidence interval, a failure rate or a reserve-adequacy conclusion. A descriptive count such as “one scenario crossed a floor” is appropriate; a Wilson interval over reused templates is not.

## Cross-checks with other courses

The [programming contracts exercise](../../programming/modules/08-contracts-parsing-and-pure-functions.md) treats interval duration, parsing rules and accumulated sampled intervals as explicit contracts ([programming-8](#/course/programming/lesson/programming-8)). The [statistics pseudoreplication exercise](../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md) explains why correlated rows cannot be treated as independent replicates ([statistics-9](#/course/statistics/lesson/statistics-9)). Both rules apply here: the nine interval rows are a linked ledger, not a sample, and the per-scenario counts are descriptive.

The owner's [habitat-resource-sandbox](https://github.com/dylanstechmann/habitat-resource-sandbox) repository includes a synthetic shared-electricity bus with a declared priority order and per-category requested, served and unserved energy. It is linked only as a personal hobby and learning project and as a conceptual analogy for priority and shedding. No code, profile, scenario or result is imported, and the priority order here is not the bus's order. The [NASA ECLSS](https://www.nasa.gov/reference/environmental-control-and-life-support-systems-eclss) page is a link-only reference for the breadth of real engineered life-support subsystems, none of which is modeled here.

## Common mistakes

Treating a floor as a safety limit, treating a served request as proof that the reserve is adequate, adding reserves across categories without conversion, or pooling linked intervals into an independence claim all misstate the exercise. Another mistake is assuming that a higher-priority category is morally or operationally more important; the order is a declared modeling choice. A zero unserved result means only that the declared requests fit the declared budget in that interval.

## Scope and boundaries

This lesson is synthetic bookkeeping. It does not model resource quality, treatment performance, food nutrition, spare reliability, storage losses, degradation, demand growth, environmental effects, economics, labor, governance or emergency response. It makes no sustainability, self-sufficiency, resilience, habitability or life-support claim. Passing ledgers are not sustainability evidence. Real reserve planning requires qualified engineering, scientific and operational review that this package does not supply.

Continue with the [sustainability replay lab](../labs/sustainability-replay.md) for the full nine-row dataset and worked checks, then the [cross-ledger reconciliation lab](../labs/cross-ledger-reconciliation.md) to keep separate streams, clocks and ledgers apart.
