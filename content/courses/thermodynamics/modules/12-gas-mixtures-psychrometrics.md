# Non-Reacting Gas Mixtures and Psychrometrics: Dalton, Amagat, and Adiabatic Saturation

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no HVAC duct-sizing, building-code compliance, or dehumidifier commissioning claims.

## 1. Composition, Dalton's Model, and Amagat's Model for Gas Mixtures

A non-reacting mixture of $K$ gas components of masses $m_i$ and mole numbers $N_i = m_i / M_i$ has total mass $m_m = \sum_i m_i$, total moles $N_m = \sum_i N_i$, **mass fractions** $mf_i = m_i / m_m$, and **mole fractions** $y_i = N_i / N_m$ ($\sum_i mf_i = \sum_i y_i = 1$). Apparent mixture molar mass and gas constant are:

$$M_m = \sum_{i=1}^K y_i M_i, \qquad R_m = \frac{R_u}{M_m} = \sum_{i=1}^K mf_i R_i.$$

Two idealized $P\text{-}v\text{-}T$ mixing models relate mixture state $(P_m, T_m, V_m)$ to pure-component properties:
- **Dalton's law of additive pressures:** $P_m = \sum_i P_i(T_m, V_m)$, where each component occupies the total mixture volume $V_m$ at $T_m$. For an **ideal-gas mixture**, $P_i = y_i P_m$ (partial pressure).
- **Amagat's law of additive volumes:** $V_m = \sum_i V_i(T_m, P_m)$, where each component sits at total pressure $P_m$ and $T_m$. For an **ideal-gas mixture**, $V_i / V_m = y_i$, and Dalton and Amagat are *identical*! For real gases, Amagat ($Z_m = \sum_i y_i Z_i(T_m, P_m)$) generally outperforms Dalton at high pressures because each component feels the full mixture packing pressure.

For ideal-gas mixtures, extensive properties sum additively without heat of mixing: $u_m = \sum_i mf_i u_i(T)$, $h_m = \sum_i mf_i h_i(T)$, $c_{p,m} = \sum_i mf_i c_{p,i}(T)$, and specific entropy uses each component's *partial pressure* $P_i = y_i P_m$:

$$\Delta s_m = \sum_{i=1}^K mf_i \left[\Delta s_i(T) - R_i \ln\!\left(\frac{P_{i,2}}{P_{i,1}}\right)\right], \qquad \Delta s_{\text{mixing}} = -R_u \sum_{i=1}^K y_i \ln y_i > 0 \quad \text{(isothermal, isobaric mixing)}.$$

## 2. Moist-Air Psychrometrics: Humidity Ratio, Relative Humidity, and Dew Point

Atmospheric air–vapor systems (modeled here as a synthetic dry-gas `a` plus condensable vapor `v` at total pressure $P = P_a + P_v$, treating both as ideal gases) use two distinct humidity measures:
1. **Humidity ratio (specific humidity)** $\omega$: mass of vapor per unit mass of dry gas ($\text{kg}_v/\text{kg}_a$):
   $$\omega = \frac{m_v}{m_a} = \frac{M_v}{M_a} \frac{P_v}{P_a} = 0.622 \frac{P_v}{P - P_v} \quad \text{(for } M_v/M_a = 18.015/28.97 = 0.6219\text{)}.$$
2. **Relative humidity** $\phi$: ratio of actual vapor partial pressure $P_v$ to saturation vapor pressure $P_g(T)$ at the mixture dry-bulb temperature $T$:
   $$\phi = \frac{P_v}{P_g(T)}, \qquad 0 \le \phi \le 1 \implies P_v = \phi\,P_g(T).$$

Notice how $\phi$ and $\omega$ behave differently upon heating or cooling at constant pressure without moisture addition: $\omega$ stays fixed (constant $P_v$), while $\phi$ drops sharply upon heating because $P_g(T)$ rises exponentially! Cooling moist air isobarically until $P_g(T_{\text{dp}}) = P_v$ reaches the **dew-point temperature** $T_{\text{dp}} = T_{\text{sat}}(P_v)$, below which vapor condenses.

Specific mixture enthalpy is conventionally referenced per kilogram of **dry air** ($m_a$, which stays constant across heating, cooling, and humidification):

$$h = h_a + \omega h_v \approx c_{p,a} T\,[^\circ\text{C}] + \omega\,h_g(T),$$

with $c_{p,a} \approx 1.005\text{ kJ/(kg}_a\cdot\text{K)}$ and $h_v(T) \approx h_g(T) \approx 2500.9 + 1.82\,T\,[^\circ\text{C}]\text{ kJ/kg}_v$ over moderate temperatures.

## 3. Adiabatic Saturation Temperature and Steady-Flow Air Conditioning Balances

Passing unsaturated moist air ($T_1, \omega_1$) through an insulated steady-flow channel over a liquid pool at makeup temperature $T_2$ saturates the exiting air ($\phi_2 = 1, T_2 = T_{\text{sat}}$) as liquid evaporates at rate $\dot{m}_w = \dot{m}_a(\omega_2 - \omega_1)$. An energy balance yields the **adiabatic saturation** equation solving for $\omega_1$:

$$\omega_1 = \frac{c_{p,a}(T_2 - T_1) + \omega_2 h_{fg}(T_2)}{h_{g1}(T_1) - h_{f2}(T_2)}, \qquad \omega_2 = 0.622 \frac{P_g(T_2)}{P - P_g(T_2)}.$$

For water-vapor/air mixtures at moderate temperatures, the **wet-bulb temperature** $T_{\text{wb}}$ closely approximates adiabatic saturation temperature $T_{\text{as}}$ (Lewis number $\approx 1$), though for other solvent vapors $T_{\text{wb}} \neq T_{\text{as}}$. In **adiabatic mixing** of two moist air streams ($\dot{m}_{a1}, \dot{m}_{a2}$), dry-air mass, vapor mass, and energy balances give $\dot{m}_{a3} = \dot{m}_{a1} + \dot{m}_{a2}$, $\omega_3 = \frac{\dot{m}_{a1}\omega_1 + \dot{m}_{a2}\omega_2}{\dot{m}_{a3}}$, and $h_3 = \frac{\dot{m}_{a1}h_1 + \dot{m}_{a2}h_2}{\dot{m}_{a3}}$.

## 4. Worked Example: Synthetic Moist-Gas Mixture Cooling and Dehumidification (`SynthAir-12`)

A synthetic moist-air stream (`M_a = 28.97`, `M_v = 18.015`, ratio `0.622`) enters a steady cooling coil at $P = 100.0\text{ kPa}$, $T_1 = 305.0\text{ K}$ ($31.85\,^\circ\text{C}$), and relative humidity $\phi_1 = 0.600$, with dry-air flow $\dot{m}_a = 1.20\text{ kg}_a/\text{s}$. Saturation pressures are $P_g(305\text{ K}) = 4.715\text{ kPa}$ and $P_g(288\text{ K}) = 1.705\text{ kPa}$. Saturated vapor enthalpy is modeled by $h_g(T) = 2500.9 + 1.82(T - 273.15)\text{ kJ/kg}_v$, and condensate liquid exits at $T_2 = 288.0\text{ K}$ ($14.85\,^\circ\text{C}$) with $h_{f,w}(288\text{ K}) = 62.3\text{ kJ/kg}_v$.

1. **Inlet vapor pressure and humidity ratio:**
   $$P_{v1} = 0.600 \times 4.715 = 2.829\text{ kPa}, \qquad \omega_1 = 0.622 \frac{2.829}{100.0 - 2.829} = 0.01811\text{ kg}_v/\text{kg}_a.$$
2. **Exit state after cooling to $T_2 = 288.0\text{ K}$:** Since $P_{v1} = 2.829\text{ kPa} > 1.705\text{ kPa} = P_g(288\text{ K})$, condensation occurs and exit air is saturated ($\phi_2 = 1.00$):
   $$\omega_2 = 0.622 \frac{1.705}{100.0 - 1.705} = 0.01079\text{ kg}_v/\text{kg}_a.$$
3. **Condensate removal rate:**
   $$\dot{m}_w = \dot{m}_a (\omega_1 - \omega_2) = 1.20(0.01811 - 0.01079) = 8.784 \times 10^{-3}\text{ kg/s}.$$
4. **Enthalpies (using $0\,^\circ\text{C}$ dry-air datum, $c_{p,a} = 1.005\text{ kJ/(kg}_a\cdot\text{K)}$) and cooling load:**
   $$h_1 = 1.005(31.85) + 0.01811[2500.9 + 1.82(31.85)] = 32.01 + 46.34 = 78.35\text{ kJ/kg}_a,$$
   $$h_2 = 1.005(14.85) + 0.01079[2500.9 + 1.82(14.85)] = 14.92 + 27.28 = 42.20\text{ kJ/kg}_a,$$
   $$\dot{Q}_{\text{removed}} = \dot{m}_a(h_1 - h_2) - \dot{m}_w h_{f,w} = 1.20(78.35 - 42.20) - (8.784 \times 10^{-3})(62.3) = 42.83\text{ kW}.$$

## 5. Model Boundaries and Non-Operational Scope

Ideal-gas psychrometrics omits Poynting pressure corrections and water–air virial cross-coefficients (typically $< 0.5\%$ below $0.5\text{ MPa}$). All stream flows and saturation entries above are synthetic teaching inputs; no HVAC load-design, cleanroom humidity specification, or building-code compliance instruction is provided.
