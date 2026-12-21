# Balances and weighing

A balance display shows more digits than it can be trusted to. This lesson explains readability, repeatability and minimum weight, the routine checks that tell you a balance is working, the habits that keep a weighing honest, and why air buoyancy matters at the level of precision analytical work needs.

## Learning objectives

By the end of this lesson, you should be able to:

1. Distinguish readability from repeatability, and compute a minimum weight from a balance's repeatability and a required tolerance.
2. Describe the set-up and routine checks of an analytical balance, and judge a check-weight reading against an acceptance limit.
3. Weigh by difference, and explain when it is better than taring a weighing boat.
4. Identify the effects of temperature, draughts, static and air buoyancy on a weighing, and correct a mass for buoyancy.

## Readability, repeatability and minimum weight

**Readability** (d) is the smallest step the display shows: 0.1 mg on a typical analytical balance, 0.01 g on a top-loading balance. **Repeatability** (s) is the standard deviation of repeated weighings of the same object, measured on that balance where it stands. It is usually larger than the readability and depends on the room as much as the instrument.

The relative uncertainty of a weighing falls as the mass rises, because s stays roughly constant. The **minimum weight** is the smallest mass for which that uncertainty meets the required tolerance. Using a coverage factor of 2:

  m_min = 2s / tolerance.

With s = 0.08 mg and a required tolerance of 0.10%, m_min = 2 × 0.08/0.0010 = 160 mg. For a looser tolerance of 1%, m_min = 16 mg. Weighing 0.2 mg on that balance, as the [solution-preparation lesson](01-concentration-and-solution-preparation.md) warns against, would carry a relative uncertainty of about 2 × 0.08/0.2 = 80%. Below the minimum weight, make a more concentrated stock or use a more sensitive balance.

## Setting up and checking a balance

- **Level.** Centre the bubble with the adjustable feet. An unlevel balance reads differently depending on where the load sits.
- **Warm up.** Leave the balance powered; electronic balances drift for some time after being switched on.
- **Close the draught shield** and keep the balance away from doors, vents and foot traffic.
- **Adjust or calibrate** with the internal or an external reference weight as the laboratory's procedure requires.
- **Check with a check weight** before use. A laboratory sets the acceptance limit. If a 100 g check weight must read within ±0.5 mg and reads 100.0003 g, the deviation of 0.3 mg is acceptable; a reading of 99.9992 g (−0.8 mg) is not, and the balance needs adjustment before use.
- **Record** the check in the balance log, with the weight's identity and its calibration status.

## Weighing habits

- **Tare** the empty container, add the sample, and read once the stability indicator settles.
- **Weigh by difference** for hygroscopic, volatile or static-prone solids, or whenever material may stick to a boat. Weigh the capped vial with the solid, transfer some solid to the receiving vessel, and weigh the vial again: 12.3456 g − 12.1123 g = 0.2333 g transferred. The mass is what left the vial, so anything left in a boat does not matter.
- **Equilibrate temperature.** A warm object sets up a convection current that pushes up on the pan, so it reads light; a cold one reads heavy and gathers condensation. Let objects from an oven or refrigerator come to room temperature in a desiccator or closed container.
- **Control static.** Dry plastic and powders can carry charge that pulls on the pan, giving drifting readings. Antistatic devices, metal or glass containers and grounding help.
- **Handle with care.** Use tongs or gloves for check weights and small vessels, since fingerprints add mass, and clean spills at once.

## Air buoyancy

A balance compares the downward force of the sample with that of its reference weights, both reduced by the buoyancy of the air they displace. If the sample is much less dense than the reference weights (8.0 g/cm³), it displaces more air and reads slightly light. The true mass is

  m_true ≈ m_reading × (1 − ρ_air/ρ_weights)/(1 − ρ_air/ρ_sample),

with ρ_air ≈ 0.0012 g/cm³. For water (ρ ≈ 1.00 g/cm³) the correction is about +0.105%: a reading of 1.0000 g corresponds to a true mass of about 1.0011 g. The correction is negligible for most solution preparation but not for calibrating volumes, which is why the factor Z in the [pipette lesson](03-measuring-volume-and-checking-pipettes.md) includes it.

## First-principles derivation

Analytical weighing converts a force balance in air into a true mass estimate while bounding random noise from electronic drift, airflow, and the two-reading difference protocol.

### 1. Differential air-buoyancy force balance

An analytical balance compares the net gravitational-minus-buoyant force of a sample of true mass $m_{\text{true}}$ and density $\rho_s$ against the force produced by its stainless-steel calibration weights of conventional density $\rho_c = 8.0\text{ g/cm}^3$ in air of density $\rho_a \approx 0.0012\text{ g/cm}^3$. At the balance reading (apparent mass) $m_{\text{app}}$, the two net downward forces are equal:

$$
m_{\text{true}}\left(1 - \frac{\rho_a}{\rho_s}\right)g = m_{\text{app}}\left(1 - \frac{\rho_a}{\rho_c}\right)g
$$

Cancelling $g$ and solving for $m_{\text{true}}$ yields the exact air-buoyancy correction:

$$
m_{\text{true}} = m_{\text{app}}\,\frac{1 - \rho_a / \rho_c}{1 - \rho_a / \rho_s}
$$

Because $\rho_a / \rho_s \ll 1$ for condensed solids and liquids, expanding $(1 - \rho_a / \rho_s)^{-1} \approx 1 + \rho_a / \rho_s$ yields a clean first-order expression for the fractional buoyancy error:

$$
\frac{m_{\text{true}} - m_{\text{app}}}{m_{\text{app}}} \approx \rho_a\left(\frac{1}{\rho_s} - \frac{1}{\rho_c}\right)
$$

This shows immediately why the error vanishes when $\rho_s = \rho_c = 8.0\text{ g/cm}^3$ (steel weights), grows positive (sample reads light) whenever $\rho_s < \rho_c$ (e.g., $+0.105\%$ for water at $\rho_s = 0.998\text{ g/cm}^3$ and $+0.137\%$ for ethanol at $\rho_s = 0.789\text{ g/cm}^3$), and turns negative (sample reads heavy) for ultra-dense metals such as gold or platinum ($\rho_s > 8.0\text{ g/cm}^3$).

### 2. USP-style minimum-weight derivation

Repeated weighings of a stable test load on an analytical balance exhibit an approximately mass-independent repeatability standard deviation $s_{\text{rep}}$ near the low end of the range. To keep the expanded relative weighing uncertainty $U_{\text{rel}}(m) = k\,s_{\text{rep}} / m$ at or below a target tolerance $U_{\text{req}}$ (with coverage factor $k = 2$, corresponding to roughly $95\%$ confidence for normally distributed fluctuations):

$$
\frac{k\,s_{\text{rep}}}{m} \le U_{\text{req}} \implies m_{\min} = \frac{k\,s_{\text{rep}}}{U_{\text{req}}}
$$

Metrological and pharmacopoeial guidelines also guard against an artificially tiny empirical $s_{\text{rep}}$ (for instance, ten identical display readings on a quiet morning): rounding to display increment $d$ introduces an irreducible quantization standard deviation $d / \sqrt{12} \approx 0.289\,d$, and combining zero-point and loaded rounding gives $\sqrt{2}\,d/\sqrt{12} \approx 0.408\,d$. Imposing the rounding floor $s_{\text{eff}} = \max(s_{\text{rep}},\, 0.41\,d)$ prevents $m_{\min}$ from collapsing below $2 \times 0.41\,d / U_{\text{req}} = 0.82\,d / U_{\text{req}}$ (for $d = 0.1\text{ mg}$ and $U_{\text{req}} = 0.10\%$, no analytical balance can justify $m_{\min} < 82\text{ mg}$ regardless of how steady a single trial looks).

### 3. Tare-difference quadrature variance

When weighing by difference, the transferred sample mass is the difference between two independent readings of the capped vial—before transfer ($m_{\text{gross}}$) and after transfer ($m_{\text{tare}}$):

$$
m_{\text{net}} = m_{\text{gross}} - m_{\text{tare}}
$$

If each individual reading carries independent random repeatability variance $\sigma^2$, the variance of the difference is the *sum* of the two variances:

$$
\text{Var}(m_{\text{net}}) = \text{Var}(m_{\text{gross}}) + \text{Var}(m_{\text{tare}}) = \sigma^2 + \sigma^2 = 2\sigma^2 \implies \sigma_{\text{net}} = \sqrt{2}\,\sigma \approx 1.414\,\sigma
$$

Substituting $\sigma_{\text{net}}$ into the minimum-weight criterion gives $m_{\min,\text{diff}} = k\sqrt{2}\,\sigma / U_{\text{req}}$—raising the minimum transferable mass by $41.4\%$ relative to a single-reading $\sigma$ whenever $\sigma$ represents single-weighing scatter (whereas if $s_{\text{rep}}$ was already measured from repeated tare-then-load cycles, the factor of $\sqrt{2}$ is already embedded in $s_{\text{rep}}$). Equally important, any *constant* zero offset $b_0$ cancels identically in $m_{\text{gross}} - m_{\text{tare}}$, which is why weighing by difference eliminates constant container bias while modestly increasing random scatter.

## Quantitative scaling and regime comparison

The table below compares air-buoyancy corrections (at $\rho_a = 0.0012\text{ g/cm}^3$, $\rho_c = 8.0\text{ g/cm}^3$) and minimum-weight scaling across common laboratory substances and balance classes:

| Material / balance regime | Sample density $\rho_s$ ($\text{g/cm}^3$) | Buoyancy correction $(m_{\text{true}}-m_{\text{app}})/m_{\text{app}}$ | Mass error per $1.0000\text{ g}$ | Practical impact at the bench |
| --- | --- | --- | --- | --- |
| Ethanol (organic solvent) | $0.789$ | $+0.137\%$ | $+1.37\text{ mg}$ | Significant in gravimetric density or calibration |
| Pure water ($20\,^\circ\text{C}$) | $0.998$ | $+0.105\%$ | $+1.05\text{ mg}$ | Must be included via $Z(T)$ in pipette verification |
| Crystalline sucrose | $1.59$ | $+0.060\%$ | $+0.60\text{ mg}$ | Minor for routine media; matters for primary standards |
| Sodium chloride ($\text{NaCl}$) | $2.16$ | $+0.041\%$ | $+0.41\text{ mg}$ | Below $0.1\%$ solution-prep tolerance |
| Stainless-steel check weight | $8.00$ | $0.000\%$ | $0.00\text{ mg}$ | Reference baseline for conventional mass calibration |

## Model breakdown and bench confounders

- **Convection currents from non-equilibrated vessels.** A flask warmer than room air by only $2\text{--}5\,^\circ\text{C}$ creates an upward thermal plume that lifts the pan and generates a steady negative drift of several milligrams, violating static equilibrium. Cold vessels create downward air currents and condense atmospheric moisture on the glass, producing a positive mass drift.
- **Electrostatic forces on dry powders and plastics.** Friction during scooping or wiping can charge polypropylene boats or glass vials to several kilovolts; the induced image charge on the metal weighing pan exerts a vertical Coulomb force indistinguishable from mass, causing slow wandering or jumping readings of $1\text{--}10\text{ mg}$. Grounding, metal pans/boats, or ionizing bars dissipate the charge.
- **Corner-load (eccentricity) and magnetic coupling.** Placing a vessel off-centre on an unlevelled pan introduces lever-arm torque bias, while magnetic stir bars left inside beakers interact with the balance's electromagnetic force-restoration coil and produce large nonlinear offsets.
- **Dynamic mass drift from moisture or evaporation.** Hygroscopic solids ($\text{NaOH}$, $\text{CaCl}_2$, $\text{MgCl}_2$) absorb water continuously from open air, while volatile liquids lose mass continuously; even an exact balance with low $s_{\text{rep}}$ cannot stabilize unless the sample is capped and weighed by difference.

## Common mistakes

- Treating the readability as the uncertainty.
- Weighing below the minimum weight and trusting the display.
- Weighing a warm beaker straight from the oven.
- Skipping the daily check because the balance "looked fine yesterday".
- Weighing a hygroscopic solid slowly on an open boat, so it gains water while you watch.

## Worked example

**Problem.** A balance's repeatability, measured with ten weighings, is s = 0.12 mg. You must weigh about 25 mg of a reference standard with a tolerance of 0.5%. Is the balance suitable, and what would you do if not?

**Step 1: minimum weight.** m_min = 2 × 0.12/0.005 = 48 mg.

**Step 2: compare.** 25 mg is below 48 mg, so the uncertainty of a single weighing would be about 2 × 0.12/25 = 0.96%, nearly twice the tolerance.

**Step 3: options.** Weigh at least 48 mg (for example 50 mg) and dissolve it in twice the volume, so the concentration is unchanged, or use a balance with better repeatability.

## Limits of this lesson

The minimum-weight formula is a simplified form of the approach used in pharmaceutical and metrology practice, with a coverage factor of 2 and repeatability as the only uncertainty; formal standards also consider other contributions. Acceptance limits here are examples, not requirements for any balance. Balance calibration by an accredited provider and the traceability of reference weights are described, not taught.
