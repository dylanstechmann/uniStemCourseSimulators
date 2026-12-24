# Cumulative Synthesis: Coupled Envelope-Psychrometric-Filtration-Cascade Environmental Balance

## Learning aims

Environmental control systems inside real buildings and research cleanrooms form tightly coupled thermal, aerodynamic, psychrometric, and aerosol feedback loops. Turning a single control knob—such as raising cleanroom air-change rate $\mathrm{ACH}$ to accelerate particle purge, tightening wall insulation without adding heat recovery, or boosting positive room pressurization—propagates nonlinearly across five other subsystems at once, often creating severe unintended cooling or fan-power penalties. This cumulative synthesis links every transport equation of the course into one end-to-end cleanroom energy-and-cleanliness balance, derives exact coupled sensitivity exponents and the fundamental **cleanliness-versus-fan-power Pareto trade-off**, audits a full quantitative perturbation on rehearsal cleanroom `R_LAB_1`, and delineates clearly what coupled algebraic modeling can and cannot validate.

## One coupled physical chain from outdoor climate to cleanroom workbench

Consider a modular pressurized cleanroom of volume $V$, floor area $A_{\mathrm{floor}}$, exterior envelope area $A_{\mathrm{env}}$, effective transmittance $U_{\mathrm{eff}}$, air-change rate $\mathrm{ACH}$, HEPA efficiency $\eta_{\mathrm{eff}}$, outdoor make-up airflow $Q_{\mathrm{OA}}$, ERV enthalpy effectiveness $\varepsilon_h$, and crack leakage area $A_{\mathrm{crack}}$:

1. **Envelope transmission & infiltration boundary:**
   $$
   \dot{Q}_{\mathrm{env}} = \left(U_{\mathrm{wall}} A_{\mathrm{env}} + \sum \Psi_k L_k\right)\Delta T + \mathrm{SHGC}\,A_g I_{\mathrm{inc}} F_{\mathrm{shade}}.
   $$
2. **Ventilation psychrometric conditioning & ERV recovery:**
   $$
   \dot{Q}_{\mathrm{MUA}} = \rho\,Q_{\mathrm{OA}}\,(1 - \varepsilon_h)\,\Delta h_{\mathrm{OA}}, \qquad Q_{\mathrm{OA}} \ge \Delta Q_{\mathrm{offset}} + Q_{\mathrm{exh,hoods}}.
   $$
   Look at the structural coupling hidden inside that inequality: outdoor make-up airflow $Q_{\mathrm{OA}}$ cannot be chosen below the sum of exhaust hoods plus positive-pressure crack offset $\Delta Q_{\mathrm{offset}}$! Sealing partition cracks ($A_{\mathrm{crack}}$) reduces $\Delta Q_{\mathrm{offset}}$ at fixed $\Delta P_{\mathrm{room}}$, which *directly reduces* required outdoor make-up air and cooling/dehumidification energy!
3. **Recirculating aerodynamics, fan affinity, and airstream re-heating:**
   $$
   Q_{\mathrm{sup}} = \frac{\mathrm{ACH}\,V}{3600}, \qquad \Delta P_{\mathrm{sys}} = K_{\mathrm{sys}}\,Q_{\mathrm{sup}}^2, \qquad P_{\mathrm{fan}} = \frac{Q_{\mathrm{sup}}\,\Delta P_{\mathrm{sys}}}{\eta_{\mathrm{fan}}} = \frac{K_{\mathrm{sys}}\,Q_{\mathrm{sup}}^3}{\eta_{\mathrm{fan}}}.
   $$
   Every watt of $P_{\mathrm{fan}}$ enters the recirculated airstream as sensible heat that the cooling coil must extract—so the total chiller electrical draw induced by fan power is NOT merely $P_{\mathrm{fan}}$, it is $P_{\mathrm{fan}}\left(1 + \frac{1}{\mathrm{COP}}\right)$! At $\mathrm{COP} = 4.0$, every $1.0\ \mathrm{kW}$ of unnecessary duct pressure drop actually costs $1.25\ \mathrm{kW}$ of site electricity!
4. **Cleanroom particle dilution and recovery dynamics:**
   $$
   C_{\mathrm{ss}} = \frac{G}{Q_{\mathrm{sup}}\,\eta_{\mathrm{eff}}}, \qquad t_{1/2} = \frac{60\,\ln 2}{K_{\mathrm{mix}}\,\mathrm{ACH}\,\eta_{\mathrm{eff}}}.
   $$
5. **Differential pressure cascade stability:**
   $$
   \Delta P_{\mathrm{room}} = \frac{1}{2}\rho\left(\frac{\Delta Q_{\mathrm{offset}}}{C_d\,A_{\mathrm{crack}}}\right)^2.
   $$

## Derivation: the cleanliness-versus-fan-power Pareto law and coupled perturbation sensitivities

### 1. Eliminating $Q_{\mathrm{sup}}$ to reveal the cubic energy cost of cleanliness

Solve the steady-state cleanroom concentration relation for required clean supply airflow: $Q_{\mathrm{sup}} = G / (C_{\mathrm{ss}}\,\eta_{\mathrm{eff}})$. Substitute $Q_{\mathrm{sup}}$ directly into the quadratic-duct fan electrical power law $P_{\mathrm{fan}} = K_{\mathrm{sys}} Q_{\mathrm{sup}}^3 / \eta_{\mathrm{fan}}$:

$$
P_{\mathrm{fan}} = \frac{K_{\mathrm{sys}}}{\eta_{\mathrm{fan}}}\left(\frac{G}{C_{\mathrm{ss}}\,\eta_{\mathrm{eff}}}\right)^3 \propto \frac{G^3}{C_{\mathrm{ss}}^3\,\eta_{\mathrm{eff}}^3}.
$$

Pause and appreciate the engineering force of this single equation!
- Cutting target steady-state concentration $C_{\mathrm{ss}}$ in half by simply spinning up the recirculation fan multiplies fan electricity (and cooling-coil fan-heat load!) by **$2^3 = 8\times$**!
- Equivalently, cutting recovery half-time $t_{1/2}$ by a factor of $2$ through raw $\mathrm{ACH}$ increase explodes fan electricity by **$8\times$**!
- By contrast, cutting **internal particle generation $G$** in half (via improved gowning, brushless actuators, or isolating the process inside a smaller mini-environment) lowers $C_{\mathrm{ss}}$ by $2\times$ at **zero** extra fan power—or allows cutting airflow in half to save **$87.5\%$ of fan energy** at constant cleanliness!
- Similarly, raising ceiling diffuser mixing effectiveness $K_{\mathrm{mix}}$ from $0.60$ to $0.90$ (a $+50\%$ improvement via low-wall return grilles instead of ceiling returns) cuts recovery time $t_{1/2}$ by $33\%$ at constant fan power, or permits a $33\%$ airflow reduction cutting fan power by $1 - (2/3)^3 = 70.4\%$!

### 2. Total cleanroom sensible cooling coupling

Summing all sensible heat gains entering the cleanroom air loop gives total required room sensible cooling capacity:

$$
\dot{Q}_{\mathrm{cool,sens}} = \dot{Q}_{\mathrm{env}} + \dot{Q}_{\mathrm{equip}} + \dot{Q}_{\mathrm{occ}} + P_{\mathrm{fan}} + \dot{Q}_{\mathrm{MUA,sens}}.
$$

Adding the latent make-up air moisture load and dividing by chiller $\mathrm{COP}$ yields total instantaneous electrical power of the coupled cleanroom system:

$$
P_{\mathrm{site,tot}} = P_{\mathrm{fan}} + \frac{\dot{Q}_{\mathrm{cool,sens}} + \dot{Q}_{\mathrm{MUA,lat}}}{\mathrm{COP}}.
$$

### 3. Coupled perturbation exponents around nominal operating point

Consider three realistic operational perturbations applied around a balanced design:
1. **Airflow speedup** $Q_{\mathrm{sup}}' = (1 + \epsilon_Q) Q_{\mathrm{sup}}$ on a fixed quadratic duct curve (with $\Delta Q_{\mathrm{offset}}$ tracking proportionally): $C_{\mathrm{ss}}$ and $t_{1/2}$ fall by $(1 + \epsilon_Q)^{-1}$, $\Delta P_{\mathrm{sys}}$ and $\Delta P_{\mathrm{room}}$ climb by $(1 + \epsilon_Q)^2$, and fan power $P_{\mathrm{fan}}$ surges by $(1 + \epsilon_Q)^3$!
2. **HEPA dust-cake loading** raising system static drop $\Delta P_{\mathrm{sys}}' = (1 + \epsilon_P) \Delta P_{\mathrm{sys}}$ while VFD airflow control holds $Q_{\mathrm{sup}}$ strictly constant: $C_{\mathrm{ss}}$, $t_{1/2}$, and $\Delta P_{\mathrm{room}}$ remain unchanged, yet $P_{\mathrm{fan}}$ and fan-heat cooling load climb linearly by $(1 + \epsilon_P)$!
3. **Partition crack expansion** $A_{\mathrm{crack}}' = (1 + \epsilon_A) A_{\mathrm{crack}}$ (unsealed utility penetration): at constant offset $\Delta Q_{\mathrm{offset}}$, $\Delta P_{\mathrm{room}}$ falls by $(1 + \epsilon_A)^{-2}$; restoring original $\Delta P_{\mathrm{room}}$ forces $\Delta Q_{\mathrm{offset}}$ and $Q_{\mathrm{OA}}$ upward by $(1 + \epsilon_A)$, raising make-up air conditioning load $\dot{Q}_{\mathrm{MUA}}$ linearly!

## Fully worked example

Perform a coupled perturbation audit on synthetic capstone rehearsal cleanroom **R_LAB_1** ($V = 150\ \mathrm{m^3}$, $A_{\mathrm{floor}} = 50\ \mathrm{m^2}$, $\dot{Q}_{\mathrm{env}} = 960\ \mathrm{W}$, nominal $\mathrm{ACH}_0 = 24.0\ \mathrm{h^{-1}}$, $Q_{\mathrm{sup},0} = 1.000\ \mathrm{m^3/s}$, $\eta_{\mathrm{eff}} = 0.999750$, $G = 2000\ \mathrm{s^{-1}}$, $C_{\mathrm{ss},0} = 2000.5\ \mathrm{m^{-3}}$, $t_{1/2,0} = 1.733\ \mathrm{min}$, $\Delta P_{\mathrm{room},0} = 16.51\ \mathrm{Pa}$, $\dot{Q}_{\mathrm{MUA},0} = 4.050\ \mathrm{kW}$, $\Delta P_{\mathrm{sys},0} = 750.0\ \mathrm{Pa}$, $\eta_{\mathrm{fan}} = 0.60$, $P_{\mathrm{fan},0} = 1250.0\ \mathrm{W}$, $\mathrm{FPI}_0 = 25.00\ \mathrm{W/m^2}$). Add internal lab bench equipment heat $\dot{Q}_{\mathrm{equip}} = 2.00\ \mathrm{kW}$ and central chiller $\mathrm{COP} = 4.0$.

1. **Nominal coupled electrical power:**
   - Total cooling load (envelope $0.960\ \mathrm{kW}$ + bench equipment $2.000\ \mathrm{kW}$ + fan heat $1.250\ \mathrm{kW}$ + ERV-reduced MUA $4.050\ \mathrm{kW}$):
     $$
     \dot{Q}_{\mathrm{cool,tot},0} = 0.960 + 2.000 + 1.250 + 4.050 = 8.260\ \mathrm{kW}.
     $$
   - Chiller electrical power: $8.260 / 4.0 = 2.065\ \mathrm{kW}$.
   - Total nominal HVAC site electrical power: $P_{\mathrm{site},0} = 1.250 + 2.065 = 3.315\ \mathrm{kW}$.

2. **Perturbation A — Boosting supply airflow by $+20\%$ ($\mathrm{ACH}' = 28.8\ \mathrm{h^{-1}}$, $Q_{\mathrm{sup}}' = 1.200\ \mathrm{m^3/s}$) on a fixed parabolic duct curve to cut recovery time:**
   - Cleanliness improves modestly: $C_{\mathrm{ss}}' = 2000.5 / 1.20 = 1667.1\ \mathrm{m^{-3}}$ ($-16.7\%$) and $t_{1/2}' = 1.733 / 1.20 = 1.444\ \mathrm{min}$ ($-16.7\%$).
   - Duct pressure climbs quadratically: $\Delta P_{\mathrm{sys}}' = 750.0 \times 1.20^2 = 1080.0\ \mathrm{Pa}$ ($+44.0\%$).
   - Fan power explodes cubically:
     $$
     P_{\mathrm{fan}}' = 1250.0 \times 1.20^3 = 2160.0\ \mathrm{W} \quad (+72.8\%!), \qquad \mathrm{FPI}' = \frac{2160.0}{50.0} = 43.20\ \mathrm{W/m^2} > 35.0\ \text{(FAIL!)}.
     $$
   - Because the extra $+0.910\ \mathrm{kW}$ of fan heat also burdens the chiller ($+0.910 / 4.0 = +0.2275\ \mathrm{kW}$), total site power jumps $+1.138\ \mathrm{kW}$ ($+34.3\%$) to $4.453\ \mathrm{kW}$—a brutal energy penalty for a $0.29\ \mathrm{min}$ reduction in recovery half-time!

3. **Perturbation B — Unsealed $25\%$ crack-area expansion ($A_{\mathrm{crack}}' = 0.03125\ \mathrm{m^2}$):**
   - At constant $\Delta Q_{\mathrm{offset}} = 0.080\ \mathrm{m^3/s}$, room differential pressure drops by $1.25^{-2} = 0.64\times$:
     $$
     \Delta P_{\mathrm{room}}' = 16.51 \times 0.64 = 10.57\ \mathrm{Pa} < 12.0\ \mathrm{Pa} \quad \text{(FAIL — under-pressurized!)}.
     $$
   - Restoring $\Delta P_{\mathrm{room}} = 16.51\ \mathrm{Pa}$ requires raising $\Delta Q_{\mathrm{offset}}$ by $+25\%$ ($+0.020\ \mathrm{m^3/s}$), raising outdoor MUA by $+0.020\ \mathrm{m^3/s}$ and adding $+0.324\ \mathrm{kW}$ of MUA conditioning load.

## What this coupled synthesis establishes and what it cannot establish

This coupled chain verifies thermodynamic, aerodynamic, and aerosol bookkeeping across envelope, ERV, fan affinity, HEPA filtration, and pressure-cascade links simultaneously, revealing Pareto conflicts invisible in single-discipline homework. It explicitly does *not* verify 3D airflow streamlines (CFD dead zones), dynamic VAV actuator stability during door openings, acoustic NC noise compliance, structural snow/wind loads, PE mechanical code stamping, ISO 14644 cleanroom certification, or BSL containment commissioning.
