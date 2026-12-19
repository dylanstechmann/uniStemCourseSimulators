# Ideal Gas vs. Real-Gas Compressibility Factor (Z), van der Waals, and Cubic EOS Bounds

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical plant, cylinder-filling, or pipeline operating claims.

## 1. Ideal Gas Limit and Its Breakdown

At low reduced pressure ($P_r = P/P_c \ll 1$) and elevated reduced temperature ($T_r = T/T_c \gtrsim 2$), intermolecular attraction and finite molecular excluded volume are negligible compared with thermal kinetic energy, so a pure gas obeys the **ideal gas equation of state**:

$$P v = R_u \frac{T}{M} = R_{\text{spec}} T, \qquad P V = N R_u T = m R_{\text{spec}} T,$$

with $R_u = 8.31446\text{ kJ/(kmol}\cdot\text{K)}$, molar mass $M$, and $R_{\text{spec}} = R_u / M$. Ideal-gas internal energy $u(T)$ and enthalpy $h(T) = u(T) + R_{\text{spec}} T$ depend solely on $T$, satisfying Mayer's relation $c_p(T) - c_v(T) = R_{\text{spec}}$.

Near $P_c$ or $T_c$, real gases depart in two competing directions: (1) **attractive forces** pull neighboring molecules inward, reducing wall pressure ($Z < 1$); (2) **short-range repulsive cores** shrink accessible free volume, raising pressure above the ideal prediction ($Z > 1$) at high density or elevated $T_r$.

## 2. Compressibility Factor and Principle of Corresponding States

The **compressibility factor** $Z$ measures departure from ideal-gas behavior multiplicatively:

$$Z = \frac{P v}{R_{\text{spec}} T} = \frac{P \bar{v}}{R_u T} = \frac{v_{\text{actual}}}{v_{\text{ideal}}(T, P)}.$$

By van der Waals' **principle of corresponding states**, scaling by $(T_c, P_c)$ via reduced temperature $T_r = T/T_c$, reduced pressure $P_r = P/P_c$, and pseudo-reduced volume $v_R' = \frac{P_c v}{R_{\text{spec}} T_c}$ ($Z = P_r v_R' / T_r$) collapses nonpolar fluids onto nearly universal $Z(T_r, P_r)$ curves. Three-parameter correlations add Pitzer's **acentric factor** $\omega = -\log_{10}(P_{r,\text{sat}}|_{T_r=0.7}) - 1$ for molecular nonsphericity:

$$Z(T_r, P_r, \omega) \approx Z^{(0)}(T_r, P_r) + \omega\,Z^{(1)}(T_r, P_r).$$

## 3. First-Principles Derivation

### A. Virial Expansion and the Boyle Temperature

Statistical mechanics expands real-gas pressure in molar density $\bar{\rho} = 1/\bar{v}$ via the **virial equation of state**:

$$Z(T, \bar{v}) = 1 + \frac{B(T)}{\bar{v}} + \frac{C(T)}{\bar{v}^2} + \cdots, \qquad Z(T, P) = 1 + B'(T)\,P + C'(T)\,P^2 + \cdots,$$

where $B(T)$ isolates two-body molecular interactions, $C(T)$ captures three-body interactions, $B'(T) = \frac{B(T)}{R_u T}$, and $C'(T) = \frac{C(T) - B(T)^2}{(R_u T)^2}$. Thus the zero-pressure isothermal slope is $\left(\frac{\partial Z}{\partial P}\right)_{T, P \to 0} = \frac{B(T)}{R_u T}$. At low $T$, attraction gives $B(T) < 0$; at high $T$, repulsion gives $B(T) > 0$. The crossover $B(T_B) = 0$ defines the **Boyle temperature** $T_B$, where $Z \approx 1$ across a wide low-pressure window. Expanding the van der Waals EOS $Z = \frac{1}{1 - b/\bar{v}} - \frac{a}{R_u T \bar{v}}$ for $b/\bar{v} \ll 1$ gives:

$$Z = 1 + \left(b - \frac{a}{R_u T}\right)\frac{1}{\bar{v}} + \frac{b^2}{\bar{v}^2} + \cdots \implies B_{\text{vdW}}(T) = b - \frac{a}{R_u T}, \qquad T_{B,\text{vdW}} = \frac{a}{b R_u}.$$

### B. van der Waals Critical-Point Inflection Proof ($a, b, Z_c = 3/8$)

Subcritical $P\text{-}\bar{v}$ cubic isotherms show a local minimum and maximum that coalesce at the **critical isotherm** $T = T_c$ into a horizontal inflection point at $(\bar{v}_c, P_c)$:

$$\left(\frac{\partial P}{\partial \bar{v}}\right)_{T_c, \bar{v}_c} = 0, \qquad \left(\frac{\partial^2 P}{\partial \bar{v}^2}\right)_{T_c, \bar{v}_c} = 0.$$

Differentiating $P = \frac{R_u T}{\bar{v} - b} - \frac{a}{\bar{v}^2}$ twice with respect to $\bar{v}$ at $T = T_c$:

$$\left(\frac{\partial P}{\partial \bar{v}}\right)_{T_c} = -\frac{R_u T_c}{(\bar{v}_c - b)^2} + \frac{2a}{\bar{v}_c^3} = 0 \implies \frac{R_u T_c}{(\bar{v}_c - b)^2} = \frac{2a}{\bar{v}_c^3},$$

$$\left(\frac{\partial^2 P}{\partial \bar{v}^2}\right)_{T_c} = \frac{2 R_u T_c}{(\bar{v}_c - b)^3} - \frac{6a}{\bar{v}_c^4} = 0 \implies \frac{2 R_u T_c}{(\bar{v}_c - b)^3} = \frac{6a}{\bar{v}_c^4}.$$

Dividing the first relation by the second cancels $R_u T_c$ and $a$:

$$\frac{\bar{v}_c - b}{2} = \frac{\bar{v}_c}{3} \implies 3\bar{v}_c - 3b = 2\bar{v}_c \implies \bar{v}_c = 3b.$$

Back-substituting $\bar{v}_c = 3b$ into the first derivative and the EOS yields $(T_c, P_c)$:

$$T_c = \frac{2a\,(2b)^2}{R_u\,(3b)^3} = \frac{8a}{27 b R_u}, \qquad P_c = \frac{R_u T_c}{2b} - \frac{a}{9 b^2} = \frac{4a}{27 b^2} - \frac{3a}{27 b^2} = \frac{a}{27 b^2}.$$

Inverting for $(a, b)$ in terms of $(T_c, P_c)$ proves the universal constants, critical compressibility, and Boyle ratio:

$$b = \frac{R_u T_c}{8 P_c}, \qquad a = \frac{27 R_u^2 T_c^2}{64 P_c}, \qquad Z_c = \frac{P_c \bar{v}_c}{R_u T_c} = \frac{(a / 27 b^2)(3b)}{8a / (27 b)} = \frac{3}{8} = 0.375, \qquad T_{B,\text{vdW}} = \frac{27}{8}\,T_c.$$

### C. Reduced Corresponding States and Peng–Robinson Departure Physics

Substituting $P = P_r P_c$, $T = T_r T_c$, and $\bar{v} = v_r \bar{v}_c = 3 b v_r$ eliminates $(a, b)$ identically, yielding the parameter-free reduced van der Waals equation of state:

$$P_r = \frac{8 T_r}{3 v_r - 1} - \frac{3}{v_r^2}.$$

This result establishes a striking physical insight: if two distinct pure gases obey the van der Waals surface, then evaluating them at identical reduced coordinates $(T_r, P_r)$ yields identical reduced molar volumes $v_r$ and identical compressibility factors $Z$, regardless of whether the fluid is nitrogen, argon, or a synthetic hydrocarbon. Real polyatomic and weakly polar molecules deviate from this two-parameter collapse because non-spherical electron clouds steepen repulsive cores and strengthen temperature-dependent dispersion forces, which Pitzer's acentric factor $\omega$ captures cleanly.

Because vdW overpredicts $Z_c = 0.375$ versus real nonpolar fluids ($Z_c \approx 0.27\text{–}0.29$), **Redlich–Kwong (RK)** replaces $a/\bar{v}^2$ with $a / \{T^{1/2}\bar{v}(\bar{v}+b)\}$ ($Z_c = 1/3$), and **Peng–Robinson (PR)** refines both high-density liquid packing and acentric temperature scaling:

$$P = \frac{R_u T}{\bar{v} - b} - \frac{a(T)}{\bar{v}(\bar{v} + b) + b(\bar{v} - b)}, \qquad a(T) = 0.45724 \frac{R_u^2 T_c^2}{P_c}\,\alpha(T_r, \omega), \qquad b = 0.07780 \frac{R_u T_c}{P_c},$$

with $\alpha(T_r, \omega) = \{1 + \kappa\,(1 - T_r^{1/2})\}^2$ and $\kappa = 0.37464 + 1.54226\,\omega - 0.26992\,\omega^2$, achieving $Z_c = 0.307$. Setting dimensionless groups $A \equiv \frac{a(T) P}{R_u^2 T^2}$ and $B \equiv \frac{b P}{R_u T}$ converts PR into a cubic directly in compressibility factor $Z$:

$$Z^3 - (1 - B)\,Z^2 + (A - 3 B^2 - 2 B)\,Z - (A B - B^2 - B^3) = 0.$$

Below $T_c$, solving this cubic at fixed $(T, P)$ inside the coexistence envelope yields three real roots: the largest root is vapor ($Z_v$), the smallest root is liquid ($Z_l$), and the intermediate root lies inside the spinodal region where $(\partial P/\partial \bar{v})_T > 0$—mechanically unstable because an infinitesimal density fluctuation grows spontaneously rather than relaxing. Selecting the globally stable equilibrium phase requires equal chemical potential (fugacity equality), equivalent geometrically to Maxwell's equal-area construction $\int_{\bar{v}_l}^{\bar{v}_v} P\,\text{d}\bar{v} = P_{\text{sat}}(\bar{v}_v - \bar{v}_l)$.

## Quantitative Scaling & Regime Comparison

| EOS / Regime | Validity Window | Predicted $Z_c$ | Inputs | Primary Physical Capture |
| --- | --- | ---: | --- | --- |
| Ideal gas ($Z = 1$) | $P_r \ll 1$, $T_r \gtrsim 2$ | $1.000$ | $M$ | Point-mass elastic collisions |
| Truncated virial | Moderate density ($\bar{\rho} \lesssim 0.5\,\bar{\rho}_c$) | N/A | $B(T)$ | Exact 2-body departure & $T_B$ |
| van der Waals (vdW) | Qualitative vapor/liquid teaching | $0.375$ | $T_c, P_c$ | Covolume $b$ + attraction $a/\bar{v}^2$ |
| Redlich–Kwong (RK) | Nonpolar supercritical gases | $0.333$ | $T_c, P_c$ | $T^{-1/2}$ attractive decay |
| Peng–Robinson (PR) | Nonpolar vapor & liquid flashes | $0.307$ | $T_c, P_c, \omega$ | Acentric $\alpha(T_r,\omega)$ + sharper $v_l$ |

## 4. Worked Example: Synthetic Gas `SynthGas-2` Real-Gas vs. Ideal Comparison

Consider synthetic nonpolar gas `SynthGas-2` ($M = 32.00\text{ kg/kmol}$, $T_c = 200.0\text{ K}$, $P_c = 5.00\text{ MPa}$) at $T = 260.0\text{ K}$ and $\bar{v} = 0.320\text{ m}^3/\text{kmol}$ ($R_u = 8.31446\text{ kPa}\cdot\text{m}^3/(\text{kmol}\cdot\text{K})$):

1. **Ideal-gas pressure:**
   $$P_{\text{ideal}} = \frac{8.31446 \times 260.0}{0.320} = 6755.5\text{ kPa} = 6.7555\text{ MPa}.$$
2. **van der Waals constants and critical volume:**
   $$a = \frac{27 (8.31446)^2 (200.0)^2}{64 (5000.0)} = 233.32\text{ kPa}\cdot\text{m}^6/\text{kmol}^2, \qquad b = \frac{8.31446 \times 200.0}{8 (5000.0)} = 0.041572\text{ m}^3/\text{kmol},$$
   with $\bar{v}_c = 3b = 0.12472\text{ m}^3/\text{kmol}$ and $T_B = \frac{27}{8}(200.0) = 675.0\text{ K}$.
3. **van der Waals pressure, reduced check, and $Z$:**
   $$P_{\text{vdW}} = \frac{8.31446 \times 260.0}{0.320 - 0.041572} - \frac{233.32}{(0.320)^2} = 7764.3 - 2278.5 = 5485.8\text{ kPa} = 5.4858\text{ MPa}.$$
   Checking the reduced law at $T_r = 1.300$ and $v_r = 0.320 / 0.12472 = 2.5658$ yields $P_r = \frac{8(1.300)}{3(2.5658) - 1} - \frac{3}{(2.5658)^2} = 1.0971 \implies P_{\text{vdW}} = 5.4858\text{ MPa}$ identically. Ideal gas overpredicts pressure by $+23.1\%$, while:
   $$Z_{\text{vdW}} = \frac{5485.8 \times 0.320}{8.31446 \times 260.0} = 0.8121.$$
   Because $T = 260\text{ K} < T_B = 675\text{ K}$, attractive forces dominate ($Z < 1$).

## 5. Model Breakdown & Engineering Confounders

Cubic equations of state degrade under four key confounders:
1. **Covolume singularity ($\bar{v} \le b$):** Yields unphysical negative or singular pressures; always enforce $\bar{v} > b$ ($Z > B$).
2. **Polar/associating fluids:** Hydrogen-bonding fluids (water, ammonia, alcohols) violate three-parameter corresponding states and need association (CPA/SAFT) or multiparameter Helmholtz EOS.
3. **Non-classical critical scaling:** Mean-field cubics predict classical exponent $\beta_{\text{crit}} = 1/2$ instead of the 3D Ising value ($\approx 0.326$), distorting near-critical coexistence.
4. **Root-selection error:** Accepting the unstable middle root ($(\partial P/\partial \bar{v})_T > 0$) or metastable liquid/vapor branch without fugacity checking yields spurious densities.

All parameters above are synthetic teaching inputs; no vessel rating, relief sizing, cylinder-filling protocol, or high-pressure storage procedure is provided.
