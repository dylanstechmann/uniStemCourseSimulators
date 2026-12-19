# Non-Reacting Gas Mixtures and Psychrometrics: Dalton, Amagat, and Adiabatic Saturation

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no HVAC duct-sizing, building-code compliance, or dehumidifier commissioning claims.

## 1. Composition, Dalton's Model, and Amagat's Model

A non-reacting mixture of $K$ gases ($m_m = \sum m_i$, $N_m = \sum N_i$) is parameterized by **mass fractions** $mf_i = m_i / m_m$ and **mole fractions** $y_i = N_i / N_m$ ($\sum mf_i = \sum y_i = 1$), with apparent molar mass and gas constant:

$$M_m = \sum_{i=1}^K y_i M_i, \qquad R_m = \frac{R_u}{M_m} = \sum_{i=1}^K mf_i R_i, \qquad mf_i = \frac{y_i M_i}{M_m}.$$

Two idealized $P\text{-}v\text{-}T$ mixing laws relate mixture properties to pure species:
- **Dalton's law (additive pressures):** $P_m = \sum_i P_i(T_m, V_m)$; for ideal gases, $P_i = y_i P_m$.
- **Amagat's law (additive volumes):** $V_m = \sum_i V_i(T_m, P_m)$; for ideal gases, $V_i/V_m = y_i$, matching Dalton identically. For dense real gases, Amagat ($Z_m = \sum_i y_i Z_i(T_m, P_m)$) generally beats Dalton because each species experiences the full mixture pressure.

## 2. Moist-Air Psychrometrics: Humidity Ratio, Relative Humidity, and Dew Point

Atmospheric air–vapor mixtures (synthetic dry air `a` plus vapor `v` at total pressure $P = P_a + P_v$) distinguish two humidity variables: **humidity ratio** $\omega = m_v / m_a$ ($\text{kg}_v/\text{kg}_a$) and **relative humidity** $\phi = P_v / P_g(T)$ ($0 \le \phi \le 1$, where $P_g(T)$ is saturation pressure at dry-bulb temperature $T$).

During constant-pressure sensible heating without moisture addition, $\omega$ stays constant while $\phi$ drops sharply because $P_g(T)$ rises exponentially. Isobaric cooling reaches the **dew-point temperature** $T_{\text{dp}} = T_{\text{sat}}(P_v)$ where condensation begins. Mixture enthalpy is referenced per kilogram of **dry air** ($m_a$, conserved across coils and humidifiers):

$$h \equiv \frac{H}{m_a} = h_a + \omega\,h_v \approx c_{p,a}\,T\,[^\circ\text{C}] + \omega\,h_g(T),$$

with $c_{p,a} \approx 1.005\text{ kJ/(kg}_a\cdot\text{K)}$ and $h_v(T) \approx h_g(T) \approx 2500.9 + 1.82\,T\,[^\circ\text{C}]\text{ kJ/kg}_v$.

## 3. First-Principles Derivation

### A. Ideal-Gas Mixture Thermodynamics and Entropy of Mixing

Under Gibbs–Dalton ideal-gas additivity, intermolecular interactions vanish ($\Delta h_{\text{mix}} = 0$), so $U_m = \sum N_i \bar{u}_i(T)$, $H_m = \sum N_i \bar{h}_i(T)$, and $c_{p,m} = \sum mf_i c_{p,i}(T)$. Entropy, however, depends on *partial pressure* $P_i = y_i P_m$. When $K$ distinct pure ideal gases initially separated at identical $(T, P_m)$ diffuse irreversibly into a uniform mixture at $(T, P_m)$, each species expands isothermally from $P_m$ to $P_i = y_i P_m$:

$$\Delta \bar{s}_i = \bar{c}_{p,i}\ln(1) - R_u \ln\!\left(\frac{P_i}{P_m}\right) = -R_u \ln y_i > 0 \quad (0 < y_i < 1).$$

Averaging over total moles $N_m$ proves the **molar entropy of isothermal, isobaric ideal-gas mixing**:

$$\Delta \bar{s}_{\text{mix}} = \frac{1}{N_m}\sum_{i=1}^K N_i\,\Delta \bar{s}_i = -R_u \sum_{i=1}^K y_i \ln y_i > 0.$$

Spontaneous mixing is strictly irreversible, setting the minimum reversible separation work $w_{\text{min,sep}} = T_0 \Delta \bar{s}_{\text{mix}}$ (peaking at $R_u T_0 \ln K$ for equimolar $y_i = 1/K$). By the **Gibbs paradox** boundary, species must be distinguishable: removing a partition between two chambers of identical gas leaves $P_i = P_m$, giving $\Delta \bar{s}_{\text{mix}} = 0$.

### B. Psychrometric Humidity Ratio ($\omega$) Derivation

Applying the ideal gas law separately to vapor ($v$) and dry air ($a$) occupying common $(V, T)$ with $P_a = P - P_v$:

$$m_v = \frac{P_v V M_v}{R_u T}, \qquad m_a = \frac{(P - P_v) V M_a}{R_u T}.$$

Dividing cancels $V, T, R_u$ to prove:

$$\omega \equiv \frac{m_v}{m_a} = \frac{M_v}{M_a}\,\frac{P_v}{P - P_v} = \frac{18.015}{28.97}\,\frac{P_v}{P - P_v} = 0.622\,\frac{P_v}{P - P_v} = 0.622\,\frac{\phi\,P_g(T)}{P - \phi\,P_g(T)}.$$

Inverting yields $P_v = \frac{\omega P}{\omega + 0.622}$ and vapor mole fraction $y_v = \frac{\omega}{\omega + 0.622}$.

### C. Adiabatic Saturation Balance and Cooling-Dehumidification Coil Condensation

Consider an insulated steady **adiabatic saturator** ($\dot{Q} = 0, \dot{W} = 0$) where unsaturated moist air enters at $(T_1, \omega_1)$ with dry-air mass flow $\dot{m}_a$, flows across a long liquid-water bath replenished with makeup liquid at equilibrium exit temperature $T_2$, and exits saturated ($\phi_2 = 1$, $\omega_2 = 0.622\,\frac{P_g(T_2)}{P - P_g(T_2)}$). Steady mass conservation for dry air and water fixes the liquid evaporation rate $\dot{m}_w = \dot{m}_a(\omega_2 - \omega_1) > 0$. Writing the SFEE per kilogram of dry air equates total entering enthalpy (inlet air plus liquid makeup) to exiting saturated-air enthalpy:

$$(h_{a1} + \omega_1 h_{v1}) + (\omega_2 - \omega_1)\,h_{f2} = h_{a2} + \omega_2 h_{g2}.$$

Collecting $\omega_1$ terms on the left and substituting $h_{a2} - h_{a1} = c_{p,a}(T_2 - T_1)$, $h_{g2} - h_{f2} = h_{fg}(T_2)$, and the low-pressure ideal-vapor relation $h_{v1} \approx h_{g1}(T_1)$ solves explicitly for inlet humidity ratio $\omega_1$:

$$\omega_1\,(h_{g1} - h_{f2}) = c_{p,a}\,(T_2 - T_1) + \omega_2\,h_{fg}(T_2) \implies \omega_1 = \frac{c_{p,a}\,(T_2 - T_1) + \omega_2\,h_{fg}(T_2)}{h_{g1}(T_1) - h_{f2}(T_2)}.$$

Thus measuring solely dry-bulb temperature $T_1$, pressure $P$, and equilibrium adiabatic saturation temperature $T_2$ uniquely determines $\omega_1$ and $\phi_1$ without a direct moisture sensor! Because water–air mixtures possess a near-unity dimensionless **Lewis number** $\text{Le} = \alpha / D_{AB} \approx 0.85\text{–}1.0$ (thermal diffusivity matching mass diffusivity), a wetted-wick thermometer's **wet-bulb temperature** $T_{\text{wb}}$ closely approximates $T_{\text{as}} = T_2$ (whereas organic vapors with $\text{Le} \neq 1$ diverge systematically).

Applying steady mass and energy balances to a **cooling-dehumidification coil** chilling moist air below $T_{\text{dp}}$ to saturated exit $(T_2, \omega_2 < \omega_1)$ while draining condensate at $h_{f,w} = h_f(T_2)$ gives the exact condensation rate and total cooling duty:

$$\dot{m}_w = \dot{m}_a\,(\omega_1 - \omega_2) > 0, \qquad \dot{Q}_{\text{removed}} = \dot{m}_a\,(h_1 - h_2) - \dot{m}_w\,h_{f,w}.$$

Notice the small negative condensate-drainage enthalpy term $-\dot{m}_w h_{f,w}$: the liquid leaves carrying residual sensible enthalpy rather than being cooled to $0\,^\circ\text{C}$. Splitting total heat removal into sensible cooling $\dot{Q}_{\text{sens}} \approx \dot{m}_a (c_{p,a} + \omega_2 c_{p,v})(T_1 - T_2)$ and latent condensation $\dot{Q}_{\text{lat}} \approx \dot{m}_w h_{fg}(T_1)$ defines the **Sensible Heat Ratio** $\text{SHR} \equiv \dot{Q}_{\text{sens}}/\dot{Q}_{\text{removed}}$. For adiabatic mixing of two moist streams, $\dot{m}_{a3} = \dot{m}_{a1} + \dot{m}_{a2}$, $\omega_3 = (\dot{m}_{a1}\omega_1 + \dot{m}_{a2}\omega_2)/\dot{m}_{a3}$, and $h_3 = (\dot{m}_{a1}h_1 + \dot{m}_{a2}h_2)/\dot{m}_{a3}$.

## Quantitative Scaling & Regime Comparison

| Process / Regime | $\omega$ Trend | Relative Humidity $\phi$ | Enthalpy $h$ (per $\text{kg}_a$) | Dominant Mechanism |
| --- | --- | --- | --- | --- |
| Sensible heating | Constant | Drops steeply | Rises by $c_{p,\text{eff}}\Delta T$ | Exponential $P_g(T)$ growth |
| Sensible cooling ($T_2 > T_{\text{dp}}$) | Constant | Rises toward $100\%$ | Drops by $c_{p,\text{eff}}|\Delta T|$ | No condensation |
| Cooling + dehumidification | Drops ($\dot{m}_w > 0$) | $\approx 100\%$ at coil | Drops strongly | Latent $h_{fg}$ often $> 50\%$ of duty |
| Adiabatic saturation | Rises ($\omega_2 > \omega_1$) | Rises to $100\%$ | Nearly constant | Sensible heat drives evaporation |
| Dense real-gas mixture | N/A | N/A | Non-zero $\Delta h_{\text{mix}}$ | Amagat ($Z_m = \sum y_i Z_i$) beats Dalton |

## 4. Worked Example: Synthetic Moist-Gas Mixture Cooling and Dehumidification (`SynthAir-12`)

Synthetic moist air (`M_a = 28.97`, `M_v = 18.015`, ratio `0.622`) enters a steady cooling coil at $P = 100.0\text{ kPa}$, $T_1 = 305.0\text{ K}$ ($31.85\,^\circ\text{C}$), $\phi_1 = 0.600$, $\dot{m}_a = 1.20\text{ kg}_a/\text{s}$, with $P_g(305\text{ K}) = 4.715\text{ kPa}$, $P_g(288\text{ K}) = 1.705\text{ kPa}$, $h_g(T) = 2500.9 + 1.82(T - 273.15)\text{ kJ/kg}_v$, and condensate exit at $T_2 = 288.0\text{ K}$ ($14.85\,^\circ\text{C}$, $h_{f,w} = 62.3\text{ kJ/kg}_v$).

1. **Inlet humidity ratio and exit condensation ($\phi_2 = 1.00$ since $P_{v1} > P_g(288\text{ K})$):**
   $$P_{v1} = 0.600 \times 4.715 = 2.829\text{ kPa}, \qquad \omega_1 = 0.622\,\frac{2.829}{100.0 - 2.829} = 0.01811\text{ kg}_v/\text{kg}_a,$$
   $$\omega_2 = 0.622\,\frac{1.705}{100.0 - 1.705} = 0.01079\text{ kg}_v/\text{kg}_a, \qquad \dot{m}_w = 1.20(0.01811 - 0.01079) = 8.784 \times 10^{-3}\text{ kg/s}.$$
2. **Enthalpies ($0\,^\circ\text{C}$ datum, $c_{p,a} = 1.005\text{ kJ/(kg}_a\cdot\text{K)}$) and cooling load:**
   $$h_1 = 1.005(31.85) + 0.01811\{2500.9 + 1.82(31.85)\} = 78.35\text{ kJ/kg}_a,$$
   $$h_2 = 1.005(14.85) + 0.01079\{2500.9 + 1.82(14.85)\} = 42.20\text{ kJ/kg}_a,$$
   $$\dot{Q}_{\text{removed}} = 1.20(78.35 - 42.20) - (8.784 \times 10^{-3})(62.3) = 42.83\text{ kW}.$$
   Dry-air sensible cooling is $1.20 \times 1.005 \times 17.00 = 20.50\text{ kW}$ ($\text{SHR} \approx 0.48$), showing latent condensation accounts for over half of coil load.

## 5. Model Breakdown & Engineering Confounders

Ideal-gas psychrometrics fails under four practical confounders:
1. **High-pressure compressed air:** Above $\sim 0.5\text{ MPa}$, air–water cross-virial terms ($B_{aw}$) and Poynting pressure effects raise saturation vapor mole fraction via an enhancement factor $f(T, P) > 1$.
2. **Altitude / barometric shifts:** Applying sea-level $101.325\text{ kPa}$ charts at high elevation ($P \approx 80\text{ kPa}$) miscalculates $\omega = 0.622 P_v/(P - P_v)$ by over $25\%$ at identical $(T, \phi)$.
3. **Non-unity Lewis number and radiation bias:** Non-aqueous solvents or unshielded stagnant wet-bulb thermometers shift $T_{\text{wb}}$ away from $T_{\text{as}}$.
4. **Fog formation on mixing:** Because $\omega_{\text{sat}}(T)$ is convex upward, mixing cold humid and hot humid streams can land inside the supersaturated fog zone.

All stream flows and saturation entries above are synthetic teaching inputs; no HVAC load-design, cleanroom humidity specification, or building-code compliance instruction is provided.
