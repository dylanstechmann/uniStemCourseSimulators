# Infiltration, Stack Effect, Wind Pressure & Blower-Door Leakage Models

## Learning aims

Conduction and solar gain describe energy crossing solid materials and glass, yet unconditioned outdoor air also leaks directly through cracks around window sashes, utility penetrations, roof-wall joints, and leaky dampers. In cold climates or humidified cleanrooms, uncontrolled **air infiltration** frequently rivals or exceeds opaque wall conduction while carrying unfiltered outdoor dust and moisture directly into controlled spaces. This module derives the power-law blower-door leakage equation, connects depressurization tests ($Q_{50}$ and $ACH_{50}$) to effective leakage area ($\mathrm{ELA}$), derives buoyancy-driven **stack pressure** and aerodynamic **wind pressure**, combines both driving forces in quadrature, and quantifies the resulting sensible infiltration heating and cooling loads.

## Physical mechanisms driving uncontrolled air exchange

Air enters and exits a building envelope only when a static pressure difference $\Delta P = P_{\mathrm{in}} - P_{\mathrm{out}}$ acts across leakage pathways. Three physical drivers create $\Delta P$:

1. **Thermal buoyancy (the stack effect):** In winter, indoor air at absolute temperature $T_i$ ($\mathrm{K}$) is warmer and therefore less dense ($\rho_i < \rho_o$) than cold outdoor air at $T_o$ ($\mathrm{K}$). Hydrostatic pressure decreases more slowly with elevation inside the warm building than outside it. Below the **neutral pressure level** (NPL, elevation $z_{\mathrm{NPL}}$ where $P_{\mathrm{in}} = P_{\mathrm{out}}$), outdoor pressure exceeds indoor pressure so cold air infiltrates inward through lower cracks; above the NPL, warm indoor air exfiltrates outward through upper roof and soffit cracks. In summer ($T_i < T_o$), the reverse stack effect draws hot humid outdoor air down through upper shafts and pushes cooled air out lower doors.

2. **Aerodynamic wind pressure:** Wind at speed $v_w$ ($\mathrm{m/s}$) decelerating against a windward facade creates positive stagnation pressure, while flow separation along leeward walls and roofs generates suction.

3. **Mechanical imbalance:** Exhaust fans, fume hoods, and unbalanced HVAC supply/return flows shift the entire indoor pressure baseline uniformly up or down—an effect exploited deliberately in cleanroom pressure cascades (Module 10) and quantified during diagnostic blower-door testing.

## Derivation: blower-door power law, ELA, stack/wind pressure, and infiltration load

### 1. Power-law envelope leakage and $ACH_{50}$

Flow through a single sharp-edged aperture obeys the turbulent orifice relation $Q \propto (\Delta P)^{0.5}$, whereas creeping viscous flow through narrow deep cracks obeys Poiseuille's linear law $Q \propto (\Delta P)^{1.0}$. Real buildings contain a mixture of wide gaps and tight cracks, so whole-envelope volumetric leakage $Q(\Delta P)$ ($\mathrm{m^3/s}$) is modeled empirically by the **blower-door power law**:

$$
Q(\Delta P) = C \, (\Delta P)^n,
$$

where $C$ ($\mathrm{m^3/(s\cdot Pa^n)}$) is the flow coefficient and $n \in [0.5, 1.0]$ is the pressure exponent (typically $n \approx 0.65$ for multi-crack buildings). Diagnostic tests depressurize or pressurize the enclosure across multiple pressures (for example, $15\text{ to }60\ \mathrm{Pa}$) and report the normalized airtightness metric at the standard reference pressure $\Delta P = 50\ \mathrm{Pa}$:

$$
ACH_{50} = \frac{3600 \, Q_{50}}{V},
$$

where $Q_{50} = Q(50\ \mathrm{Pa})$ is in $\mathrm{m^3/s}$ and $V$ is the conditioned interior air volume in $\mathrm{m^3}$. Tight high-performance enclosures target $ACH_{50} \le 0.6\text{ to }1.5\ \mathrm{h^{-1}}$, whereas leaky legacy buildings often exceed $5\text{ to }10\ \mathrm{h^{-1}}$.

To express total crack size as an equivalent single opening area, the **Effective Leakage Area** ($\mathrm{ELA}$) equates the power-law leakage at a low natural-infiltration reference pressure $\Delta P_{\mathrm{ref}}$ (commonly $\Delta P_4 = 4.0\ \mathrm{Pa}$) to orifice flow with discharge coefficient $C_d$:

$$
Q(\Delta P_{\mathrm{ref}}) = C_d \, \mathrm{ELA} \, \sqrt{\frac{2\,\Delta P_{\mathrm{ref}}}{\rho}} \implies \mathrm{ELA} = \frac{Q(\Delta P_{\mathrm{ref}})}{C_d} \sqrt{\frac{\rho}{2\,\Delta P_{\mathrm{ref}}}}.
$$

Notice carefully which discharge-coefficient convention is specified: the classic Lawrence Berkeley Laboratory (LBL) convention sets $C_d = 1.0$ at $\Delta P_4 = 4.0\ \mathrm{Pa}$, whereas sharp-edged orifice modeling uses $C_d = 0.61$ (yielding an equivalent physical crack area $1/0.61 = 1.64\times$ larger for the same $Q_4$). Always declare both $\Delta P_{\mathrm{ref}}$ and $C_d$ explicitly!

### 2. Hydrostatic stack pressure derivation

Integrate vertical hydrostatic equilibrium $dP/dz = -\rho g$ from the neutral pressure level $z_{\mathrm{NPL}}$ to an opening at vertical distance $H = |z - z_{\mathrm{NPL}}|$ for both indoor ($\rho_i$) and outdoor ($\rho_o$) air columns:

$$
\Delta P_{\mathrm{stack}} = \left|(P_{\mathrm{in}} - P_{\mathrm{out}})\right| = (\rho_o - \rho_i) g H.
$$

Applying the ideal-gas law at constant ambient pressure ($\rho T = \text{const} \implies \rho_i / \rho_o = T_o / T_i$ with absolute temperatures in Kelvin!) eliminates $\rho_i$:

$$
\Delta P_{\mathrm{stack}} = \rho_o g H \left(1 - \frac{T_o}{T_i}\right) = \rho_o g H \frac{T_i - T_o}{T_i}.
$$

Across the full height $H_{\mathrm{bldg}}$ of a tall laboratory building with balanced leakage ($z_{\mathrm{NPL}} = H_{\mathrm{bldg}}/2$), the maximum stack pressure acting across ground-floor doors or top-floor roof joints uses $H = H_{\mathrm{bldg}}/2$. For a $20\ \mathrm{m}$ tall building ($H = 10\ \mathrm{m}$) on a $-10\ ^\circ\mathrm{C}$ ($263.15\ \mathrm{K}$) winter day with $T_i = 20\ ^\circ\mathrm{C}$ ($293.15\ \mathrm{K}$) and $\rho_o = 1.34\ \mathrm{kg/m^3}$, stack pressure reaches $\Delta P_{\mathrm{stack}} = 1.34(9.81)(10)(30/293.15) = 13.45\ \mathrm{Pa}$—comparable to an entire cleanroom pressure-cascade step!

### 3. Wind pressure, quadrature combination, and sensible infiltration load

Wind blowing at local facade-height speed $v_w$ induces surface pressure difference

$$
\Delta P_{\mathrm{wind}} = \frac{1}{2} \rho_o \, \Delta C_p \, v_w^2,
$$

where $\Delta C_p = C_{p,\mathrm{windward}} - C_{p,\mathrm{leeward}}$ is the dimensionless pressure-coefficient difference (commonly $\Delta C_p \approx 0.6\text{ to }1.0$ across a standalone building). Because stack and wind pressures act across overlapping cracks with nonlinear exponents, the Sherman-Grimsrud (LBL) quadrature model combines independent stack flow $Q_{\mathrm{stack}}$ and wind flow $Q_{\mathrm{wind}}$ via root-sum-of-squares rather than linear addition:

$$
Q_{\mathrm{inf}} = \sqrt{Q_{\mathrm{stack}}^2 + Q_{\mathrm{wind}}^2}.
$$

Finally, every cubic meter per second of cold outdoor air infiltrating at $T_o$ must be heated to $T_i$, imposing the steady sensible infiltration heat load

$$
\dot{Q}_{\mathrm{inf,sens}} = \rho_o \, c_{p,a} \, Q_{\mathrm{inf}} \, (T_i - T_o),
$$

where $c_{p,a} = 1006\ \mathrm{J/(kg\cdot K)}$. In humid summer conditions, infiltrating outdoor air also brings a substantial latent moisture load $\dot{Q}_{\mathrm{inf,lat}} = \rho_o Q_{\mathrm{inf}} h_{fg} (W_o - W_i)$ analyzed in Modules 4 and 5.

## Fully worked example

Consider a synthetic single-story laboratory wing of conditioned volume $V = 400\ \mathrm{m^3}$ characterized by the blower-door leakage sweep (`B1`–`B6` in the virtual lab) with flow coefficient $C = 0.040\ \mathrm{m^3/(s\cdot Pa^{0.65})}$, exponent $n = 0.65$, and reference density $\rho = 1.20\ \mathrm{kg/m^3}$.

1. **Standard $50\ \mathrm{Pa}$ leakage and $ACH_{50}$:**
   $$
   Q_{50} = 0.040 \times 50^{0.65} = 0.040 \times 12.715 = 0.5086\ \mathrm{m^3/s},
   $$
   $$
   ACH_{50} = \frac{3600 \times 0.5086}{400} = 4.577\ \mathrm{h^{-1}}.
   $$

2. **Effective Leakage Area at $\Delta P_4 = 4.0\ \mathrm{Pa}$ ($C_d = 1.0$, LBL convention):**
   First extrapolate power-law flow to $4.0\ \mathrm{Pa}$: $Q_4 = 0.040 \times 4.0^{0.65} = 0.040 \times 2.4623 = 0.09849\ \mathrm{m^3/s}$. Then
   $$
   \mathrm{ELA} = \frac{0.09849}{1.0} \sqrt{\frac{1.20}{2(4.0)}} = 0.09849 \times 0.38730 = 0.03815\ \mathrm{m^2} = 381.5\ \mathrm{cm^2}.
   $$
   An envelope with $ACH_{50} = 4.58\ \mathrm{h^{-1}}$ behaves like a single open $19.5\ \mathrm{cm} \times 19.5\ \mathrm{cm}$ hole permanently punched through the exterior wall!

3. **Stack pressure across a $H = 4.0\ \mathrm{m}$ vertical separation** at $T_i = 21.0\ ^\circ\mathrm{C}$ ($294.15\ \mathrm{K}$), $T_o = -4.0\ ^\circ\mathrm{C}$ ($269.15\ \mathrm{K}$), $\rho_o = 1.31\ \mathrm{kg/m^3}$:
   $$
   \Delta P_{\mathrm{stack}} = 1.31 \times 9.81 \times 4.0 \times \frac{25.0}{294.15} = 4.370\ \mathrm{Pa}.
   $$
   Combined with wind pressure from $v_w = 5.0\ \mathrm{m/s}$ and $\Delta C_p = 0.60$, $\Delta P_{\mathrm{wind}} = 0.5(1.31)(0.60)(25.0) = 9.825\ \mathrm{Pa}$. If independent infiltration components evaluate to $Q_{\mathrm{stack}} = 0.045\ \mathrm{m^3/s}$ and $Q_{\mathrm{wind}} = 0.060\ \mathrm{m^3/s}$, quadrature combination gives
   $$
   Q_{\mathrm{inf}} = \sqrt{0.045^2 + 0.060^2} = 0.0750\ \mathrm{m^3/s} \quad (0.675\ \mathrm{h^{-1}}).
   $$

4. **Sensible infiltration heating load at $\Delta T = 25.0\ \mathrm{K}$:**
   $$
   \dot{Q}_{\mathrm{inf,sens}} = 1.31 \times 1006 \times 0.0750 \times 25.0 = 2471\ \mathrm{W} = 2.471\ \mathrm{kW}.
   $$
   Compare this against Module 1's $120\ \mathrm{m^2}$ insulated wall conduction ($983\ \mathrm{W}$): uncontrolled air leakage adds $2.5\times$ more heating load than the entire opaque wall! Air-sealing the envelope by a factor of $3$ (cutting $ACH_{50}$ to $1.5\ \mathrm{h^{-1}}$) saves $1.65\ \mathrm{kW}$ of peak heating while dramatically reducing outdoor particle and moisture intrusion.

## Regimes, failure modes, and commissioning limits

Single-zone power-law models fail whenever: (i) **pressure-sensitive dampers or seals pop open** at elevated test pressures (violating constant $C$ and $n$, as explored in Virtual Lab row `B5`); (ii) **extrapolating from a single $50\ \mathrm{Pa}$ test down to $4\ \mathrm{Pa}$** without measuring $n$, since uncertainty in $n$ produces over a $2\times$ error in natural infiltration rate (analyzed in Module 17); (iii) **wind gusts during testing** add zero-offset noise to manometer readings; and (iv) **internal stairwell or shaft partitions** create multi-zone resistance networks rather than one well-mixed volume. All blower-door numbers here are synthetic educational examples and do not represent ASTM E779/ISO 9972 commissioning certifications or PE envelope testing reports.
