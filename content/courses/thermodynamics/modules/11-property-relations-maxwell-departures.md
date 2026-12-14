# Thermodynamic Property Relations: Maxwell Relations, Clapeyron, Joule-Thomson, and Departures

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical calorimetry, cryogenic plant, or pipeline operating claims.

## 1. Thermodynamic Potentials and the Four Maxwell Relations

How do engineers determine changes in unmeasurable properties such as entropy $s$, internal energy $u$, and enthalpy $h$ strictly from measurable $P\text{-}v\text{-}T$ and $c_p$ data? The answer lies in exact differentials of the four fundamental thermodynamic potentials—internal energy $u$, enthalpy $h = u + Pv$, **Helmholtz free energy** $a = u - Ts$, and **Gibbs free energy** $g = h - Ts$:

$$\text{d}u = T\,\text{d}s - P\,\text{d}v, \qquad \text{d}h = T\,\text{d}s + v\,\text{d}P,$$

$$\text{d}a = -s\,\text{d}T - P\,\text{d}v, \qquad \text{d}g = -s\,\text{d}T + v\,\text{d}P.$$

Because each potential is a smooth state function ($z(x, y)$ with $\text{d}z = M\,\text{d}x + N\,\text{d}y$), Euler's reciprocity theorem requires $\left(\frac{\partial M}{\partial y}\right)_x = \left(\frac{\partial N}{\partial x}\right)_y$. Applying this exactness condition to the four Gibbsian equations yields the four **Maxwell relations**:

1. $\left(\frac{\partial T}{\partial v}\right)_s = -\left(\frac{\partial P}{\partial s}\right)_v$ (from $\text{d}u$)
2. $\left(\frac{\partial T}{\partial P}\right)_s = \left(\frac{\partial v}{\partial s}\right)_P$ (from $\text{d}h$)
3. $\left(\frac{\partial s}{\partial v}\right)_T = \left(\frac{\partial P}{\partial T}\right)_v$ (from $\text{d}a$)
4. $\left(\frac{\partial s}{\partial P}\right)_T = -\left(\frac{\partial v}{\partial T}\right)_P$ (from $\text{d}g$)

Maxwell relations 3 and 4 are exceptionally powerful because they convert isothermal entropy derivatives directly into measurable $P\text{-}v\text{-}T$ slopes!

## 2. The Clapeyron and Clausius-Clapeyron Equations

Across a two-phase coexistence boundary ($T = T_{\text{sat}}(P)$), pressure and temperature are not independent; along the saturation curve, $g_f(T, P) = g_g(T, P)$, so $\text{d}g_f = \text{d}g_g$ implies $-s_f\,\text{d}T + v_f\,\text{d}P_{\text{sat}} = -s_g\,\text{d}T + v_g\,\text{d}P_{\text{sat}}$. Rearranging gives the exact **Clapeyron equation**:

$$\left(\frac{\text{d}P}{\text{d}T}\right)_{\text{sat}} = \frac{s_g - s_f}{v_g - v_f} = \frac{h_{fg}}{T\,v_{fg}}.$$

Notice that the Clapeyron equation applies to *every* two-phase boundary (liquid–vapor, solid–liquid, solid–vapor) with zero ideal-gas assumptions! Far below the critical point along a liquid–vapor or solid–vapor curve, $v_g \gg v_f$ and the vapor approximates an ideal gas ($v_g \approx R_{\text{spec}} T / P$). Substituting these two approximations produces the **Clausius–Clapeyron equation**:

$$\frac{\text{d}(\ln P_{\text{sat}})}{\text{d}T} = \frac{h_{fg}}{R_{\text{spec}} T^2} \implies \ln\!\left(\frac{P_2}{P_1}\right) \approx -\frac{h_{fg}}{R_{\text{spec}}} \left(\frac{1}{T_2} - \frac{1}{T_1}\right) \quad \text{(constant } h_{fg}\text{)}.$$

## 3. General Relations for du, dh, ds, and the Joule-Thomson Coefficient

Using Maxwell relation 4 in $\text{d}h = T\,\text{d}s + v\,\text{d}P$ alongside $\text{d}s = \left(\frac{\partial s}{\partial T}\right)_P \text{d}T + \left(\frac{\partial s}{\partial P}\right)_T \text{d}P$ and $c_p = T\left(\frac{\partial s}{\partial T}\right)_P$ gives exact general differential relations for any simple compressible fluid:

$$\text{d}h = c_p\,\text{d}T + \left[v - T\left(\frac{\partial v}{\partial T}\right)_P\right]\text{d}P, \qquad \text{d}s = c_p \frac{\text{d}T}{T} - \left(\frac{\partial v}{\partial T}\right)_P \text{d}P.$$

The bracketed pressure coefficient governs the **Joule–Thomson coefficient** $\mu_{\text{JT}} \equiv \left(\frac{\partial T}{\partial P}\right)_h$, which predicts whether an isenthalpic throttling expansion cools ($\mu_{\text{JT}} > 0$, temperature drops as $P$ drops) or warms ($\mu_{\text{JT}} < 0$, temperature rises as $P$ drops):

$$\mu_{\text{JT}} = \left(\frac{\partial T}{\partial P}\right)_h = -\frac{1}{c_p}\left(\frac{\partial h}{\partial P}\right)_T = \frac{1}{c_p}\left[T\left(\frac{\partial v}{\partial T}\right)_P - v\right].$$

For an ideal gas, $v = R_{\text{spec}} T / P \implies T(\partial v/\partial T)_P - v = 0$, so $\mu_{\text{JT}} = 0$ identically! Real gases cross from heating to cooling at the **inversion curve** where $T(\partial v/\partial T)_P = v$.

Furthermore, integrating pressure effects at constant temperature $T$ from an ideal-gas reference ($P \to 0$) to real state $(T, P)$ defines **enthalpy and entropy departure functions** ($h^* - h$ and $s^* - s$), enabling real-gas cycle calculations from a cubic EOS or generalized Lee–Kesler charts:

$$h(T, P) - h^*(T) = \int_0^P \left[v - T\left(\frac{\partial v}{\partial T}\right)_{P'}\right]\text{d}P', \qquad s(T, P) - s^*(T, P) = -\int_0^P \left[\left(\frac{\partial v}{\partial T}\right)_{P'} - \frac{R_{\text{spec}}}{P'}\right]\text{d}P'.$$

## 4. Worked Example: Clapeyron Slope and Clausius-Clapeyron Saturation Check (`SynthFluid-11`)

Consider synthetic fluid `SynthFluid-11` ($M = 40.0\text{ kg/kmol}$, so $R_{\text{spec}} = 8.31446 / 40.0 = 0.20786\text{ kJ/(kg}\cdot\text{K)}$) at $T_1 = 350.0\text{ K}$, where saturation pressure is $P_1 = 220.0\text{ kPa}$, latent enthalpy is $h_{fg} = 310.0\text{ kJ/kg}$, $v_f = 0.00120\text{ m}^3/\text{kg}$, and $v_g = 0.3180\text{ m}^3/\text{kg}$.

1. **Exact Clapeyron slope at $350.0\text{ K}$:**
   $$\left(\frac{\text{d}P}{\text{d}T}\right)_{\text{sat}} = \frac{h_{fg}}{T_1(v_g - v_f)} = \frac{310.0}{350.0(0.3180 - 0.00120)} = \frac{310.0}{110.88} = 2.7958\text{ kPa/K}.$$
2. **Clausius–Clapeyron estimate of $P_{\text{sat}}$ at $T_2 = 365.0\text{ K}$ (assuming constant $h_{fg}$):**
   $$\ln\!\left(\frac{P_2}{220.0}\right) = -\frac{310.0}{0.20786}\left(\frac{1}{365.0} - \frac{1}{350.0}\right) = -1491.38(-1.17417 \times 10^{-4}) = +0.17511,$$
   giving $P_2 = 220.0 \exp(0.17511) = 262.10\text{ kPa}$.
3. **Joule–Thomson check for a synthetic virial gas:** Suppose a gas obeys $v = \frac{R_{\text{spec}} T}{P} + B(T)$ with $c_p = 1.040\text{ kJ/(kg}\cdot\text{K)}$, $B(300\text{ K}) = -0.00150\text{ m}^3/\text{kg}$, and $\text{d}B/\text{d}T = +1.20 \times 10^{-5}\text{ m}^3/(\text{kg}\cdot\text{K})$. Then:
   $$\mu_{\text{JT}} = \frac{1}{c_p}\left[T\frac{\text{d}B}{\text{d}T} - B(T)\right] = \frac{300.0(1.20 \times 10^{-5}) - (-0.00150)}{1.040} = \frac{0.00510}{1.040} = +4.904 \times 10^{-3}\text{ K/kPa}.$$
   Since $\mu_{\text{JT}} > 0$, throttling by $\Delta P = -500\text{ kPa}$ produces an initial cooling trend of roughly $-2.45\text{ K}$.

## 5. Model Boundaries and Non-Operational Scope

Clausius–Clapeyron fails near the critical point where $v_g \to v_f$ and $h_{fg} \to 0$; always use the full Clapeyron equation or EOS fugacity equality near $T_c$. Departure integrals require accurate derivatives $(\partial v/\partial T)_P$ or $(\partial P/\partial T)_v$ across the entire density range. All constants above are synthetic teaching inputs with no liquefaction plant or cryogenic operating procedures.
