# Measuring volume and checking pipettes

Every concentration in the laboratory depends on a volume. This lesson sorts volumetric devices by what they are designed to do, separates accuracy from precision, sets out micropipette technique and the errors each lapse causes, and shows how to check a pipette by weighing water.

## Learning objectives

By the end of this lesson, you should be able to:

1. Choose a volumetric device for a task, distinguishing devices calibrated to contain from those calibrated to deliver.
2. Distinguish systematic from random error and compute both, as percentages, from replicate measurements.
3. Explain how pre-wetting, immersion depth, angle, speed and touch-off affect the volume an air-displacement pipette delivers, and when reverse pipetting is preferable.
4. Convert gravimetric readings of water to volume with a temperature-dependent factor Z, and decide whether a pipette meets acceptance limits.

## Devices and what they are calibrated for

| Device | Calibrated | Typical use |
| --- | --- | --- |
| Volumetric flask | to contain (TC) one volume | making a solution up to an exact volume |
| Volumetric (transfer) pipette | to deliver (TD) one volume | transferring an exact volume of a standard |
| Burette | to deliver variable volumes | titration |
| Graduated cylinder | to contain, graduated | approximate volumes of reagents and media |
| Serological pipette | to deliver, graduated | millilitre transfers in culture work |
| Air-displacement micropipette | to deliver, adjustable | microlitre transfers of aqueous liquids |
| Positive-displacement pipette | to deliver, adjustable | viscous, volatile or dense liquids |

A flask marked TC holds the stated volume when filled to the mark; pouring it out delivers slightly less, because a film stays on the glass. A pipette marked TD delivers the stated volume when drained as specified, and the liquid that remains in the tip is accounted for in its calibration. Beakers and flask graduations are not measuring devices. Class A glassware is made and marked to tighter tolerances than Class B; use it, with its marked tolerance, when a volume enters a calculation.

## Accuracy and precision

Repeated deliveries scatter around a mean. **Systematic error** (inaccuracy) is how far the mean lies from the intended value; **random error** (imprecision) is the scatter around the mean. Both are commonly reported as percentages of the nominal volume V₀:

  systematic error = (V̄ − V₀)/V₀ × 100,  random error (CV) = s/V̄ × 100,

where V̄ is the mean delivered volume and s the sample standard deviation. A pipette can be precise and inaccurate (tightly grouped around the wrong value, often a calibration offset) or accurate on average and imprecise (often a worn seal or poor technique). Averaging more replicates shrinks the effect of random error on the mean; it does nothing to systematic error.

Relative error grows at the low end of a pipette's range. An absolute error of 1 µL is 1% of 100 µL but 10% of 10 µL, so choose the smallest pipette whose range includes the volume.

## Technique with an air-displacement pipette

An air-displacement pipette moves a piston that draws an air cushion, and the air cushion draws the liquid. Anything that changes the cushion or leaves liquid behind changes the volume.

- **Pre-wet the tip.** Fill and empty a new tip two or three times. The first fill of a dry tip and its air cushion takes up vapour and delivers low.
- **Immerse a few millimetres, vertically.** Too shallow draws air; too deep leaves a film on the outside of the tip that is then delivered. Tilting the pipette changes the hydrostatic pressure on the cushion.
- **Move the plunger smoothly and consistently.** Releasing it abruptly can splash liquid into the shaft and draws an inconsistent volume.
- **Dispense against the wall and touch off.** Press to the first stop, wait, press to the second stop to blow out, and draw the tip along the wall to collect the last drop.
- **Equilibrate.** Liquid, pipette and tips at room temperature give the volume the pipette was set for; a pipette warmed by the hand drifts.

**Reverse pipetting** draws to the second stop and dispenses only to the first, leaving the excess in the tip. It is preferable for viscous, foaming or volatile liquids and for very small volumes of protein solutions, where forward pipetting delivers inconsistently.

## Checking a pipette by weighing water

Water has a well-known density, so a balance can measure delivered volume. Deliver water into a tared vessel, record each mass m, and convert with

  V = m × Z,  Z = (1/(ρ_water − ρ_air)) × (1 − ρ_air/ρ_weights),

where ρ_water depends on temperature, ρ_air ≈ 0.0012 g/mL, and ρ_weights = 8.0 g/mL is the conventional density of the balance's reference weights. Z corrects both for water being slightly less dense than 1 g/mL and for air buoyancy. With masses in milligrams, Z is in µL/mg: 1.0029 at 20 °C, 1.0032 at 21.5 °C and 1.0040 at 25 °C. Water density in this course follows the formula of Tanaka and colleagues (2001), which gives 998.207 kg/m³ at 20 °C.

**Example.** Ten deliveries from a pipette set to 200 µL weigh, in mg: 198.6, 199.1, 198.9, 199.4, 198.7, 199.0, 198.8, 199.2, 198.5 and 199.0, at 21.5 °C. The mean mass is 198.92 mg, so V̄ = 198.92 × 1.0032 = 199.55 µL. The systematic error is (199.55 − 200)/200 × 100 = −0.224% and the random error is s/V̄ = 0.279/199.55 × 100 = 0.140%. Treating milligrams as microlitres would have reported −0.540%, more than double the real offset.

Whether the pipette passes depends on acceptance limits, which a laboratory takes from its SOP, the manufacturer or ISO 8655 for the pipette's size and volume. The [bench practice](#/bench/micropipette-gravimetric-verification) simulation uses practice limits of ±0.8% systematic and 0.3% random at 1000 µL. A pipette that fails either limit is taken out of use, then adjusted or serviced and checked again.

## First-principles derivation

Gravimetric pipette calibration translates an electronic balance reading $m$ into a true delivered volume $V$ by applying Archimedes' principle to both the dispensed water and the balance's internal reference weights.

### 1. Force-balance derivation of the ISO 8655 gravimetric $Z$-factor

An analytical balance is adjusted against stainless-steel reference weights of conventional density $\rho_c = 8.0\text{ g/mL}$ (equivalently $8000\text{ kg/m}^3$) immersed in laboratory air of density $\rho_a \approx 0.0012\text{ g/mL}$ ($1.2\text{ kg/m}^3$). When the balance display reads an apparent mass $m$, the net downward force exerted on the pan equals the weight minus the buoyant upthrust of a reference mass $m$ displacing air volume $m/\rho_c$:

$$
F_{\text{ref}} = m\,g - \rho_a\left(\frac{m}{\rho_c}\right)g = m\left(1 - \frac{\rho_a}{\rho_c}\right)g
$$

Now dispense a volume $V$ of pure water at temperature $T$ with density $\rho_w(T)$ into a tared vessel. Its true mass is $\rho_w(T)\,V$, and it displaces an identical volume $V$ of air, so its net downward force on the pan is

$$
F_{\text{water}} = \rho_w(T)\,V\,g - \rho_a\,V\,g = \left(\rho_w(T) - \rho_a\right)V\,g
$$

Equating $F_{\text{water}} = F_{\text{ref}}$ and cancelling gravitational acceleration $g$ gives the exact balance equilibrium condition:

$$
\left(\rho_w(T) - \rho_a\right)V = m\left(1 - \frac{\rho_a}{\rho_c}\right)
$$

Solving for $V$ defines the ISO 8655 gravimetric conversion factor $Z(T)$:

$$
V = m \cdot Z(T), \qquad Z(T) = \frac{1}{\rho_w(T) - \rho_a}\left(1 - \frac{\rho_a}{\rho_c}\right)
$$

Notice the two distinct physical corrections inside $Z(T)$: (1) water is less dense than $1.0000\text{ g/mL}$ at room temperature ($1/\rho_w(20\,^\circ\text{C}) \approx 1.00180\text{ }\mu\text{L/mg}$), and (2) water displaces much more air per gram than steel weights, adding another $+0.00105\text{ }\mu\text{L/mg}$ of net buoyancy correction so that $Z(20\,^\circ\text{C}) \approx 1.0029\text{ }\mu\text{L/mg}$.

### 2. Systematic trueness error versus random repeatability CV

From $n$ replicate gravimetric deliveries $V_1, \dots, V_n$ at nominal setting $V_0$, the sample mean $\bar{V}$ and sample standard deviation $s_V$ separate the two orthogonal error components:

$$
e_s = \frac{\bar{V} - V_0}{V_0}, \qquad s_V = \sqrt{\frac{1}{n - 1}\sum_{i=1}^{n}(V_i - \bar{V})^2}, \qquad \text{CV} = \frac{s_V}{\bar{V}}
$$

Because the standard error of the sample mean scales as $\text{SE}(\bar{V}) = s_V / \sqrt{n}$, increasing the number of replicates $n$ narrows the confidence interval around $\bar{V}$ and sharpens the estimate of $e_s$, yet it leaves the true systematic offset $e_s$ untouched. In a single delivery drawn randomly from a pipette with bias $e_s$ and relative repeatability $\text{CV}$, the root-mean-square total relative error is $\sqrt{e_s^2 + \text{CV}^2}$, which is why qualification checks enforce separate acceptance ceilings on $|e_s|$ and $\text{CV}$.

### 3. Thermal expansion sensitivity of $Z(T)$ and the air cushion

Differentiating $\ln Z(T)$ with respect to temperature $T$ (holding $\rho_a$ and $\rho_c$ nearly constant over a few kelvin) links $Z$-factor drift directly to water's volumetric thermal expansion coefficient $\alpha_w(T) = -\frac{1}{\rho_w}\frac{d\rho_w}{dT}$:

$$
\frac{1}{Z}\frac{dZ}{dT} = -\frac{1}{\rho_w - \rho_a}\frac{d\rho_w}{dT} \approx \alpha_w(T)
$$

Between $20\,^\circ\text{C}$ and $25\,^\circ\text{C}$, $\alpha_w$ rises from $0.021\%\text{ per }^\circ\text{C}$ to $0.026\%\text{ per }^\circ\text{C}$—meaning a $5\,^\circ\text{C}$ error in recording water temperature introduces roughly a $0.12\%$ systematic error in $Z$. A far larger thermal effect hits the **air cushion** inside an air-displacement pipette: treating the trapped air pocket of volume $V_{\text{air}}$ as an ideal gas at constant pressure gives

$$
\frac{\Delta V_{\text{air}}}{V_{\text{air}}} = \frac{\Delta T}{T} \approx \frac{\Delta T}{295\text{ K}} \approx 0.34\%\text{ per }^\circ\text{C}
$$

When a warm hand heats the pipette barrel by $3\,^\circ\text{C}$ relative to cold liquid, thermal expansion of the dead air cushion pushes out roughly $1\%$ extra volume (or shifts the aspiration stroke by several percent if $V_{\text{air}} > V_0$), far exceeding the water-density shift.

## Quantitative scaling and regime comparison

The table below shows how water density $\rho_w(T)$, gravimetric $Z(T)$ (at $\rho_a = 0.0012\text{ g/mL}$, $\rho_c = 8.0\text{ g/mL}$), thermal sensitivity, and relative low-end error scale across operating regimes:

| Operating condition | Water density $\rho_w$ (g/mL) | $Z(T)$ ($\mu\text{L/mg}$) | Thermal sensitivity $\frac{1}{Z}\frac{dZ}{dT}$ | Bias if treating $\text{mg}$ as $\mu\text{L}$ | Dominant error driver |
| --- | --- | --- | --- | --- | --- |
| Cool lab ($15.0\,^\circ\text{C}$) | $0.99910$ | $1.0020$ | $+0.015\%/\,^\circ\text{C}$ | $-0.20\%$ | Buoyancy ($\sim 0.11\%$) exceeds density deficit |
| Standard reference ($20.0\,^\circ\text{C}$) | $0.99821$ | $1.0029$ | $+0.021\%/\,^\circ\text{C}$ | $-0.29\%$ | Balanced density ($0.18\%$) and buoyancy ($0.11\%$) |
| Warm bench ($25.0\,^\circ\text{C}$) | $0.99705$ | $1.0040$ | $+0.026\%/\,^\circ\text{C}$ | $-0.40\%$ | Water expansion + accelerated evaporation |
| Hot room ($30.0\,^\circ\text{C}$) | $0.99565$ | $1.0054$ | $+0.030\%/\,^\circ\text{C}$ | $-0.54\%$ | Evaporation loss during micro-volume weighing |
| High altitude ($20.0\,^\circ\text{C}$, $\rho_a = 0.00095$) | $0.99821$ | $1.0026$ | $+0.021\%/\,^\circ\text{C}$ | $-0.26\%$ | Reduced air buoyancy lowers $Z$ by $0.022\%$ |

## Model breakdown and bench confounders

- **Evaporation drift at micro-volumes.** At $10\text{--}20\,\mu\text{L}$, losing $0.05\text{ mg}$ of water before balance stabilization mimics a $-0.25\%$ to $-0.50\%$ under-delivery; evaporation traps and timed blank corrections are required for small-volume checks.
- **Liquid density and hydrostatic head.** Air-displacement pipettes assume aqueous density ($\sim 1.0\text{ g/mL}$). Dense liquids (glycerol, chloroform) stretch the air cushion downward and under-deliver; positive-displacement pipettes avoid this by eliminating the air cushion.
- **Volatile solvent vapor pressure.** Acetone, methanol, and ethanol evaporate into the air cushion during aspiration, forcing droplets out of the tip; pre-wetting plus reverse or positive-displacement pipetting restores control.
- **Tip fit and worn O-rings.** A leaking collar or worn piston seal breaks air-cushion conservation, inflating $\text{CV}$ and causing erratic negative drift that no $Z(T)$ factor can correct.

## Common mistakes

- Pouring a solution out of a TC flask and treating the poured volume as exact.
- Averaging more replicates to fix an inaccurate pipette.
- Working at the bottom of a pipette's range when a smaller pipette is available.
- Skipping pre-wetting, or immersing too deep, then blaming the pipette.
- Converting milligrams to microlitres without the factor Z.

## Worked example

**Problem.** A check of a 1000 µL pipette at 25 °C gives a mean mass of 992.8 mg and a sample standard deviation of 2.10 mg over ten readings. Practice limits are ±0.8% systematic and 0.3% random. Does it pass?

**Step 1: volume.** V̄ = 992.8 × 1.0040 = 996.8 µL, and s_V = 2.10 × 1.0040 = 2.11 µL.

**Step 2: systematic error.** (996.8 − 1000)/1000 × 100 = −0.32%, within ±0.8%.

**Step 3: random error.** 2.11/996.8 × 100 = 0.21%, within 0.3%.

**Step 4: verdict.** The pipette passes at this volume. A full check repeats the test at other volumes in its range.

## Limits of this lesson

Evaporation during weighing, balance drift, and the exact requirements of ISO 8655 (which was not read for this course) are not covered. Acceptance limits shown are practice values for this course's simulation, not limits for any specific instrument. Technique effects are described qualitatively; their size depends on the pipette, tip and liquid.
