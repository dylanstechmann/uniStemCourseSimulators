# Polymer Biophysics: Freely Jointed vs. Worm-Like Chain & Entropic Elasticity

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Freely Jointed Chain (FJC) vs. Worm-Like Chain (WLC)

Biopolymers—including double-stranded DNA (dsDNA), single-stranded nucleic acids, unfolded polypeptides, and actin filaments—span orders of magnitude in bending stiffness. Two canonical statistical-mechanical models frame their conformations:

1. **Freely Jointed Chain (FJC):** Models a polymer of total contour length $L$ as $N$ rigid segments of Kuhn length $b_K$ ($L = N b_K$) connected by frictionless joints with zero directional correlation between adjacent segments ($\langle \hat{t}_i \cdot \hat{t}_j \rangle = \delta_{ij}$). In 3D, the mean-squared end-to-end distance is:
   $$\langle R^2 \rangle_{\text{FJC}} = N b_K^2 = b_K L.$$
   At small extensions ($x \ll L$), stretching reduces the number of accessible conformations, producing a purely entropic Hookean spring with stiffness $k_{\text{FJC}} = \frac{3 k_B T}{N b_K^2} = \frac{3 k_B T}{b_K L}$. Because elasticity here comes from entropy ($\Delta F = -T\Delta S$), raising temperature *increases* the restoring tension at fixed extension—the opposite of an enthalpic metal wire.

2. **Worm-Like Chain (WLC):** Models a continuously bendable inextensible elastic rod of contour length $L$ and bending rigidity $\kappa$ (units $\text{J}\cdot\text{m}$ or $\text{pN}\cdot\text{nm}^2$). The bending energy of a configuration parametrized by tangent vector $\hat{t}(s)$ along arc length $s \in [0, L]$ is:
   $$E_{\text{bend}} = \frac{\kappa}{2} \int_0^L \left|\frac{d\hat{t}}{ds}\right|^2 ds.$$
   Thermal collisions decorrelate the tangent direction exponentially over a characteristic **persistence length** $L_p$:
   $$\langle \hat{t}(s) \cdot \hat{t}(s') \rangle = \exp\!\left(-\frac{|s - s'|}{L_p}\right), \qquad L_p = \frac{\kappa}{k_B T}.$$
   Integrating $\langle R^2 \rangle = \int_0^L \int_0^L \langle \hat{t}(s)\cdot \hat{t}(s')\rangle\,ds\,ds'$ yields the exact Kratky–Porod result:
   $$\langle R^2 \rangle_{\text{WLC}} = 2 L_p L \left[1 - \frac{L_p}{L}\left(1 - e^{-L/L_p}\right)\right].$$
   In the flexible limit $L \gg L_p$, $\langle R^2 \rangle_{\text{WLC}} \to 2 L_p L$, matching an FJC with Kuhn length $b_K = 2 L_p$. In the rigid-rod limit $L \ll L_p$, expanding the exponential gives $\langle R^2 \rangle_{\text{WLC}} \approx L^2$. For typical physiological dsDNA, $L_p \approx 50\text{ nm}$ ($b_K \approx 100\text{ nm}$), whereas F-actin has $L_p \approx 15\text{–}17\ \mu\text{m}$ and microtubules reach millimeter-scale $L_p$.

## 2. Marko–Siggia Entropic Force–Extension Interpolation

Under an applied tensile force $F$ along the end-to-end axis, high-extension thermal fluctuations perpendicular to the force are suppressed. In the strong-stretching limit ($F L_p / k_B T \gg 1$), the fractional extension approaches unity as $1 - x/L \approx \sqrt{k_B T / (4 F L_p)}$. Bridging the low-force linear Hookean regime ($F \approx \frac{3 k_B T}{2 L_p} \frac{x}{L}$) and the high-force $1/(1 - x/L)^2$ divergence gives the widely used **Marko–Siggia WLC interpolation formula**:

$$F(x) = \frac{k_B T}{L_p}\left[\frac{1}{4(1 - x/L)^2} - \frac{1}{4} + \frac{x}{L}\right].$$

A key dimensionless parameter is the normalized force $\tilde{f} = \frac{F L_p}{k_B T}$:
- When $\tilde{f} \ll 1$ (for dsDNA with $L_p = 50\text{ nm}$ at $298\text{ K}$, $k_B T / L_p \approx 0.0823\text{ pN}$), the chain behaves as a linear entropic spring.
- When $\tilde{f} \gg 1$ ($F \gg 0.1\text{ pN}$ for dsDNA), the chain enters the nonlinear asymptotic stiffening regime, approaching contour length $L$ rapidly until enthalpic backbone stretching ($F \gtrsim 10\text{–}20\text{ pN}$) begins to violate strict inextensibility.

## 3. Worked Example: Synthetic Polymer Extension & Stiffness Comparison

Consider a synthetic inextensible WLC construct `SynthPolymer-3` with contour length $L = 300\text{ nm}$ and persistence length $L_p = 50.0\text{ nm}$ at $T = 298.0\text{ K}$ ($k_B T = 4.114\text{ pN}\cdot\text{nm}$).

1. **Bending rigidity and Kuhn length:** $\kappa = k_B T L_p = 4.114 \times 50.0 = 205.7\text{ pN}\cdot\text{nm}^2$; equivalent Kuhn length $b_K = 2 L_p = 100.0\text{ nm}$ ($N = L/b_K = 3.0$).
2. **Exact Kratky–Porod RMS end-to-end distance:** With $L/L_p = 6.0$:
   $$\langle R^2 \rangle = 2(50.0)(300)\left[1 - \frac{1}{6}(1 - e^{-6})\right] = 30000 \times 0.83375 = 25012\text{ nm}^2 \implies R_{\text{rms}} = 158.15\text{ nm}.$$
   (Compare with the asymptotic $2 L_p L$ approximation: $\sqrt{30000} = 173.2\text{ nm}$, showing a 9.5% finite-length correction at $L/L_p = 6$.)
3. **Marko–Siggia force at $x = 240\text{ nm}$ ($x/L = 0.80$):**
   $$F = \frac{4.114}{50.0}\left[\frac{1}{4(0.20)^2} - 0.25 + 0.80\right] = 0.08228 \times (6.25 - 0.25 + 0.80) = 0.08228 \times 6.80 = 0.5595\text{ pN}.$$
   Raising extension to $x/L = 0.90$ quadruples the $(1 - x/L)^{-2}$ term from $25$ to $100$, so $\frac{1}{4(0.10)^2} - 0.25 + 0.90 = 25.0 - 0.25 + 0.90 = 25.65$, giving $F = 0.08228 \times 25.65 = 2.110\text{ pN}$.

## 4. Model Limits and Non-Operational Disclaimers

The inextensible Marko–Siggia WLC neglects excluded-volume self-avoidance, electrostatic stiffening at low ionic strength, enthalpic stretch modulus $K_0$, and sequence-dependent structural transitions (such as DNA overstretching near $65\text{ pN}$). All constructs and values are synthetic teaching models; no experimental pulling protocol or diagnostic interpretation is provided.
