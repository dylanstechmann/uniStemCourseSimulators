# Thermodynamic Systems, Equilibrium, P-v-T Surfaces, and Quality Interpolation

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical plant, boiler, or pressure-vessel operating claims.

## 1. Systems, Boundaries, and State Postulate

Classical thermodynamics tracks macroscopic energy and entropy transfers across well-defined boundaries. A **closed system** (control mass) encloses fixed matter whose boundary may deform—such as gas behind a frictionless piston—permitting heat $Q$ and work $W$ without mass flow. An **open system** (control volume) encloses a region crossed by mass streams carrying enthalpy, kinetic energy, and potential energy. An **isolated system** permits neither mass nor energy transfer.

Properties divide into **intensive** (extent-independent: $T$, $P$, specific volume $v = V/m$, specific internal energy $u = U/m$) and **extensive** (mass-proportional: $V$, $U$, $S$). Under the **state postulate**, the equilibrium state of a **simple compressible system**—a pure substance free of significant electrical, magnetic, gravitational, surface-tension, or motion effects—is uniquely fixed by **two independent intensive properties**. Independence must be checked carefully: inside the two-phase liquid–vapor saturation dome, $T$ and $P$ are coupled along $T = T_{\text{sat}}(P)$, so $(T, P)$ cannot fix a wet state; instead pair $(T, v)$, $(P, v)$, $(T, x)$, or $(P, x)$.

## 2. Zeroth Law, Equilibrium, and P-v-T Property Surfaces

Thermodynamic **equilibrium** requires simultaneous **thermal** (uniform $T$), **mechanical** (force balance), **phase** (equal chemical potential across coexisting phases), and **chemical** (zero reaction affinity) equilibrium. The **Zeroth Law** establishes transitivity of thermal equilibrium, justifying empirical thermometry and the absolute Kelvin scale ($T\text{ [K]} = T\,[^\circ\text{C}] + 273.15$).

Projecting a pure substance's continuous $P\text{-}v\text{-}T$ surface onto the $P\text{-}v$, $T\text{-}v$, and $P\text{-}T$ planes defines three primary regions:
- **Subcooled (compressed) liquid:** at fixed $P$, $T < T_{\text{sat}}(P)$ and $v < v_f(T)$. Small liquid compressibility $\kappa_T$ justifies $v \approx v_f(T)$ and $u \approx u_f(T)$, while enthalpy adds the pressure shift $h \approx h_f(T) + v_f(T)\,\{P - P_{\text{sat}}(T)\}$.
- **Saturated liquid–vapor mixture:** bounded by saturated liquid ($x = 0$, subscript $f$) and saturated vapor ($x = 1$, subscript $g$) meeting at the **critical point** $(T_c, P_c, v_c)$ where latent enthalpy $h_{fg} = h_g - h_f = 0$; above $(T_c, P_c)$ lies the **supercritical fluid** region with no discrete meniscus.
- **Superheated vapor:** at fixed $P$, $T > T_{\text{sat}}(P)$ and $v > v_g(P)$ (equivalently $P < P_{\text{sat}}(T)$ at fixed $T$).

## 3. First-Principles Derivation

### A. State Postulate and the Gibbs Phase Rule ($F = C - P + 2$)

Consider a non-reacting heterogeneous system of $C$ chemically distinct components distributed across $\Pi$ coexisting bulk phases (using $\Pi$ for phase count to distinguish from pressure $P$). In each phase $\alpha \in \{1, \dots, \Pi\}$, composition requires $C$ mole fractions constrained by $\sum_{i=1}^{C} x_i^{(\alpha)} = 1$, leaving $(C - 1)$ independent fractions per phase. Adding global temperature $T$ and pressure $P$ yields the total intensive variable count:

$$N_{\text{vars}} = \Pi\,(C - 1) + 2.$$

Thermal, mechanical, and phase equilibrium enforce uniform $(T, P)$ and equal chemical potential $\mu_i^{(\alpha)}(T, P, \{x_j^{(\alpha)}\})$ for every species $i$ across all $\Pi$ phases:

$$\mu_i^{(1)} = \mu_i^{(2)} = \cdots = \mu_i^{(\Pi)}, \qquad i = 1, 2, \dots, C.$$

Each species supplies $(\Pi - 1)$ independent equality equations, giving $N_{\text{eq}} = C\,(\Pi - 1)$ constraints. Subtracting constraints from variables proves the **Gibbs phase rule**:

$$F = N_{\text{vars}} - N_{\text{eq}} = \Pi\,(C - 1) + 2 - C\,(\Pi - 1) = C - \Pi + 2.$$

For a pure substance ($C = 1$):
- **Single phase ($\Pi = 1$):** $F = 2$, recovering the state postulate—$(T, P)$ or $(T, v)$ uniquely fixes the state.
- **Two-phase saturation ($\Pi = 2$):** $F = 1$. Fixing $P$ locks $T = T_{\text{sat}}(P)$ and all saturated properties $(v_f, v_g, h_f, h_g, s_f, s_g)$; fixing the mixture bulk state therefore requires an extensive partition coordinate such as quality $x$ or mixture $v$.
- **Triple point ($\Pi = 3$):** $F = 0$, pinning an invariant $(T_{\text{tp}}, P_{\text{tp}})$.

### B. Lever-Rule Derivation for Two-Phase Quality and Void Fraction

Inside the saturation dome ($C = 1$, $\Pi = 2$), total mass and any extensive property $Y \in \{V, U, H, S\}$ sum additively across saturated liquid ($f$) and vapor ($g$):

$$m = m_f + m_g, \qquad Y = m\,y = m_f\,y_f + m_g\,y_g.$$

Dividing by $m$ and defining mass-weighted **vapor quality** $x \equiv m_g / m$ ($0 \le x \le 1$, with $m_f / m = 1 - x$) gives the lever rule:

$$y = (1 - x)\,y_f + x\,y_g = y_f + x\,y_{fg} \implies x = \frac{y - y_f}{y_g - y_f} = \frac{y - y_f}{y_{fg}}, \qquad \frac{m_g}{m_f} = \frac{x}{1 - x} = \frac{y - y_f}{y_g - y}.$$

By contrast, **vapor volume (void) fraction** $\alpha_g \equiv V_g / V$ weights each phase by its specific volume:

$$\alpha_g = \frac{m_g v_g}{m_f v_f + m_g v_g} = \frac{x\,v_g}{(1 - x)\,v_f + x\,v_g} = \frac{1}{1 + \left(\frac{1 - x}{x}\right)\frac{v_f}{v_g}}.$$

Because $v_g / v_f$ spans $10^2\text{–}10^4$ at subcritical pressures, even a low-quality mixture ($x = 0.05$) has $\alpha_g > 0.90$: liquid occupies tiny volume while vapor fills nearly the whole vessel.

### C. Exact Enthalpy–Internal Energy Identity Across Saturation Domes and Compressed Liquids

Evaluating $h \equiv u + P v$ at saturated vapor ($g$) and saturated liquid ($f$) at fixed $P$ and subtracting yields:

$$h_{fg} = h_g - h_f = (u_g + P v_g) - (u_f + P v_f) = u_{fg} + P\,v_{fg},$$

separating latent heat cleanly into microscopic cohesive energy $u_{fg}$ and vaporization expansion work $P v_{fg}$. For any wet quality $x$:

$$h(P, x) - u(P, x) = (h_f - u_f) + x\,(h_{fg} - u_{fg}) = P\,(v_f + x v_{fg}) = P v,$$

proving exact algebraic consistency between the lever rule and $h = u + P v$. For compressed liquids ($P > P_{\text{sat}}(T)$), integrating $\text{d}h = c_p\,\text{d}T + \left\{v - T(\partial v/\partial T)_P\right\}\text{d}P$ isothermally from $P_{\text{sat}}(T)$ to $P$ gives:

$$h(T, P) - h_f(T) = \int_{P_{\text{sat}}(T)}^{P} v\,(1 - \beta T)\,\text{d}P' \approx v_f(T)\,\{P - P_{\text{sat}}(T)\},$$

since away from $T_c$, liquid thermal expansivity satisfies $\beta T \ll 1$ and $v \approx v_f(T)$, while $u(T, P) \approx u_f(T)$ varies minimally with pressure.

## Quantitative Scaling & Regime Comparison

| Region | $\Pi$ & DOF ($F$) | Independent Pair | Governing Property Law | Primary Approximation Error |
| --- | --- | --- | --- | --- |
| Subcooled liquid | $\Pi = 1$, $F = 2$ | $(T, P)$ | $v \approx v_f(T)$, $h \approx h_f(T) + v_f \Delta P$ | Omitting $v_f \Delta P$ at high $\Delta P$ |
| Wet mixture ($0 < x < 1$) | $\Pi = 2$, $F = 1$ + $x$ | $(P, v)$, $(P, x)$, $(T, v)$ | $y = y_f + x y_{fg}$; $h_{fg} = u_{fg} + P v_{fg}$ | Treating $(T, P)$ as independent; confusing $\alpha_g$ with $x$ |
| Near-critical fluid | $\Pi \to 1$, $F = 2$ | $(T, v)$ preferred | $h_{fg} \to 0$, $v_{fg} \to 0$, $\kappa_T \to \infty$ | Linear interpolation breaks near $c_p$ peak |
| Superheated vapor | $\Pi = 1$, $F = 2$ | $(T, P)$, $(P, h)$, $(P, s)$ | Single-phase linear/bilinear interpolation | Interpolating across $T_{\text{sat}}(P)$ |
| Triple coexistence | $\Pi = 3$, $F = 0$ | Invariant $(T_{\text{tp}}, P_{\text{tp}})$ | Three-phase mass split $y = \sum x_\alpha y_\alpha$ | Applying binary lever rule with solid present |

## 4. Worked Example: Synthetic Fluid `SynthFluid-1` Two-Phase and Superheated State Evaluation

Consider synthetic fluid `SynthFluid-1` at $P = 0.600\text{ MPa}$:
- Saturation: $T_{\text{sat}} = 432.0\text{ K}$, $v_f = 0.00110\text{ m}^3/\text{kg}$, $v_g = 0.3157\text{ m}^3/\text{kg}$, $h_f = 670.4\text{ kJ/kg}$, $h_{fg} = 2086.0\text{ kJ/kg}$, $s_f = 1.931\text{ kJ/(kg}\cdot\text{K)}$, $s_g = 6.760\text{ kJ/(kg}\cdot\text{K)}$.
- Superheated vapor at $0.600\text{ MPa}$: $h(480.0\text{ K}) = 2860.0\text{ kJ/kg}$, $v(480.0\text{ K}) = 0.3600\text{ m}^3/\text{kg}$; $h(520.0\text{ K}) = 2948.0\text{ kJ/kg}$, $v(520.0\text{ K}) = 0.3960\text{ m}^3/\text{kg}$.

**Part A (Wet Mixture):** A rigid tank ($V = 0.250\text{ m}^3$) holds $m = 2.00\text{ kg}$ at $P = 0.600\text{ MPa}$:
1. $v = 0.250 / 2.00 = 0.1250\text{ m}^3/\text{kg}$. Since $v_f < 0.1250 < v_g$, the mixture is saturated at $T = 432.0\text{ K}$.
2. Quality and void fraction:
   $$x = \frac{0.1250 - 0.00110}{0.3157 - 0.00110} = \frac{0.1239}{0.3146} = 0.3938, \qquad \alpha_g = \frac{0.3938 \times 0.3157}{0.1250} = 0.9947.$$
3. Enthalpy, entropy, and internal energy ($u = h - P v$):
   $$h = 670.4 + 0.3938(2086.0) = 1491.9\text{ kJ/kg}, \qquad s = 1.931 + 0.3938(6.760 - 1.931) = 3.833\text{ kJ/(kg}\cdot\text{K)},$$
   $$u = 1491.9 - (600.0\text{ kPa})(0.1250\text{ m}^3/\text{kg}) = 1491.9 - 75.0 = 1416.9\text{ kJ/kg}.$$
   Vaporization expansion work $P v_{fg} = 600.0 \times 0.3146 = 188.8\text{ kJ/kg}$ ($9.05\%$ of $h_{fg}$), leaving $u_{fg} = 1897.2\text{ kJ/kg}$.

**Part B (Superheated Interpolation):** At $0.600\text{ MPa}$, $T = 495.0\text{ K}$, weight $w = (495.0 - 480.0)/(520.0 - 480.0) = 0.375$ gives:

$$h(495.0\text{ K}) \approx 2860.0 + 0.375(2948.0 - 2860.0) = 2893.0\text{ kJ/kg}.$$

## 5. Model Breakdown & Engineering Confounders

Simple compressible $P\text{-}v\text{-}T$ surfaces break down under four confounders:
1. **Metastable non-equilibrium:** Rapid depressurization or heating produces superheated liquid or subcooled Wilson-line vapor before nucleation flashes.
2. **Dissolved non-condensable gases:** Adding air raises $C = 2$ ($F = 2$ in two phases), depressing vapor partial pressure below pure-fluid $T_{\text{sat}}(P_{\text{total}})$.
3. **Capillary curvature:** In micro-droplets or pores of radius $r$, Young–Laplace jumps $\Delta P = 2\sigma / r$ shift equilibrium vapor pressure via the Kelvin equation.
4. **Interpolation across saturation or critical peaks:** Divergent $\kappa_T, c_p$ near $(T_c, P_c)$ and discontinuous slope jumps at $T_{\text{sat}}(P)$ invalidate linear interpolation.

All fluids and tables are synthetic teaching models; no boiler inspection criteria, pressure-relief sizing, ASME code compliance, or plant operating procedures are provided.
