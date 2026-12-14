# Ideal Gas vs. Real-Gas Compressibility Factor (Z), van der Waals, and Cubic EOS Bounds

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical plant, cylinder-filling, or pipeline operating claims.

## 1. Ideal Gas Limit and Its Breakdown

At sufficiently low reduced pressure ($P_r = P/P_c \ll 1$) and elevated reduced temperature ($T_r = T/T_c \gtrsim 2$), intermolecular attraction and finite molecular excluded volume contribute negligibly compared with thermal translational kinetic energy. Under these limits, a pure gas obeys the **ideal gas equation of state**:

$$P v = R_u \frac{T}{M} = R_{\text{spec}} T, \qquad P V = N R_u T = m R_{\text{spec}} T,$$

where $R_u = 8.31446\text{ kJ/(kmol}\cdot\text{K)}$ is the universal gas constant, $M$ is molar mass in $\text{kg/kmol}$, and $R_{\text{spec}} = R_u / M$ is the specific gas constant. Because internal energy of an ideal gas depends exclusively on temperature ($u = u(T)$), enthalpy $h(T) = u(T) + R_{\text{spec}} T$ also depends solely on temperature, and constant-pressure and constant-volume specific heats satisfy Mayer's relation $c_p(T) - c_v(T) = R_{\text{spec}}$.

When pressures approach a significant fraction of the critical pressure $P_c$ or temperatures approach $T_c$, the ideal gas model fails in two competing directions:
1. **Attractive intermolecular forces** pull neighboring molecules inward, reducing wall collision momentum and lowering pressure below the ideal prediction ($Z < 1$).
2. **Short-range repulsive cores** reduce the free volume accessible to molecular centers, amplifying collision frequency and pushing pressure above the ideal prediction ($Z > 1$) at very high density or elevated $T_r$.

## 2. Compressibility Factor and Principle of Corresponding States

The **compressibility factor** $Z$ quantifies departure from ideal-gas behavior multiplicatively:

$$Z = \frac{P v}{R_{\text{spec}} T} = \frac{v_{\text{actual}}}{v_{\text{ideal}}(T, P)}.$$

For an ideal gas, $Z = 1$ identically. When $Z < 1$, attractive forces dominate and the gas is more compressible (smaller specific volume) than an ideal gas at the same $(T, P)$; when $Z > 1$, repulsive volume exclusion dominates and the gas occupies more volume than the ideal prediction.

Van der Waals' **principle of corresponding states** observes that fluids scaled by their critical coordinates $(T_c, P_c)$—defining **reduced temperature** $T_r = T/T_c$ and **reduced pressure** $P_r = P/P_c$—exhibit approximately universal $Z(T_r, P_r)$ surfaces, especially among simple spherical nonpolar molecules. When specific volume $v$ is unknown (making $v_r = v/v_c$ unavailable), engineers use the **pseudo-reduced specific volume** $v_R' = \frac{P_c v}{R_{\text{spec}} T_c}$ so that $Z = \frac{P_r v_R'}{T_r}$. Three-parameter correlations add Pitzer's **acentric factor** $\omega = -\log_{10}(P_{r,\text{sat}}|_{T_r=0.7}) - 1$ to capture molecular nonsphericity and polarity:

$$Z(T_r, P_r, \omega) \approx Z^{(0)}(T_r, P_r) + \omega\,Z^{(1)}(T_r, P_r).$$

## 3. Cubic Equations of State: van der Waals, Redlich-Kwong, and Peng-Robinson

Analytical **cubic equations of state** represent both vapor and liquid branches with parameters fitted to critical conditions $(\partial P/\partial v)_{T_c} = 0$ and $(\partial^2 P/\partial v^2)_{T_c} = 0$:

1. **van der Waals (vdW) EOS:**
   $$P = \frac{R_u T}{\bar{v} - b} - \frac{a}{\bar{v}^2}, \qquad a = \frac{27 R_u^2 T_c^2}{64 P_c}, \qquad b = \frac{R_u T_c}{8 P_c},$$
   where $\bar{v}$ is molar volume ($\text{m}^3/\text{kmol}$). Here $b$ corrects for excluded molecular covolume and $a/\bar{v}^2$ accounts for mean-field attraction. Although conceptually foundational, vdW forces a fixed critical compressibility $Z_c = 3/8 = 0.375$, overpredicting $Z_c \approx 0.27\text{–}0.29$ for most real fluids.
2. **Redlich-Kwong (RK) EOS:** improves the temperature dependence of attraction via $a/\!\left[T^{1/2}\bar{v}(\bar{v}+b)\right]$ with $a = 0.42748\,R_u^2 T_c^{2.5}/P_c$ and $b = 0.08664\,R_u T_c / P_c$, yielding $Z_c = 1/3 \approx 0.333$.
3. **Peng-Robinson (PR) EOS:** introduces $\alpha(T_r, \omega)$ and a modified denominator $\bar{v}(\bar{v}+b) + b(\bar{v}-b)$:
   $$P = \frac{R_u T}{\bar{v} - b} - \frac{a(T)}{\bar{v}(\bar{v} + b) + b(\bar{v} - b)}, \qquad a(T_c) = 0.45724 \frac{R_u^2 T_c^2}{P_c}, \quad b = 0.07780 \frac{R_u T_c}{P_c},$$
   achieving $Z_c = 0.307$ and sharper vapor-pressure and liquid-density predictions across hydrocarbons and nonpolar synthetic gases.

Note a crucial mathematical behavior below $T_c$: solving a cubic EOS for $\bar{v}$ at a given $(T, P)$ produces three real roots. The largest root represents vapor, the smallest root represents liquid, and the intermediate root has $(\partial P/\partial \bar{v})_T > 0$—thermodynamically unstable! Selecting the physically stable phase requires matching chemical potential (Maxwell equal-area rule).

## 4. Worked Example: Synthetic Gas `SynthGas-2` Real-Gas vs. Ideal Comparison

Consider a synthetic nonpolar gas `SynthGas-2` with $M = 32.00\text{ kg/kmol}$, $T_c = 200.0\text{ K}$, and $P_c = 5.00\text{ MPa}$, held at $T = 260.0\text{ K}$ and molar volume $\bar{v} = 0.320\text{ m}^3/\text{kmol}$ (so $R_u = 8.31446\text{ kPa}\cdot\text{m}^3/(\text{kmol}\cdot\text{K})$).

1. **Ideal-gas pressure prediction:**
   $$P_{\text{ideal}} = \frac{R_u T}{\bar{v}} = \frac{8.31446 \times 260.0}{0.320} = 6755.5\text{ kPa} = 6.7555\text{ MPa}.$$
2. **van der Waals constants:**
   $$a = \frac{27 (8.31446)^2 (200.0)^2}{64 (5000.0)} = 233.32\text{ kPa}\cdot\text{m}^6/\text{kmol}^2, \qquad b = \frac{8.31446 \times 200.0}{8 (5000.0)} = 0.041572\text{ m}^3/\text{kmol}.$$
3. **van der Waals pressure and compressibility factor:**
   $$P_{\text{vdW}} = \frac{8.31446 \times 260.0}{0.320 - 0.041572} - \frac{233.32}{(0.320)^2} = 7764.3 - 2278.5 = 5485.8\text{ kPa} = 5.4858\text{ MPa}.$$
   Comparing pressures at the same $(T, \bar{v})$, the ideal gas overpredicts pressure by $+23.1\%$! The corresponding compressibility factor under the vdW state is:
   $$Z_{\text{vdW}} = \frac{P_{\text{vdW}} \bar{v}}{R_u T} = \frac{5485.8 \times 0.320}{8.31446 \times 260.0} = 0.8121.$$
   Because $T_r = 260.0 / 200.0 = 1.30$ and $P_r = 5.4858 / 5.00 = 1.097$, attractive forces dominate at this moderate supercritical density ($Z < 1$).

## 5. Model Boundaries and Non-Operational Scope

Two-parameter and three-parameter cubic equations of state remain smooth analytical approximations; they mispredict strong hydrogen-bonding fluids (requiring association terms) and non-classical critical scaling exponents near $(T_c, P_c)$. Always check whether $\bar{v} > b$ before evaluating vdW or PR terms, as $\bar{v} \le b$ is unphysical. All parameters above are synthetic teaching inputs; no vessel rating, relief sizing, or high-pressure storage procedure is provided.
