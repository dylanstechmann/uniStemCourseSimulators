# Oxygen transfer and consumption

Oxygen must cross a gas–liquid interface before dissolved oxygen can reach a cell. A vessel may contain abundant oxygen in its headspace and still have a low dissolved concentration if transfer is slow or cellular uptake is rapid. Keeping transfer, uptake, and dissolved concentration as separate quantities makes that limitation visible.

## Transfer depends on the concentration gap

A common well-mixed estimate of the oxygen transfer rate is

$$OTR=k_La(C^*-C),$$

where $C$ is the bulk dissolved-oxygen concentration and $C^*$ is the equilibrium concentration for the specified gas composition, pressure, temperature, and medium. The volumetric mass-transfer coefficient $k_La$ has units of inverse time, so multiplying it by a concentration difference gives amount per volume per time. The difference $C^*-C$ is the driving force: transfer slows as the liquid approaches equilibrium and is zero in this model when $C=C^*$.

The equation is a compact model, not a direct measure of oxygen delivery to every cell. $C^*$ depends on the gas and liquid conditions, and $k_La$ depends on vessel geometry, fluid properties, and operating conditions. A reported coefficient is meaningful only with its units, measurement conditions, and method. It should not be treated as a universal vessel constant.

## Cellular uptake is a separate demand

Let $q_{O_2}$ be the specific oxygen uptake rate per viable cell and $X_v$ the viable-cell concentration. The volumetric oxygen uptake rate is

$$OUR=q_{O_2}X_v.$$

For example, if $q_{O_2}$ is in mol/(cell·s) and $X_v$ is in cells/L, $OUR$ is mol/(L·s). Convert both the amount and time units before comparing it with an $OTR$ reported in mmol/(L·h). Total cell count cannot replace viable-cell concentration unless the uptake convention explicitly accounts for viability. The specific rate may also change with cell state, substrate, temperature, and dissolved oxygen; a fixed value is a stated modeling assumption.

## A dissolved-oxygen balance connects them

For a constant-volume, well-mixed liquid with constant parameters and no other oxygen sources or sinks, the balance is

$$\frac{dC}{dt}=k_La(C^*-C)-q_{O_2}X_v=OTR-OUR.$$

If transfer exceeds uptake, $C$ rises in this idealized model. If uptake exceeds transfer, $C$ falls. At a steady concentration the two rates are equal, giving $C_{ss}=C^*-OUR/k_La$ when the assumed parameters remain constant. This value must be physically plausible and high enough for the intended analysis; matching the rates at near-zero dissolved oxygen does not establish that cells have adequate oxygen.

For a chosen target $C_{target}$, the simple feasibility check is

$$k_La(C^*-C_{target})\ge q_{O_2}X_v.$$

The left side is transfer capacity at that target, not the maximum transfer rate at zero dissolved oxygen. Equality leaves no allowance for variation in uptake, measurement error, or spatial differences, so it is a boundary calculation rather than evidence of robust operation.

**Worked example.** A synthetic culture has $2\times10^6$ viable cells/mL and a stipulated uptake rate of $1\times10^{-16}$ mol/(cell·s). Converting to $2\times10^9$ cells/L gives $OUR=2\times10^{-7}$ mol/(L·s), or $0.72$ mmol/(L·h). In a second synthetic example, $k_La=10$ h$^{-1}$, $C^*=0.20$ mmol/L, and $C=0.10$ mmol/L give $OTR=1.00$ mmol/(L·h). If uptake is $1.50$ mmol/(L·h), the balance is $-0.50$ mmol/(L·h): the assumed bulk concentration is declining, not at steady state. These values illustrate unit conversion and a first-order balance; they are not operating recommendations.

## What a bulk estimate can miss

The bulk balance assumes mixing is fast enough that one concentration represents the liquid. Cells can experience gradients near bubbles, feed points, dense aggregates, or poorly mixed regions, and the probe has its own location, response time, and calibration uncertainty. Gas flow and agitation can alter transfer while also changing bubbles, foam, shear, and product attributes. A dissolved-oxygen trace therefore needs context about probe location and response, sampling interval, culture state, and the conditions under which $k_La$ and $q_{O_2}$ were estimated. A favorable bulk calculation alone does not establish local oxygen sufficiency or process performance.

## Extension: a finite-stock dissolved-oxygen budget

Download the synthetic ledger [oxygen-budget.csv](/api/v1/courses/bioreactors/resources/labs/oxygen-budget.csv). Every number in it is invented for this exercise; the rows are bookkeeping records, not measurements of any real vessel, cell line or process. The reference SHA-256 of the distributed CSV is `988b130b86f2b9feaf4576a0c7b1dccc248147a3a663a320fa88c06f6563f82f`. It refers to the file as distributed, including its line endings. Work from a copy when making changes.

Three vessels — `alpha`, `beta` and `gamma` — each report three contiguous 30-minute intervals from minute 0 to minute 90. Only each vessel's first row carries `initial_mg`; after that, the previous closing stock is the next opening stock. `transfer_mg` is the modeled oxygen transferred into the liquid over the interval and `demand_mg` is the modeled cellular demand over the same interval. `probe_state` describes the probe record, not the liquid: `recorded` rows carry a validated reading and the one `unvalidated` row carries none, so a missing reading is an evidence gap, never a measured zero.

Replay each vessel with this sequence, with arrivals credited at the start of each interval and no headspace credit in this exercise:

1. Available stock = opening stock + transfer.
2. Delivered = the smaller of available stock and demand. Unmet = demand − delivered.
3. Closing stock = available stock − delivered. Mark the first interval end at which the closing stock is strictly below this exercise's 3.0 mg analysis floor.
4. Check that opening + transfer = delivered + closing at every interval, and keep the floor crossing separate from the first unmet interval.

The 3.0 mg floor is a stated analysis threshold for this exercise only. It is not a control interlock, a validated process limit or a claim about any real culture.

Work two rows by hand before replaying the rest. Beta's middle interval opens at 4.5 mg, receives 0.8 mg and closes at 4.5 + 0.8 − 2.9 = **2.4 mg**, the first closing below the floor, at minute 60. Gamma's middle interval opens at 4.5 mg, receives 0.4 mg and faces a 5.0 mg demand: 4.9 mg is delivered, **0.1 mg is unmet**, and the stock closes at 0.0 mg, so gamma's first floor crossing and first unmet interval are the same interval. Both balances close: 5.3 = 2.9 + 2.4 and 4.9 = 4.9 + 0.0.

### Self-check

| Replay | Closing stock at 30, 60, 90 min (mg) | First below 3.0 mg | First unmet | Total unmet (mg) |
| --- | --- | --- | --- | --- |
| alpha | 7.5, 6.2, 5.0 | none in 90 min | none | 0 |
| beta | 4.5, 2.4, 1.5 | 60 min | none | 0 |
| gamma | 4.5, 0.0, 0.3 | 60 min | 60 min | 0.1 |
| gamma, minute-30 sparge removed | 4.5, 0.0, 0.3 | 60 min | 60 min | 0.5 |

Two controlled changes complete the exercise. Removing gamma's minute-30 sparge (the 0.4 mg transfer) leaves 4.5 mg available against the same 5.0 mg demand: total unmet demand rises from 0.1 to **0.5 mg** while every closing stock is unchanged, because the shortfall is absorbed by the unmet column rather than by the stock. Ignoring beta's unvalidated probe record changes no closing stock at all: the ledger balances from the stated transfer and demand columns, and the flag marks evidence availability, not a numeric value. Report the stock ledger and the evidence status together.

### Spheroid critical radius

A separate synthetic table models oxygen inside a spherical aggregate with uniform uptake and diffusion from the surface. Under that zero-order model the center concentration stays above a modeled floor $c_{min}$ only while the radius is below

$$R_{crit}=\sqrt{6D\,(c_{bulk}-c_{min})/\text{uptake}},$$

with the diffusivity $D$ in mm²/h and the concentrations and uptake in consistent mg/L units. All four rows are invented.

| Spheroid | D (mm²/h) | Uptake (mg/L/h) | c_bulk (mg/L) | c_min (mg/L) | R (mm) | R_crit (mm) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| s1 | 0.020 | 0.012 | 0.20 | 0.06 | 1.5 | 1.183 |
| s2 | 0.018 | 0.024 | 0.18 | 0.05 | 0.9 | 0.765 |
| s3 | 0.015 | 0.030 | 0.15 | 0.05 | 0.5 | 0.548 |
| s4 | 0.012 | 0.012 | 0.12 | 0.04 | 0.7 | 0.693 |

Only s3 has a radius below its critical radius (0.5 < 0.548), so only s3's center stays above its modeled floor; s4 clears its critical radius by the smallest margin. Recompute each critical radius by hand before trusting the classification. This closed-form estimate does not establish that any real spheroid is oxygenated or necrotic; a validated measurement or a finer transport model is required before any such claim.

The same interval-ledger shape carries the water inventory in the [habitat audit lab](../../agriculture-construction-habitats/labs/habitat-audit-lab.md) ([site comparison](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-7)). The [replay contract exercise](../../programming/modules/08-contracts-parsing-and-pure-functions.md) turns such a recurrence into a pure function with explicit input checks ([programming-8](#/course/programming/lesson/programming-8)), and the [paired evidence exercise](../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md) separates the covered denominator from the reported mean ([statistics-9](#/course/statistics/lesson/statistics-9)). These are separate synthetic exercises and no data crosses between them.

## Common mistakes

- Comparing $OTR$ and $OUR$ before converting them to the same volume, amount, and time units.
- Using $C^*$ in place of the actual driving force $C^*-C$.
- Treating a negative $OTR-OUR$ as a steady state; it predicts a falling dissolved concentration in this model.
- Assuming a bulk probe reports every cell's oxygen environment or that $k_La$ and $q_{O_2}$ stay fixed across conditions.
