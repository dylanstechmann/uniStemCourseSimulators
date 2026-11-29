# Synthetic-data habitat audit lab

**Status:** Original zero-point lab in partial version 0.2.0; unreviewed and formative-only. Every row in `habitat-audit.csv` is original synthetic data. No row is a physical measurement, independent experiment or life-support result.

## Learning objectives

1. Recompute every synthetic energy and water row and quantify any nonzero balance residual.
2. Identify missing sensors, timer conflicts and review-gate failures without converting absent data into zero values.
3. Report per-scenario findings without treating reused or correlated rows as independent replicates or as real habitat evidence.

## Evidence and data dictionary

Download [habitat-audit.csv](habitat-audit.csv). Work with a spreadsheet or a simple table reader; no executable project code is required. Preserve the original file and make a working copy for calculations. Every `data_status` field must remain `synthetic-original`.

| Fields | Meaning and audit use |
| --- | --- |
| `record_id`, `scenario`, `duration_h` | Descriptive scenario identity and interval; identities are not independent-study identifiers |
| `grid_kwh`, `backup_kwh` | Declared electrical supplies for the interval |
| `lighting_kwh`, `climate_kwh`, `pumps_controls_kwh` | Declared load allocations within the model boundary |
| `water_start_l`, `water_input_l`, `water_recovered_l`, `water_consumed_l`, `water_end_l` | Opening stock, two input routes, declared consumption and closing stock |
| `temperature_status`, `human_gate` | Measurement availability and review status, not a temperature value or approval certificate |

For each row compute:

> energy residual = grid + backup − lighting − climate − pumps/controls.

> water residual = start + new input + recovered − consumed − end.

Keep the sign. A positive energy residual means supply exceeds declared loads; a negative one means declared loads exceed supply. Either can reveal a boundary or measurement problem. Do not add an “other” category just to force zero.

## Audit sequence

**1. Check provenance and shape.** Confirm six unique record IDs, the expected columns and the synthetic label. Check that outage rows A02 and A05 use their own durations rather than inheriting 24 h. Note that A01 and A06 reuse the normal-template structure; their agreement is not independent replication.

**2. Recompute all balances.** Rows A01, A02, A04, A05 and A06 have zero residuals under the declared model. A03 is deliberately discrepant: 30 − 14.4 − 9.6 − 4.8 = **+1.2 kWh**, and 138 + 30 + 40 − 50 − 156 = **+2 L**. Report both instead of hiding them in an adjustment.

**3. Audit missing evidence.** A04 has `temperature_status = missing`. This is not a zero temperature, a favourable temperature or proof of an excursion. Do not borrow A01's status as a measurement. A03 and A04 have unresolved human gates, so the audit cannot label their concepts reviewed even where arithmetic happens to close.

**4. Describe outage evidence separately.** A02 and A05 record 3.6 kWh and 2.4 kWh backup supply. Their descriptive total is **6.0 kWh**. Report it alongside the row durations of 6 and 8 h and each scenario's loads. The sum is not a reliability distribution or proof of adequate reserve.

**5. Write a per-scenario handoff.** Use one row per scenario with energy residual, water residual, missing evidence, gate status and required next evidence. Add a short narrative identifying the synthetic and correlated-data limitations. Do not pool the rows into Wilson intervals, confidence intervals, failure rates or a claim about a real habitat.

## Expected self-check

A complete audit contains all six rows, both formulas, A03's two nonzero residuals, A04's missing-temperature flag, the two outage durations and a statement that reused templates do not create independent evidence. It also explains why zero balance residuals cannot establish water quality, structural safety, actuator response or life-support performance.

## Extension: compare finite stocks on Earth, the Moon and Mars

Download [site-comparison.csv](site-comparison.csv) as a separate dataset. These nine invented rows are three 18-hour scenarios on the same demand schedule. The site names label scenarios. The numbers represent stipulated inputs and carry no environmental or habitat design data. Use the first exercise above to check arithmetic residuals, then use this one to distinguish arithmetic closure from filling demand and retaining stock.

Each row covers one interval from `start_h` to `end_h`. Only the first row of each site has an `initial_l` value. After that, the previous closing stock is the next opening stock. `external_l` crosses the system boundary. `reclaimed_l` is an internal transfer into the modeled reservoir. `demand_l` is a request. `treatment_state` and `temperature_status` describe the supplied records. The latter gives the availability of evidence and contains no temperature measurement.

Use this sequence, with arrivals credited at the start of each interval and no reservoir capacity limit in this exercise:

1. Available stock = opening stock + external arrival + reclaimed arrival.
2. Delivered = the smaller of available stock and demand. Unmet = demand − delivered.
3. Closing stock = available stock − delivered. Mark the first interval end where closing stock is strictly below the exercise's 8 L floor.
4. Check that opening + arrivals = delivered + closing at every interval. Record the first interval end with unmet demand separately from the floor crossing.

For the first lunar row, 20 + 0 + 8 gives 28 L available. It delivers 16 L and closes at 12 L. The second row has zero arrivals. It delivers 12 L against a 16 L request, closes at 0 L, and leaves 4 L unmet. Its balance still closes: 12 L in stock equals 12 L delivered plus 0 L remaining. The temperature record is missing in that interval. The row supports a water bookkeeping result and leaves temperature unknown.

### Make two controlled changes

- For Earth, remove only external arrivals. Compare first floor crossing and total unmet with the baseline. This isolates the dependence of the toy ledger on the declared deliveries.
- For the Moon, leave treatment unavailable in the final interval and remove only that interval's reclaimed arrival. Compute the change in water delivered and unmet. Label this a hypothetical no-spare branch. The missing reading in the original second interval remains missing.

Then test competing allocations separately. In the first Earth interval, 8 L enters the modeled reservoir as reclaimed transfer. A farm planner asks for 5 L from that same stream. If the diversion is allowed in a new branch, the reservoir receives 3 L and the farm receives 5 L. The reservoir closes at 25 L in that branch. Retaining its baseline 8 L credit would record 13 L from an 8 L source. Keep the farm receipt and reservoir receipt in one reconciliation and give any construction-equipment energy a separate boundary.

### Self-check

Report the clocks at the end of each completed interval. Use “none in 18 h” when the event never occurs within the replay.

| Replay | Closing stocks at 6, 12, 18 h (L) | First below floor | First unmet | Total unmet (L) |
| --- | --- | --- | --- | --- |
| Earth | 30, 22, 24 | none | none | 0 |
| Moon | 12, 0, 0 | 12 h | 12 h | 12 |
| Mars | 26, 16, 0 | 18 h | none | 0 |
| Earth, external arrivals removed | 16, 8, 0 | 18 h | none | 0 |
| Moon, no spare | 12, 0, 0 | 12 h | 12 h | 20 |

The no-spare branch loses 8 L of deliveries. Earth without imports reaches exactly 8 L at hour 12 and crosses the strict floor at hour 18. Mars also crosses the floor without an unmet request in these rows. Report delivered quantities, shortfalls and missing evidence before comparing scenarios. A longer run would require new assumptions about energy, consumables, waste and deliveries. An 18-hour balance establishes only the bookkeeping shown here.

Continue with the [replay contract exercise](../../programming/modules/08-contracts-parsing-and-pure-functions.md) to specify the input and failure rules, or with the [paired evidence exercise](../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md) to make the reporting denominator explicit.

## Common mistakes

- Auditing only A03 and assuming every other row closes without recomputation.
- Dropping residual signs or replacing them with unexplained balancing categories.
- Treating `missing` as zero or as permission to impute silently.
- Counting reused synthetic templates as independent experiments.
- Turning descriptive outage totals into real-world reliability or habitability claims.

## Scope and sources

This is a data-integrity exercise, not a habitat operation or statistical validation. [NASA ECLSS](https://www.nasa.gov/reference/environmental-control-and-life-support-systems-eclss) remains a link-only reference for the breadth of real engineered life-support subsystems, none of which is validated here. The owner's [habitat-resource-sandbox](https://github.com/dylanstechmann/habitat-resource-sandbox) is a personal hobby and learning project linked only as a resource-simulation exploration; this CSV is newly authored and imports none of its code or data. [MIT OCW 1.040](https://ocw.mit.edu/courses/1-040-project-management-spring-2004/pages/syllabus/) is a link-only comparator for documenting review and control decisions.
