# Building-Envelope Heat, Moisture, and Ventilation Balances: Thermal Bridges, Dew Point, and ACH

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no energy-code certification, HVAC commissioning procedure, or indoor-air regulatory claim.

## 1. Series Thermal Resistance and Parallel-Path Thermal Bridging

A modular wall or roof assembly separates conditioned interior air at temperature $T_i$ from exterior air at $T_o$. Under one-dimensional steady conduction through $m$ plane layers of thickness $L_k$ and thermal conductivity $k_k$ ($\text{W/(m}\cdot\text{K)}$), series **thermal resistance** $R$ ($\text{m}^2\cdot\text{K/W}$) sums analogously to electrical resistors:

$$R_{\text{path}} = R_{\text{si}} + \sum_{k=1}^{m} \frac{L_k}{k_k} + R_{\text{so}}, \qquad U_{\text{path}} = \frac{1}{R_{\text{path}}},$$

where $R_{\text{si}}$ and $R_{\text{so}}$ are interior and exterior surface film resistances. However, framed assemblies are not one-dimensional: structural steel or timber studs penetrate insulation bays over area fraction $f_{\text{bridge}}$, creating parallel high-conductance paths. In the parallel-path approximation, effective area-weighted transmittance $U_{\text{eff}}$ sums conductances in parallel:

$$U_{\text{eff}} = (1 - f_{\text{bridge}})\,U_{\text{cav}} + f_{\text{bridge}}\,U_{\text{stud}}, \qquad R_{\text{eff}} = \frac{1}{U_{\text{eff}}}.$$

Because steel conductivity ($k_{\text{steel}} \approx 50\text{ W/(m}\cdot\text{K)}$) exceeds mineral wool insulation ($k_{\text{ins}} \approx 0.038\text{ W/(m}\cdot\text{K)}$) by over $1300\times$, even an uninsulated $f_{\text{bridge}} = 0.10$ steel-stud fraction can double $U_{\text{eff}}$ and cut effective wall $R_{\text{eff}}$ in half unless continuous exterior rigid insulation breaks the thermal bridge!

## 2. Interface Temperature Profiles and Dew-Point Condensation Planes

Just as voltage drops across series resistors, steady temperature drops linearly with cumulative thermal resistance from indoor air $T_i$ to any internal plane $m$ at cumulative resistance $R_{i\to m}$:

$$T_m = T_i - \frac{R_{i\to m}}{R_{\text{path}}}\left(T_i - T_o\right).$$

To check whether warm humid indoor air diffusing into a cold wall cavity risks interstitial condensation, compare $T_m$ against the indoor air's dew-point temperature $T_{\text{dp}}$. Using the Magnus–Tetens saturation vapor pressure relation $e_s(T)$ ($\text{kPa}$) for temperature $T$ in $^\circ\text{C}$:

$$e_s(T) = 0.6108 \exp\!\left(\frac{17.27\,T}{T + 237.3}\right) \quad [\text{kPa}], \qquad e_v = \text{RH} \cdot e_s(T_i).$$

If the vapor pressure $e_v$ of air reaching plane $m$ exceeds $e_s(T_m)$ (equivalently, $T_m < T_{\text{dp}}$), moisture condenses inside the assembly unless a warm-side vapor retarder limits vapor diffusion or exterior continuous insulation warms the structural sheathing plane above $T_{\text{dp}}$.

## 3. Envelope Heat Balance Coupled with Infiltration / Ventilation (ACH)

Total steady-state sensible heating or cooling load across an enclosure of envelope area $A_j$ and interior volume $V_{\text{room}}$ couples conductive transmission ($UA\,\Delta T$) with air exchange rate $\text{ACH}$ (air changes per hour, $\text{h}^{-1}$):

$$Q_{\text{cond}} = \left(\sum_j U_{\text{eff},j} A_j\right) (T_i - T_o), \qquad Q_{\text{vent}} = \rho_a c_{p,a} \left(\frac{\text{ACH} \cdot V_{\text{room}}}{3600}\right)(T_i - T_o),$$

where dry air density $\rho_a \approx 1.20\text{ kg/m}^3$ and specific heat $c_{p,a} \approx 1005\text{ J/(kg}\cdot\text{K)}$ give volumetric heat capacity $\rho_a c_{p,a} \approx 1206\text{ J/(m}^3\cdot\text{K)}$. In tight, well-insulated envelopes, uncontrolled infiltration can dominate total thermal demand.

## 4. Worked Example: Stud Thermal Bridging, Condensation Plane, and ACH Load

Evaluate a synthetic modular wall (`SynthEnv-9`, $A_{\text{wall}} = 120.0\text{ m}^2$) separating $T_i = 21.0\,^\circ\text{C}$ ($\text{RH}_i = 50\%$) from winter $T_o = -9.0\,^\circ\text{C}$ ($\Delta T = 30.0\text{ K}$). Film resistances are $R_{\text{si}} = 0.12\text{ m}^2\cdot\text{K/W}$ and $R_{\text{so}} = 0.04\text{ m}^2\cdot\text{K/W}$. The wall comprises $12\text{ mm}$ gypsum ($k = 0.16$), $140\text{ mm}$ cavity mineral wool ($k = 0.035$) bridged over $f_{\text{bridge}} = 0.15$ by timber/composite studs ($k_{\text{stud}} = 0.14$), and $20\text{ mm}$ exterior sheathing ($k = 0.10$).

1. **Cavity path vs. stud path resistance:**
   - $R_{\text{gyp}} = 0.012 / 0.16 = 0.075$, $R_{\text{ins}} = 0.140 / 0.035 = 4.000$, $R_{\text{sheath}} = 0.020 / 0.10 = 0.200$.
   - $R_{\text{cav}} = 0.12 + 0.075 + 4.000 + 0.200 + 0.04 = 4.435\text{ m}^2\cdot\text{K/W} \implies U_{\text{cav}} = 0.2255\text{ W/(m}^2\cdot\text{K)}$.
   - Through the stud ($R_{\text{stud,layer}} = 0.140 / 0.14 = 1.000$): $R_{\text{stud}} = 0.12 + 0.075 + 1.000 + 0.200 + 0.04 = 1.435\text{ m}^2\cdot\text{K/W} \implies U_{\text{stud}} = 0.6969\text{ W/(m}^2\cdot\text{K)}$.
2. **Parallel-path effective transmittance:**
   $$U_{\text{eff}} = 0.85(0.2255) + 0.15(0.6969) = 0.1917 + 0.1045 = 0.2962\text{ W/(m}^2\cdot\text{K)},$$
   raising heat loss by $31.4\%$ above the unbridged cavity value ($Q_{\text{wall}} = 0.2962 \times 120.0 \times 30.0 = 1066\text{ W}$).
3. **Condensation-plane check at the inner face of exterior sheathing (cavity path):**
   - Cumulative resistance from indoor air to the sheathing inner face is $R_{i\to s} = 0.12 + 0.075 + 4.000 = 4.195\text{ m}^2\cdot\text{K/W}$.
   - Interface temperature: $T_s = 21.0 - \frac{4.195}{4.435}(30.0) = 21.0 - 28.38 = -7.38\,^\circ\text{C}$.
   - Indoor saturation pressure at $21.0\,^\circ\text{C}$: $e_s(21.0) = 0.6108 \exp(17.27 \times 21.0 / 258.3) = 2.486\text{ kPa}$, so indoor $e_v = 0.50 \times 2.486 = 1.243\text{ kPa}$ ($T_{\text{dp}} \approx 10.2\,^\circ\text{C}$). Because $T_s = -7.38\,^\circ\text{C} \ll 10.2\,^\circ\text{C}$, air reaching that cold sheathing face will condense unless blocked by an interior vapor control layer or warmed by exterior continuous insulation.
4. **Ventilation coupling:** For room volume $V_{\text{room}} = 300.0\text{ m}^3$ at $\text{ACH} = 0.50\text{ h}^{-1}$, $Q_{\text{vent}} = 1206 \times (0.50 \times 300.0 / 3600) \times 30.0 = 1508\text{ W}$.

## 5. Model Assumptions and Non-Operational Boundaries

Parallel-path $U_{\text{eff}}$ neglects lateral 2D/3D heat flow inside metal studs and fasteners (isothermal-plane or finite-element methods handle high-conductivity steel bridges more accurately). Steady-state dew-point checks ignore transient moisture buffering, capillary liquid redistribution, and air-leakage convection. All parameters are synthetic; no energy-code permit or HVAC design certification is granted.
