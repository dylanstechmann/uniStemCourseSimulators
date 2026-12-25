# Li-Ion & LFP Intercalation Mechanics, Specific Capacity & Open-Circuit Voltage Curves

## Learning aims

Unlike lead-acid or zinc-air cells that dissolve and re-plate bulk solid phases with large morphology changes, lithium-ion batteries store charge by reversibly inserting (intercalating) $\mathrm{Li}^+$ ions into open crystallographic sites inside host frameworks—most commonly layered graphitic carbon anodes ($\mathrm{Li}_x\mathrm{C}_6$) paired with layered transition-metal-oxide cathodes ($\mathrm{Li}_{1-y}\mathrm{Ni}_a\mathrm{Mn}_b\mathrm{Co}_c\mathrm{O}_2$, NMC) or olivine lithium iron phosphate ($\mathrm{Li}_{1-y}\mathrm{FePO}_4$, LFP). That host-guest thermodynamics controls cell voltage shape, gravimetric and volumetric energy density, state-of-charge (SOC) observability, and mechanical fracture resistance. This lesson derives theoretical Faradaic specific capacities, full-cell N/P electrode balancing and inactive-mass dilution, regular-solution thermodynamics of sloping versus flat two-phase open-circuit voltage (OCV) plateaus, and voltage-based SOC estimation sensitivity.

## Intercalation stoichiometry and theoretical specific capacity

During discharge of a graphite/LFP cell, lithium de-intercalates from the lithiated graphite anode and intercalates into delithiated iron phosphate while electrons flow through the external load:

$$
\mathrm{Li}_x\mathrm{C}_6 \rightarrow \mathrm{C}_6 + x\mathrm{Li}^+ + x\mathrm{e}^-, \qquad \mathrm{FePO}_4 + x\mathrm{Li}^+ + x\mathrm{e}^- \rightarrow \mathrm{Li}_x\mathrm{FePO}_4.
$$

Each mole of formula unit of molar mass $M$ ($\mathrm{g/mol}$) that reversibly accommodates $n$ moles of lithium transfers total Faradaic charge $n F$ coulombs. Converting coulombs to milliampere-hours using $1\ \mathrm{mA\cdot h} = 3.6\ \mathrm{C}$ gives the exact **theoretical gravimetric specific capacity** $Q_{\mathrm{th}}$ ($\mathrm{mA\cdot h/g}$):

$$
Q_{\mathrm{th}} = \frac{n F}{3.6\,M}.
$$

Evaluating this formula reveals the sharp capacity hierarchy of commercial hosts:
- **Graphite ($\mathrm{C}_6 \to \mathrm{LiC}_6$, $n = 1$, $M = 72.066\ \mathrm{g/mol}$):** $Q_{\mathrm{th}} = 96{,}485.33 / (3.6 \times 72.066) = 371.9\ \mathrm{mA\cdot h/g}$.
- **Lithium iron phosphate ($\mathrm{LiFePO_4}$, $n = 1$, $M = 157.756\ \mathrm{g/mol}$):** $Q_{\mathrm{th}} = 96{,}485.33 / (3.6 \times 157.756) = 169.9\ \mathrm{mA\cdot h/g}$ (practical $155\text{–}165\ \mathrm{mA\cdot h/g}$).
- **High-nickel NMC ($\mathrm{LiNi_{0.8}Mn_{0.1}Co_{0.1}O_2}$, $M \approx 97.3\ \mathrm{g/mol}$, theoretical $n = 1$ gives $275\ \mathrm{mA\cdot h/g}$, practical reversible $n \approx 0.72$ before structural oxygen release gives $\approx 195\text{–}205\ \mathrm{mA\cdot h/g}$).**

Notice why cathode specific capacity usually dominates total cell mass: because graphite holds more than twice the charge per gram of LFP, far more cathode mass than anode mass is packed into every cell.

## Derivation: N/P ratio, inactive-mass dilution, and regular-solution OCV plateaus

### 1. Full-cell capacity, N/P ratio, and inactive-mass dilution

To prevent metallic lithium from plating on the negative electrode during high-rate charging or local edge over-utilization, cell designers coat excess negative-electrode capacity relative to positive-electrode capacity, defining the **N/P ratio**:

$$
r_{\mathrm{NP}} = \frac{m_a Q_a}{m_c Q_c} > 1 \quad (\text{typically } 1.05\text{–}1.15),
$$

where $m_c, m_a$ are active cathode and anode masses and $Q_c, Q_a$ are their practical specific capacities. Because cell reversible charge is limited by the cathode ($Q_{\mathrm{cell}} = m_c Q_c$), substituting $m_a = r_{\mathrm{NP}} m_c Q_c / Q_a$ gives the combined active-electrode specific capacity:

$$
Q_{\mathrm{act}} = \frac{m_c Q_c}{m_c + m_a} = \frac{Q_c}{1 + r_{\mathrm{NP}} \dfrac{Q_c}{Q_a}}.
$$

Real cells also carry inactive mass—copper and aluminum current-collector foils, polymeric binder, conductive carbon black, porous separator, liquid electrolyte, tabs, and prismatic/cylindrical casing—leaving an active-material mass fraction $f_{\mathrm{act}} = (m_c + m_a) / m_{\mathrm{cell}}$ (typically $0.50\text{–}0.65$ in modern cells). Multiplying by average discharge voltage $\bar{V}_d$ gives the cell-level **gravimetric specific energy** $e_{\mathrm{cell}}$ ($\mathrm{W\cdot h/kg}$, numerically identical to $\mathrm{mA\cdot h/g} \times \mathrm{V}$):

$$
e_{\mathrm{cell}} = f_{\mathrm{act}} \, Q_{\mathrm{act}} \, \bar{V}_d = \frac{f_{\mathrm{act}} \, Q_c \, \bar{V}_d}{1 + r_{\mathrm{NP}} \dfrac{Q_c}{Q_a}}.
$$

This equation exposes a foundational rule of battery engineering: doubling anode specific capacity (for example, swapping $350\ \mathrm{mA\cdot h/g}$ graphite for $1000\ \mathrm{mA\cdot h/g}$ silicon-graphite) produces a much smaller cell-level energy boost than expected because the denominator $1 + r_{\mathrm{NP}} Q_c / Q_a$ is already dominated by the $1$ from the heavier cathode!

### 2. Solid-solution versus two-phase miscibility-gap OCV thermodynamics

The equilibrium open-circuit potential $E(x)$ of an intercalation host at lithium site fraction $x \in (0, 1)$ equals the negative chemical potential of intercalated lithium divided by $F$: $E(x) = -(\mu_{\mathrm{Li}}(x) - \mu_{\mathrm{Li}}^\circ) / F$. In the **regular-solution model**, the molar Gibbs free energy of mixing combines ideal configurational entropy with a pairwise Li–Li enthalpy interaction parameter $\Omega$ ($\mathrm{J/mol}$):

$$
g(x) = g^\circ(x) + R T \left[x \ln x + (1 - x)\ln(1 - x)\right] + \Omega\, x(1 - x).
$$

Differentiating $\mu_{\mathrm{Li}}(x) = \partial g / \partial x$ yields the regular-solution OCV curve:

$$
E(x) = E^\circ - \frac{R T}{F}\ln\!\left(\frac{x}{1 - x}\right) - \frac{\Omega}{F}(1 - 2x).
$$

Examine the curvature $\partial^2 g / \partial x^2 = \frac{RT}{x(1-x)} - 2\Omega$:
- When $\Omega < 2 R T$ (repulsive or weakly attractive Li–Li interactions, as in solid-solution **NMC**), $\partial^2 g / \partial x^2 > 0$ everywhere: the host stays single-phase and $E(x)$ slopes smoothly downward across the entire SOC range (typically $4.2\ \mathrm{V} \to 3.0\ \mathrm{V}$, average slope $|\mathrm{d}E/\mathrm{dSOC}| \approx 1.0\ \mathrm{V}$).
- When $\Omega > 2 R T$ (strong attractive Li–Li phase clustering, as in olivine **LFP**), $\partial^2 g / \partial x^2 < 0$ inside a central spinodal region! By the Gibbs phase rule and Maxwell common-tangent construction, the electrode splits into coexisting Li-poor ($\mathrm{FePO_4}$, $x_\alpha \approx 0.03$) and Li-rich ($\mathrm{LiFePO_4}$, $x_\beta \approx 0.97$) phases held at **constant chemical potential**, generating LFP's signature ultra-flat voltage plateau near $3.42\ \mathrm{V}$ vs. $\mathrm{Li/Li^+}$ (cell voltage $\approx 3.25\text{–}3.30\ \mathrm{V}$ against graphite)!

## SOC observability, voltage hysteresis, and mechanical stress

That flat LFP two-phase plateau delivers extraordinarily stable bus voltage for microgrid inverters, yet creates a subtle diagnostic headache for battery management systems (BMS). If an open-circuit lookup table estimates SOC from terminal voltage with measurement or hysteresis error $\Delta V_{\mathrm{err}}$, the resulting SOC estimation error scales inversely with the local OCV slope:

$$
\Delta \mathrm{SOC} \approx \frac{\Delta V_{\mathrm{err}}}{\left|\dfrac{\mathrm{d}E_{\mathrm{oc}}}{\mathrm{dSOC}}\right|}.
$$

Across the flat $20\text{–}80\%$ SOC plateau of LFP, $|\mathrm{d}E_{\mathrm{oc}}/\mathrm{dSOC}|$ can be as small as $0.040\ \mathrm{V}$ ($40\ \mathrm{mV}$ across a full $100\%$ swing), while path-dependent phase-nucleation **voltage hysteresis** between charge and discharge reaches $15\text{–}30\ \mathrm{mV}$ even at rest! Consequently, voltage-only SOC lookup fails badly in LFP packs unless paired with Coulomb counting plus periodic top-of-charge calibration at the steep voltage knee above $95\%$ SOC. Mechanically, anisotropic lattice expansion during phase transformation ($\sim 6.8\%$ volume change in LFP; $\sim 10\%$ in graphite; $> 280\%$ in pure silicon) generates diffusion-induced tensile stresses scaling with particle radius and C-rate, which is why modern LFP cathodes use carbon-coated nanoparticles ($50\text{–}200\ \mathrm{nm}$) to keep diffusion times short and suppress intergranular fracture.

## Fully worked example

Design a synthetic LFP/graphite cell energy-density budget and compare its SOC voltage sensitivity against a synthetic NMC/graphite cell.

1. **Theoretical gravimetric capacity of LFP:** With $n = 1$, $F = 96{,}485.33\ \mathrm{C/mol}$, and $M_{\mathrm{LiFePO_4}} = 157.756\ \mathrm{g/mol}$,
   $$
   Q_{\mathrm{th,LFP}} = \frac{1 \times 96{,}485.33}{3.6 \times 157.756} = 169.89\ \mathrm{mA\cdot h/g}.
   $$

2. **Active-electrode and cell-level specific energy:** Take practical capacities $Q_c = 160.0\ \mathrm{mA\cdot h/g}$ (LFP) and $Q_a = 350.0\ \mathrm{mA\cdot h/g}$ (graphite), N/P ratio $r_{\mathrm{NP}} = 1.10$, active mass fraction $f_{\mathrm{act}} = 0.55$ (inactive overhead $45\%$), and nominal discharge voltage $\bar{V}_d = 3.25\ \mathrm{V}$. First compute combined active capacity:
   $$
   Q_{\mathrm{act}} = \frac{160.0}{1 + 1.10 \times \dfrac{160.0}{350.0}} = \frac{160.0}{1 + 0.50286} = 106.46\ \mathrm{mA\cdot h/g}.
   $$
   Multiplying by $f_{\mathrm{act}} = 0.55$ yields cell-level specific capacity $58.55\ \mathrm{mA\cdot h/g}$ and cell-level gravimetric specific energy:
   $$
   e_{\mathrm{cell}} = 58.55\ \mathrm{mA\cdot h/g} \times 3.25\ \mathrm{V} = 190.3\ \mathrm{W\cdot h/kg}.
   $$
   Note how the cathode alone carries $160 \times 3.25 = 520\ \mathrm{W\cdot h/kg}$, yet anode mass, N/P excess, and $45\%$ inactive components dilute practical cell energy down to $190.3\ \mathrm{W\cdot h/kg}$ (and pack-level structural enclosures, busbars, and thermal plates dilute stationary packs further to $\sim 130\text{–}155\ \mathrm{W\cdot h/kg}$).

3. **SOC-estimation error sensitivity comparison:** Suppose a synthetic BMS voltage channel has a combined measurement-plus-hysteresis uncertainty $\Delta V_{\mathrm{err}} = 5.0\ \mathrm{mV} = 0.0050\ \mathrm{V}$.
   - On the flat LFP plateau ($|\mathrm{d}E/\mathrm{dSOC}| = 0.040\ \mathrm{V}$): $\Delta\mathrm{SOC}_{\mathrm{LFP}} = 0.0050 / 0.040 = 0.125 = 12.5\%$ SOC uncertainty!
   - On a sloping NMC curve ($|\mathrm{d}E/\mathrm{dSOC}| = 1.00\ \mathrm{V}$): $\Delta\mathrm{SOC}_{\mathrm{NMC}} = 0.0050 / 1.00 = 0.0050 = 0.50\%$ SOC uncertainty—$25\times$ tighter voltage observability!

4. **Miscibility-gap threshold check at $298.15\ \mathrm{K}$:** The critical regular-solution interaction energy is $\Omega_{\mathrm{crit}} = 2 R T = 2(8.31446)(298.15) = 4957.9\ \mathrm{J/mol} = 4.96\ \mathrm{kJ/mol}$. Because LFP exhibits an effective interaction energy well above $10\ \mathrm{kJ/mol}$, two-phase separation persists cleanly across all normal operating temperatures.

## Regimes and model breakdown

The single-parameter regular-solution equation captures qualitative solid-solution versus two-phase voltage behavior, yet real intercalation electrodes exhibit multi-stage phase transitions (graphite displays distinct staging plateaus $\mathrm{C}_6 \to \mathrm{LiC}_{24} \to \mathrm{LiC}_{12} \to \mathrm{LiC}_6$), coherent elastic-strain energy penalties that narrow miscibility gaps in nanoscale LFP particles, and rate-dependent non-equilibrium solid-solution pathways during rapid charging. Similarly, our lumped N/P balance assumes uniform areal loading across the entire electrode sheet; coating-thickness streaks or overhang misalignment can drive local N/P below $1.0$ even when the average N/P exceeds $1.10$, triggering localized lithium plating during cold charging. All cell chemistry budgets and parameters in this lesson are original synthetic teaching illustrations and do not specify real electrode manufacturing recipes or UL/UN cell safety qualifications.
