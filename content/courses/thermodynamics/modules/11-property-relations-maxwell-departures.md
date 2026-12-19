# Thermodynamic Property Relations: Maxwell Relations, Clapeyron, Joule-Thomson, and Departures

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical calorimetry, cryogenic plant, or pipeline operating claims.

## 1. Measuring Unobservable Properties from $P\text{-}v\text{-}T$ Data

Engineers cannot build a direct "entropy meter" or "internal energy gauge." Instead, thermodynamic property tables and real-gas simulators reconstruct $s$, $u$, $h$, $c_p$, and $c_v$ everywhere in the $(T, P)$ or $(T, v)$ plane strictly from measurable $P\text{-}v\text{-}T$ equation-of-state slopes combined with low-pressure ideal-gas heat capacity $c_p^*(T)$. The mathematical bridge connecting unmeasurable entropy derivatives to measurable $P\text{-}v\text{-}T$ derivatives consists of the **four thermodynamic potentials**, **Maxwell relations**, **Clapeyron phase slopes**, and **departure functions**.

## 2. First-Principles Derivation

### A. Legendre Transformations ($u \to h, a, g$) and All Four Maxwell Relations

Starting from the fundamental Gibbs relation for specific internal energy $u(s, v)$ of a simple compressible pure substance:

$$\text{d}u = T\,\text{d}s - P\,\text{d}v \implies T = \left(\frac{\partial u}{\partial s}\right)_v, \qquad -P = \left(\frac{\partial u}{\partial v}\right)_s.$$

Its natural independent variables $(s, v)$ are inconvenient experimentally because entropy $s$ cannot be controlled directly. A **Legendre transformation** swaps an extensive variable $x$ for its conjugate slope $p = \partial u / \partial x$ by subtracting the product $p\,x$, preserving complete thermodynamic information without loss:
1. **Enthalpy** $h(s, P) \equiv u - (-P)\,v = u + P v$:
   $$\text{d}h = \text{d}u + P\,\text{d}v + v\,\text{d}P = T\,\text{d}s + v\,\text{d}P.$$
2. **Helmholtz free energy** $a(T, v) \equiv u - T s$:
   $$\text{d}a = \text{d}u - T\,\text{d}s - s\,\text{d}T = -s\,\text{d}T - P\,\text{d}v.$$
3. **Gibbs free energy** $g(T, P) \equiv u + P v - T s = h - T s$:
   $$\text{d}g = \text{d}h - T\,\text{d}s - s\,\text{d}T = -s\,\text{d}T + v\,\text{d}P.$$

Because each potential $\Phi(x, y)$ with $\text{d}\Phi = M\,\text{d}x + N\,\text{d}y$ is a twice-differentiable exact state function, **Schwarz's (Euler's) mixed-partial symmetry** requires $\frac{\partial^2 \Phi}{\partial y\,\partial x} = \frac{\partial^2 \Phi}{\partial x\,\partial y}$, i.e., $\left(\frac{\partial M}{\partial y}\right)_x = \left(\frac{\partial N}{\partial x}\right)_y$. Applying reciprocity to all four potentials proves the **four Maxwell relations**:

$$\text{(1 from } u\text{):}\quad \left(\frac{\partial T}{\partial v}\right)_s = -\left(\frac{\partial P}{\partial s}\right)_v, \qquad \text{(2 from } h\text{):}\quad \left(\frac{\partial T}{\partial P}\right)_s = \left(\frac{\partial v}{\partial s}\right)_P,$$

$$\text{(3 from } a\text{):}\quad \left(\frac{\partial s}{\partial v}\right)_T = \left(\frac{\partial P}{\partial T}\right)_v, \qquad \text{(4 from } g\text{):}\quad \left(\frac{\partial s}{\partial P}\right)_T = -\left(\frac{\partial v}{\partial T}\right)_P.$$

Maxwell relations (3) and (4) eliminate entropy completely from isothermal state derivatives, replacing $(\partial s / \partial v)_T$ and $(\partial s / \partial P)_T$ with pure $P\text{-}v\text{-}T$ slopes.

### B. Exact Clapeyron Equation and Clausius–Clapeyron Integration

Along any two-phase coexistence curve $P = P_{\text{sat}}(T)$ separating phases $\alpha$ and $\beta$ (such as saturated liquid $f$ and saturated vapor $g$), phase equilibrium requires identical specific Gibbs free energy $g_f(T, P_{\text{sat}}) = g_g(T, P_{\text{sat}})$. Moving infinitesimally along the saturation curve by $(\text{d}T, \text{d}P_{\text{sat}})$ maintains $\text{d}g_f = \text{d}g_g$:

$$-s_f\,\text{d}T + v_f\,\text{d}P_{\text{sat}} = -s_g\,\text{d}T + v_g\,\text{d}P_{\text{sat}} \implies (v_g - v_f)\,\text{d}P_{\text{sat}} = (s_g - s_f)\,\text{d}T.$$

Because phase change occurs reversibly at constant $T$ and $P$, $s_g - s_f = h_{fg} / T$, yielding the exact **Clapeyron equation**:

$$\left(\frac{\text{d}P}{\text{d}T}\right)_{\text{sat}} = \frac{s_g - s_f}{v_g - v_f} = \frac{h_{fg}}{T\,v_{fg}}.$$

Clapeyron's relation is exact along liquid–vapor, solid–vapor, and solid–liquid curves (explaining why ice melts at lower $T$ under pressure since $v_{\text{liquid}} < v_{\text{ice}} \implies \text{d}P/\text{d}T < 0$). Far below the critical point along a liquid–vapor or solid–vapor curve, two simplifying assumptions hold: (i) $v_f \ll v_g$, so $v_{fg} \approx v_g$, and (ii) the vapor is dilute enough to obey the ideal gas law $v_g \approx R_{\text{spec}} T / P_{\text{sat}}$. Substituting both converts Clapeyron into the **Clausius–Clapeyron differential equation**:

$$\frac{\text{d}P_{\text{sat}}}{\text{d}T} \approx \frac{h_{fg}\,P_{\text{sat}}}{R_{\text{spec}} T^2} \implies \frac{\text{d}(\ln P_{\text{sat}})}{\text{d}T} = \frac{h_{fg}}{R_{\text{spec}} T^2}.$$

Integrating between $(T_1, P_1)$ and $(T_2, P_2)$ across a narrow temperature span where latent heat $h_{fg}$ is nearly constant yields:

$$\ln\!\left(\frac{P_2}{P_1}\right) \approx -\frac{h_{fg}}{R_{\text{spec}}} \left(\frac{1}{T_2} - \frac{1}{T_1}\right).$$

### C. General $\text{d}h, \text{d}s$, Joule–Thomson Coefficient $\mu_{\text{JT}}$, and Inversion Curve

Expand $s(T, P)$ in total differential form and substitute $c_p = T(\partial s / \partial T)_P$ together with Maxwell relation (4) $(\partial s / \partial P)_T = -(\partial v / \partial T)_P$:

$$\text{d}s = \left(\frac{\partial s}{\partial T}\right)_P \text{d}T + \left(\frac{\partial s}{\partial P}\right)_T \text{d}P = c_p\,\frac{\text{d}T}{T} - \left(\frac{\partial v}{\partial T}\right)_P \text{d}P.$$

Substituting $\text{d}s$ into $\text{d}h = T\,\text{d}s + v\,\text{d}P$ yields the exact general enthalpy differential for any simple compressible fluid:

$$\text{d}h = c_p\,\text{d}T + \left\{v - T\left(\frac{\partial v}{\partial T}\right)_P\right\}\text{d}P.$$

Setting $\text{d}h = 0$ (isenthalpic throttling) and solving for $\left(\frac{\partial T}{\partial P}\right)_h$ derives the **Joule–Thomson coefficient** $\mu_{\text{JT}}$:

$$\mu_{\text{JT}} \equiv \left(\frac{\partial T}{\partial P}\right)_h = -\frac{1}{c_p}\left(\frac{\partial h}{\partial P}\right)_T = \frac{1}{c_p}\left\{T\left(\frac{\partial v}{\partial T}\right)_P - v\right\}.$$

For an **ideal gas**, $v = R_{\text{spec}} T / P \implies T(\partial v/\partial T)_P - v = 0$, proving $\mu_{\text{JT}} = 0$ identically. For real gases, throttling ($\Delta P < 0$) cools the fluid when $\mu_{\text{JT}} > 0$ and warms it when $\mu_{\text{JT}} < 0$; the boundary $\mu_{\text{JT}} = 0$ defines the **Joule–Thomson inversion curve** where $T(\partial \bar{v}/\partial T)_P = \bar{v}$. Applying the cyclic derivative rule $(\partial \bar{v}/\partial T)_P = -(\partial P/\partial T)_{\bar{v}} / (\partial P/\partial \bar{v})_T$ to the van der Waals EOS $P = \frac{R_u T}{\bar{v} - b} - \frac{a}{\bar{v}^2}$ gives:

$$T\,\frac{R_u / (\bar{v} - b)}{R_u T / (\bar{v} - b)^2 - 2a/\bar{v}^3} = \bar{v} \implies \frac{2a}{\bar{v}^2} = R_u T \left\{\frac{\bar{v}}{(\bar{v} - b)^2} - \frac{1}{\bar{v} - b}\right\} = \frac{R_u T\,b}{(\bar{v} - b)^2}.$$

Solving for the local inversion temperature $T_{\text{inv}}(\bar{v})$ and substituting $a/(b R_u) = \frac{27}{8} T_c$ gives the exact van der Waals inversion locus and maximum inversion ceiling ($\bar{v} \to \infty$):

$$T_{\text{inv}}(\bar{v}) = \frac{2a}{b R_u}\left(1 - \frac{b}{\bar{v}}\right)^2 = \frac{27}{4}\,T_c\left(1 - \frac{b}{\bar{v}}\right)^2, \qquad T_{\text{inv,max}} = \frac{27}{4}\,T_c = 6.75\,T_c.$$

Thus gases like hydrogen ($T_c \approx 33\text{ K}$, $T_{\text{inv,max}} \approx 202\text{ K}$) and helium warm upon room-temperature throttling and must be precooled below $T_{\text{inv,max}}$ before Joule–Thomson liquefaction works!

Finally, integrating the pressure terms in $\text{d}h$ and $\text{d}s$ isothermally from the ideal-gas zero-pressure reference ($P' \to 0$) to $(T, P)$ defines **enthalpy and entropy departure functions**:

$$h(T, P) - h^*(T) = \int_0^P \left\{v - T\left(\frac{\partial v}{\partial T}\right)_{P'}\right\}\text{d}P', \qquad s(T, P) - s^*(T, P) = -\int_0^P \left\{\left(\frac{\partial v}{\partial T}\right)_{P'} - \frac{R_{\text{spec}}}{P'}\right\}\text{d}P'.$$

## Quantitative Scaling & Regime Comparison

| Thermodynamic Relation | Exact vs. Approximate | Required Inputs | Physical Prediction | Failure / Crossover Boundary |
| --- | --- | --- | --- | --- |
| Four Maxwell relations | Exact (simple compressible) | Smooth $P\text{-}v\text{-}T$ surface | Maps $(\partial s/\partial P)_T, (\partial s/\partial v)_T$ | Non-equilibrium or extra work modes |
| Clapeyron equation | Exact along any 2-phase curve | $h_{fg}, T, v_f, v_g$ | Exact $(\text{d}P/\text{d}T)_{\text{sat}}$ slope | Critical point ($0/0$ limit) |
| Clausius–Clapeyron | Approximate ($v_f \ll v_g$, ideal $v_g$) | $h_{fg}, R_{\text{spec}}, (T_1, P_1)$ | Exponential $\ln P_{\text{sat}}$ vs. $1/T$ | Fails as $T \to T_c$ ($Z_g \neq 1$, $v_f \not\ll v_g$) |
| Joule–Thomson $\mu_{\text{JT}}$ | Exact for isenthalpic flow | $c_p, v, (\partial v/\partial T)_P$ | Throttling cooling ($\mu_{\text{JT}} > 0$) vs. warming | Zero at inversion locus $T(\partial v/\partial T)_P = v$ |
| Departure integrals | Exact for given EOS | $P(T, v)$ or $Z(T_r, P_r, \omega)$ | Real-gas $\Delta h, \Delta s$ across dense states | Sensitive to EOS $(\partial Z/\partial T_r)_{P_r}$ accuracy |

## 4. Worked Example: Clapeyron Slope, Clausius–Clapeyron, and Virial Joule–Thomson (`SynthFluid-11`)

Consider synthetic fluid `SynthFluid-11` ($M = 40.0\text{ kg/kmol}$, so $R_{\text{spec}} = 8.31446 / 40.0 = 0.20786\text{ kJ/(kg}\cdot\text{K)}$) at $T_1 = 350.0\text{ K}$, where saturation pressure is $P_1 = 220.0\text{ kPa}$, latent enthalpy is $h_{fg} = 310.0\text{ kJ/kg}$, $v_f = 0.00120\text{ m}^3/\text{kg}$, and $v_g = 0.3180\text{ m}^3/\text{kg}$.

1. **Exact Clapeyron slope at $350.0\text{ K}$:**
   $$\left(\frac{\text{d}P}{\text{d}T}\right)_{\text{sat}} = \frac{h_{fg}}{T_1\,(v_g - v_f)} = \frac{310.0}{350.0(0.3180 - 0.00120)} = \frac{310.0}{110.88} = 2.7958\text{ kPa/K}.$$
2. **Clausius–Clapeyron estimate of $P_{\text{sat}}$ at $T_2 = 365.0\text{ K}$ (assuming constant $h_{fg}$):**
   $$\ln\!\left(\frac{P_2}{220.0}\right) = -\frac{310.0}{0.20786}\left(\frac{1}{365.0} - \frac{1}{350.0}\right) = -1491.38(-1.17417 \times 10^{-4}) = +0.17511,$$
   giving $P_2 = 220.0 \exp(0.17511) = 262.10\text{ kPa}$.
3. **Joule–Thomson check for a synthetic virial gas:** Suppose a gas obeys $v = \frac{R_{\text{spec}} T}{P} + B(T)$ with $c_p = 1.040\text{ kJ/(kg}\cdot\text{K)}$, $B(300\text{ K}) = -0.00150\text{ m}^3/\text{kg}$, and $\text{d}B/\text{d}T = +1.20 \times 10^{-5}\text{ m}^3/(\text{kg}\cdot\text{K})$. Then:
   $$\mu_{\text{JT}} = \frac{1}{c_p}\left\{T\frac{\text{d}B}{\text{d}T} - B(T)\right\} = \frac{300.0(1.20 \times 10^{-5}) - (-0.00150)}{1.040} = \frac{0.00510}{1.040} = +4.904 \times 10^{-3}\text{ K/kPa}.$$
   Since $\mu_{\text{JT}} > 0$, throttling by $\Delta P = -500\text{ kPa}$ produces an initial cooling trend of roughly $-2.45\text{ K}$.

## 5. Model Breakdown & Engineering Confounders

Property-relation derivations break down or amplify measurement errors under four subtle confounders:
1. **Clausius–Clapeyron drift near $T_c$:** As $T \to T_c$, $h_{fg}(T)$ plunges toward zero while vapor compressibility $Z_g$ drops from $1$ toward $0.28$; extrapolating constant-$h_{fg}$ Clausius–Clapeyron across wide temperature spans produces large vapor-pressure errors compared with full Clapeyron or Antoine/Wagner correlations.
2. **Numerical differentiation noise in $\mu_{\text{JT}}$:** Because $\mu_{\text{JT}} \propto T(\partial v/\partial T)_P - v$ subtracts two nearly equal terms near the inversion curve, tiny $0.2\%$ errors in EOS thermal expansion slopes can flip the *predicted sign* of throttling temperature change!
3. **Integrating departure paths across phase boundaries:** The pressure-explicit integral $\int_0^P [v - T(\partial v/\partial T)_P]\,\text{d}P'$ breaks down if the isotherm crosses a liquid–vapor phase jump; volume-explicit Helmholtz departures (using $\int_\infty^v [T(\partial P/\partial T)_v - P]\,\text{d}v'$) or fugacity matching must be used instead.
4. **Additional work modes:** In magnetic, dielectric, or strained solid systems, extra conjugate pairs ($B\,\text{d}M$, $\sigma\,\text{d}\epsilon$) enter $\text{d}u$, expanding the Legendre potential family and adding coupled Maxwell cross-derivatives.

All constants above are synthetic teaching inputs with no liquefaction plant, calorimetry calibration, or cryogenic operating procedures.
