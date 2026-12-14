# Subcooled and Saturated Flow Boiling: Onset of Nucleate Boiling, Thom, and Chen Superposition

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Forced Convection and Onset of Nucleate Boiling (ONB)

Along the lower inlet region of a heated reactor channel, bulk liquid temperature $T_b(z)$ sits below saturation $T_{\text{sat}}$, and heat transfer follows single-phase turbulent convection. For Prandtl number $Pr_f = c_{p,f}\mu_f / k_f$, the Dittus–Boelter correlation gives:

$$h_{1\phi} = 0.023\,\frac{k_f}{D_h}\,Re_f^{0.8}\,Pr_f^{0.4}.$$

As axial heat flux $q''(z)$ raises cladding outer temperature $T_w(z) = T_b(z) + q''(z)/h_{1\phi}$ above $T_{\text{sat}}$, microscopic wall cavities activate once the wall superheat $\Delta T_{\text{sat}} = T_w - T_{\text{sat}}$ reaches the **onset of nucleate boiling (ONB)**. Even while $T_b(z) < T_{\text{sat}}$, vapor bubbles nucleate in the superheated wall layer and condense upon detaching into the subcooled core, dramatically boosting local heat transfer without raising bulk enthalpy above saturation. Further downstream, at the **onset of significant void (OSV)**, net bubble departure into the bulk exceeds condensation and macroscopic void fraction rises rapidly.

## 2. Saturated Nucleate Boiling (Thom) and Chen Superposition

In high-pressure pressurized-water nucleate boiling, wall superheat depends weakly on bulk velocity and strongly on pressure $P$ (in $\text{MPa}$) and heat flux $q''$. The Thom correlation expresses this steep boiling curve as:

$$\Delta T_{\text{sat}} = T_w - T_{\text{sat}} = 22.65\,\left(\frac{q''}{10^6}\right)^{0.5}\,\exp\!\left(-\frac{P}{8.70}\right) \quad [\text{K}],$$

where $q''$ is in $\text{W/m}^2$. Across broader saturated convective-boiling qualities—spanning bubbly, slug, and annular liquid-film regimes—Chen (1966) superposed macroscopic forced-convection vaporization with microscopic nucleate-boiling heat transfer:

$$h_{\text{tp}} = F(X_{tt})\,h_c + S(Re_{\text{tp}})\,h_{\text{nb}}.$$

Here $h_c$ is the liquid-phase convective coefficient scaled by the **two-phase Reynolds multiplier** $F \ge 1$, which increases as vapor acceleration thins the liquid film and speeds up the core flow. Conversely, the **nucleate boiling suppression factor** $S \in (0, 1]$ decreases as $Re_{\text{tp}} = F^{1.25} Re_f$ increases because steep convective temperature gradients shrink the superheated wall layer needed to sustain bubble nucleation.

## 3. Worked Example: Synthetic Dittus–Boelter, Thom Superheat, and Chen Superposition

Consider water coolant in a $D_h = 11.8\text{ mm}$ channel at $P = 15.5\text{ MPa}$ ($T_{\text{sat}} = 618.0\text{ K}$), $k_f = 0.480\text{ W/(m}\cdot\text{K)}$, $Re_f = 3.50 \times 10^5$, and $Pr_f = 0.900$:

1. **Single-phase Dittus–Boelter coefficient:**
   $$h_{1\phi} = 0.023\,\frac{0.480}{0.0118}\,(3.50 \times 10^5)^{0.8}\,(0.900)^{0.4} = (0.93559)(2.7248 \times 10^4)(0.95873) = 2.444 \times 10^4\text{ W/(m}^2\cdot\text{K)}.$$
2. **Thom wall superheat at $q'' = 1.25\text{ MW/m}^2$:**
   $$\Delta T_{\text{sat}} = 22.65\,(1.25)^{0.5}\,\exp(-15.5 / 8.70) = (22.65)(1.1180)(0.16836) = 4.263\text{ K},$$
   yielding $T_w = 618.0 + 4.263 = 622.26\text{ K}$—demonstrating how tightly nucleate boiling pins cladding temperature near $T_{\text{sat}}$.
3. **Chen superposition:** If at local annular quality $F = 2.80$, $h_c = 2.10 \times 10^4\text{ W/(m}^2\cdot\text{K)}$, $S = 0.280$, and $h_{\text{nb}} = 5.20 \times 10^4\text{ W/(m}^2\cdot\text{K)}$, then $h_{\text{tp}} = 2.80(21{,}000) + 0.280(52{,}000) = 7.336 \times 10^4\text{ W/(m}^2\cdot\text{K)}$.

## 4. Assumptions and Boundaries

Dittus–Boelter and Thom correlations assume clean metallic cladding surfaces without heavy crud fouling, steady axial heat flux, and pressures inside calibrated subcritical windows. Hysteresis during power ramps and post-CHF film boiling are outside this regime. All values are synthetic teaching constants.
