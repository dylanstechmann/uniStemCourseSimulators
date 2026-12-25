# Duct Friction & Fitting Pressure-Drop Networks, System Curves & Fan Affinity Laws

## Learning aims

Moving tens of air changes per hour through ducts, coils, sound attenuators, dampers, and HEPA terminal filters consumes a huge fraction of laboratory and cleanroom electricity—and every watt of fan shaft power ultimately degrades into viscous heat inside the airstream that the cooling coil must remove. This module derives turbulent duct pressure losses using the Darcy-Weisbach equation, hydraulic and Huebscher equivalent diameters for rectangular ducts, minor fitting loss coefficients ($K$-factors), parabolic HVAC system resistance curves ($\Delta P \propto Q^2$), fan electrical power budgets, and the **fan affinity laws** ($P \propto Q^3$) that explain why variable-frequency-drive (VFD) speed modulation dramatically outperforms mechanical damper throttling.

## Turbulent duct pressure drop and rectangular equivalent geometry

HVAC supply and return ducts operate almost exclusively in incompressible low-Mach-number turbulent flow ($v \approx 3\text{ to }10\ \mathrm{m/s}$, $Re \sim 10^5$, $\mathrm{Ma} < 0.03$). Along a straight duct segment of length $L$, cross-sectional area $A$, and wetted perimeter $P_w$, wall shear friction produces a static pressure drop governed by the **Darcy-Weisbach equation**:

$$
\Delta P_f = f\,\frac{L}{D_h}\,\frac{1}{2}\rho v^2, \qquad D_h = \frac{4 A}{P_w}.
$$

For a rectangular sheet-metal duct of sides $a$ and $b$, the hydraulic diameter is

$$
D_h = \frac{2 a b}{a + b}.
$$

Because rectangular ducts with high aspect ratios ($a/b > 4$) exhibit both higher surface-to-area ratios and secondary corner vortices, ASHRAE duct sizing also uses the **Huebscher equivalent circular diameter** $D_{\mathrm{eq}}$—the diameter of a round duct that carries the *same volumetric flow rate* $Q$ at the *same friction loss per meter* as the rectangular duct:

$$
D_{\mathrm{eq}} = 1.30\,\frac{(a b)^{0.625}}{(a + b)^{0.25}}.
$$

For a $0.80\ \mathrm{m} \times 0.40\ \mathrm{m}$ rectangular duct, $D_h = 0.533\ \mathrm{m}$ whereas $D_{\mathrm{eq}} = 0.613\ \mathrm{m}$ (round ducts of equal cross-sectional area $0.32\ \mathrm{m^2}$ have diameter $0.638\ \mathrm{m}$, proving that circular ducts minimize both sheet-metal cost and friction loss!).

In addition to straight-run wall friction, every elbow, transition, tee branch, damper, louver, and heating/cooling coil generates flow separation and turbulent wake dissipation quantified by a dimensionless local **loss coefficient** $K_j$ (commonly called $C_0$ in HVAC duct handbooks):

$$
\Delta P_{\mathrm{minor},j} = K_j\,\frac{1}{2}\rho v_j^2.
$$

Summing straight-duct friction, fitting losses, and fixed-velocity component drops along the **index run** (the highest-resistance path from fan discharge to the farthest terminal diffuser or HEPA filter) gives the total system pressure drop at volumetric flow $Q$:

$$
\Delta P_{\mathrm{sys}}(Q) = \sum_i \left(f_i \frac{L_i}{D_{h,i}} + \sum_j K_{ij}\right)\frac{\rho}{2 A_i^2}\,Q^2 = K_{\mathrm{sys}}\,Q^2.
$$

Wait—note an important cleanroom distinction! While turbulent ducts, elbows, and dampers follow $\Delta P \propto Q^2$, viscous creeping flow inside fibrous **HEPA filter media** follows Darcy's linear law $\Delta P_{\mathrm{HEPA}} \propto Q^1$! Real cleanroom system curves therefore combine a linear HEPA term and a quadratic duct term ($\Delta P_{\mathrm{sys}} = R_{\mathrm{lin}} Q + K_{\mathrm{quad}} Q^2$). In duct-dominated networks (or clean-duct fan-law baselines), the quadratic parabola $\Delta P = K_{\mathrm{sys}} Q^2$ governs scaling.

## Derivation: fan power and the cubic fan affinity laws ($P \propto Q^3$)

### 1. Air power, shaft power, and electrical input power

A fan delivering volumetric flow $Q$ ($\mathrm{m^3/s}$) against total pressure rise $\Delta P_{\mathrm{tot}}$ ($\mathrm{Pa}$, sum of static pressure rise and velocity-pressure difference) imparts useful fluid power (air power) $\dot{W}_{\mathrm{air}} = Q\,\Delta P_{\mathrm{tot}}$. Accounting for aerodynamic fan total efficiency $\eta_f$, belt/drive and motor efficiency $\eta_m$, and variable-frequency-drive efficiency $\eta_{\mathrm{VFD}}$ (often lumped into overall wire-to-air efficiency $\eta_{\mathrm{tot}} = \eta_f \eta_m \eta_{\mathrm{VFD}}$), electrical input power is

$$
P_{\mathrm{elec}} = \frac{Q\,\Delta P_{\mathrm{tot}}}{\eta_f\,\eta_m\,\eta_{\mathrm{VFD}}} = \frac{Q\,\Delta P_{\mathrm{tot}}}{\eta_{\mathrm{tot}}}.
$$

In an inline ducted supply fan with motor inside the airstream, virtually $100\%$ of $P_{\mathrm{elec}}$ enters the air as sensible heat, warming the supply air by

$$
\Delta T_{\mathrm{fan}} = \frac{P_{\mathrm{elec}}}{\rho c_{p,a} Q} = \frac{\Delta P_{\mathrm{tot}}}{\rho c_{p,a}\,\eta_{\mathrm{tot}}}.
$$

At $\Delta P_{\mathrm{tot}} = 1000\ \mathrm{Pa}$ and $\eta_{\mathrm{tot}} = 0.60$, fan heat alone warms the airstream by $\Delta T_{\mathrm{fan}} = 1000 / (1.20 \times 1006 \times 0.60) = 1.38\ \mathrm{K}$!

### 2. Fan affinity laws on a fixed parabolic system curve

For geometrically similar centrifugal or axial fans operating at dynamically similar points (constant flow coefficient $\Phi = Q/(N D^3)$ and constant head coefficient $\Psi = \Delta P / (\rho N^2 D^2)$) on a fixed quadratic duct network ($\Delta P = K_{\mathrm{sys}} Q^2$), changing rotational speed from $N_1$ to $N_2$ at fixed impeller diameter $D$ and air density $\rho$ shifts the operating point strictly along the system parabola:

$$
\frac{Q_2}{Q_1} = \frac{N_2}{N_1}, \qquad \frac{\Delta P_2}{\Delta P_1} = \left(\frac{N_2}{N_1}\right)^2 = \left(\frac{Q_2}{Q_1}\right)^2.
$$

Multiplying flow ratio by pressure ratio (with nearly constant aerodynamic efficiency $\eta_f$ along the homologous parabola) produces the celebrated **cubic fan power law**:

$$
\frac{P_2}{P_1} = \frac{Q_2\,\Delta P_2}{Q_1\,\Delta P_1} = \left(\frac{N_2}{N_1}\right)^3 = \left(\frac{Q_2}{Q_1}\right)^3.
$$

Examine the extraordinary energy leverage of that cubic exponent: reducing cleanroom nighttime or unoccupied airflow by just $20\%$ ($Q_2/Q_1 = 0.80$) cuts fan shaft power to $0.80^3 = 0.512$—nearly a **$49\%$ reduction in fan energy**! Cutting flow in half ($Q_2/Q_1 = 0.50$) drops ideal fan shaft power by $87.5\%$ to $0.50^3 = 0.125$ ($1/8$ of full-load power)!

### 3. Why VFD speed control crushes mechanical damper throttling

What happens instead if an operator cuts airflow from $Q_1$ down to $0.50\,Q_1$ by closing a throttling damper while leaving the fan spinning at constant full speed $N_1$? Closing the damper steepens the system curve ($K_{\mathrm{sys}} \to K_{\mathrm{throttled}}$), forcing the fan operating point *up and left* along its constant-speed pressure-flow curve! Pressure rise $\Delta P$ actually *increases* (often $+15\%$ to $+25\%$), efficiency falls, and fan power drops by only $20\%$ to $30\%$ instead of $87.5\%$—wasting the remaining power as acoustic noise and turbulent heat across the damper blades.

## Fully worked example

Design and evaluate the main supply trunk duct and fan for a synthetic laboratory AHU delivering $Q_1 = 2.40\ \mathrm{m^3/s}$ of standard air ($\rho = 1.20\ \mathrm{kg/m^3}$) through a $L = 40.0\ \mathrm{m}$ rectangular trunk of dimensions $a = 0.80\ \mathrm{m}$ by $b = 0.50\ \mathrm{m}$ (Darcy friction factor $f = 0.018$), containing fittings summing to $\sum K_j = 3.20$ plus internal AHU coil, filter, and silencer pressure drop $\Delta P_{\mathrm{AHU}} = 520\ \mathrm{Pa}$. Overall fan-motor-VFD efficiency is $\eta_{\mathrm{tot}} = 0.60$.

1. **Duct velocity, hydraulic diameter, and duct/fitting pressure loss:**
   - Cross-sectional area: $A = 0.80 \times 0.50 = 0.400\ \mathrm{m^2}$.
   - Mean air velocity: $v = Q_1 / A = 2.40 / 0.400 = 6.00\ \mathrm{m/s}$.
   - Hydraulic diameter: $D_h = 2(0.80)(0.50) / (0.80 + 0.50) = 0.6154\ \mathrm{m}$.
   - Dynamic velocity pressure: $q_{\mathrm{dyn}} = \frac{1}{2}(1.20)(6.00^2) = 21.60\ \mathrm{Pa}$.
   - Straight-duct friction plus fittings:
     $$
     \Delta P_{\mathrm{duct}} = \left(0.018 \times \frac{40.0}{0.6154} + 3.20\right) \times 21.60 = (1.170 + 3.20) \times 21.60 = 94.39\ \mathrm{Pa}.
     $$
   Notice that minor fittings ($\sum K_j = 3.20$) contribute $73\%$ of the duct run loss, far exceeding the $40\ \mathrm{m}$ of straight sheet metal!

2. **Total fan pressure, electrical power, and airstream heating:**
   - Total system pressure rise: $\Delta P_{\mathrm{tot}} = 520.0 + 94.39 = 614.4\ \mathrm{Pa}$.
   - Full-load electrical input power:
     $$
     P_{\mathrm{elec},1} = \frac{2.40 \times 614.4}{0.60} = 2457.6\ \mathrm{W} = 2.458\ \mathrm{kW}.
     $$
   - Fan temperature rise: $\Delta T_{\mathrm{fan}} = 614.4 / (1.20 \times 1006 \times 0.60) = 0.848\ \mathrm{K}$.

3. **Unoccupied VFD setback to $75\%$ airflow ($Q_2 / Q_1 = 0.75$) on an ideal quadratic curve:**
   Applying the cubic affinity law to a separate $P_0 = 8.00\ \mathrm{kW}$ cleanroom main recirculation blower at relative airflow ratios $r = 0.50, 0.75, 1.00$ yields ideal shaft powers:
   $$
   P(0.50) = 8.00(0.50)^3 = 1.000\ \mathrm{kW}, \qquad P(0.75) = 8.00(0.75)^3 = 3.375\ \mathrm{kW}, \qquad P(1.00) = 8.00\ \mathrm{kW}.
   $$
   Trimming a $24/7$ cleanroom blower to $75\%$ speed during $4000$ unoccupied hours per year saves $(8.00 - 3.375) \times 4000 = 18{,}500\ \mathrm{kW\cdot h/yr}$ of electricity—before even counting the avoided chiller energy from lower fan motor heat!

## Regimes, pitfalls, and model limitations

Real VAV fan systems deviate from the ideal cubic law $P \propto Q^3$ for four important reasons: (i) **fixed duct static-pressure setpoints** in multi-zone VAV systems add a non-zero pressure intercept $\Delta P_{\mathrm{min}}$, flattening the exponent from $3.0$ toward $2.0\text{ to }2.4$ unless static-pressure reset control lowers $\Delta P_{\mathrm{min}}$ at part load; (ii) **linear HEPA filter resistance** ($\Delta P \propto Q^1$) shifts the cleanroom power exponent closer to $2.0\text{ to }2.5$ when HEPA drop dominates total static pressure; (iii) **motor and VFD part-load efficiencies drop** sharply below $30\%$ speed; and (iv) **system effect factors** (sharp elbows bolted directly to fan outlets) destroy rated aerodynamic efficiency. All duct and fan calculations here are synthetic educational models and do not substitute for PE mechanical design stamps or AMCA-certified fan test curves.
