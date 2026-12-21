# Axial Deformation, Stepped Bars, Thermal Strain, and Statically Indeterminate Assemblies

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Axial Elongation of Uniform, Stepped, and Tapered Members

Integrating linearized axial strain $\varepsilon_x(x) = du/dx = N(x) / [E(x)\,A(x)]$ over length $L$ yields total axial elongation:

$$\delta = \int_0^L \frac{N(x)}{E(x)\,A(x)}\,dx.$$

For a stepped bar composed of $m$ piecewise-prismatic segments carrying uniform internal axial forces $N_i$ (positive in tension, negative in compression), the integral reduces to the series sum $\delta = \sum_{i=1}^m \frac{N_i L_i}{E_i A_i}$. Each segment acts as a linear axial spring of stiffness $k_i = E_i A_i / L_i$ and compliance (flexibility) $f_i = L_i / (E_i A_i)$. When cross-sectional area $A(x)$ tapers continuously along $x$, replacing $A(x)$ by the arithmetic average $\frac{1}{2}(A_1 + A_2)$ systematically underpredicts elongation because narrower sections contribute disproportionately to $1/A(x)$. Exact integration of a solid circular frustum tapering linearly from diameter $d_1$ to $d_2$ gives $\delta = \frac{4 P L}{\pi E d_1 d_2}$, governed by the geometric mean of the end areas.

## 2. Thermal Expansion and Total Linearized Strain

Subjecting an unconstrained homogeneous isotropic solid to uniform temperature change $\Delta T$ produces isotropic normal strain $\varepsilon_T = \alpha\,\Delta T$ with zero shear strain, where $\alpha$ ($\text{K}^{-1}$ or ${}^\circ\text{C}^{-1}$) is the linear coefficient of thermal expansion. Under simultaneous axial stress $\sigma$ and thermal shift $\Delta T$, mechanical and thermal strains superpose linearly:

$$\varepsilon_{\text{tot}} = \frac{\sigma}{E} + \alpha\,\Delta T, \qquad \delta = \sum_i \left(\frac{N_i L_i}{E_i A_i} + \alpha_i\,\Delta T_i\,L_i\right).$$

Free thermal expansion creates zero internal stress; thermal stresses arise strictly when rigid supports, mismatched bonded materials, or spatially non-uniform thermal gradients restrict natural dimensional change.

## 3. Compatibility and Statically Indeterminate Axial Systems

When an axial assembly has more unknown support reactions or parallel member forces than independent static equilibrium equations, resolving the structure requires coupling three pillars:
1. **Equilibrium:** Enforce $\sum F_x = 0$ on the global free body and every interior node to relate member forces $N_i$ to external loads and support reactions.
2. **Compatibility (kinematic constraint):** Express geometric deformation constraints directly in terms of elongations $\delta_i$—such as $\delta_1 + \delta_2 = \Delta_{\text{gap}}$ for end-constrained series segments, or $\delta_{\text{core}} = \delta_{\text{sleeve}}$ for parallel coaxial rods joined by rigid end plates.
3. **Constitutive law:** Substitute $\delta_i = \frac{N_i L_i}{E_i A_i} + \alpha_i\,\Delta T_i\,L_i$ into the compatibility constraint and solve jointly with equilibrium.

## 4. First-Principles Derivation

### A. Governing 1D Axial Equilibrium–Compatibility–Constitutive Triad and Tapered Frustum Proof

Consider an elastic bar of spatially varying stiffness $E(x)A(x)$ subjected to a distributed axial body force $q(x)$ (force per unit length, such as self-weight or shaft skin friction) and temperature field $\Delta T(x)$. Isolating a differential slice of length $dx$ gives axial force balance:

$$-N(x) + \left(N(x) + \frac{dN}{dx}dx\right) + q(x)\,dx = 0 \implies \frac{dN}{dx} = -q(x).$$

Combining the kinematic strain-displacement relation $\varepsilon_x(x) = \frac{du}{dx}$ with the thermoelastic constitutive law $N(x) = E(x)A(x)\left[\frac{du}{dx} - \alpha(x)\Delta T(x)\right]$ and substituting into equilibrium yields the governing second-order axial boundary-value ODE:

$$\frac{d}{dx}\!\left(E(x)\,A(x)\,\frac{du}{dx}\right) = -q(x) + \frac{d}{dx}\!\left(E(x)\,A(x)\,\alpha(x)\,\Delta T(x)\right).$$

In the isothermal, unloaded-interior case ($q = 0$, $\Delta T = 0$), internal force $N(x) = P$ is constant. Apply this directly to a solid circular frustum of length $L$ whose diameter tapers linearly from $d_1$ at $x = 0$ to $d_2$ at $x = L$:

$$d(x) = d_1 + \frac{d_2 - d_1}{L}x, \qquad A(x) = \frac{\pi}{4}d(x)^2.$$

Changing the integration variable to $d$ with $dx = \frac{L}{d_2 - d_1}\,dd$ integrates $du/dx = P / [E A(x)]$ exactly:

$$\delta = \int_0^L \frac{4 P}{\pi E\,d(x)^2}\,dx = \frac{4 P L}{\pi E(d_2 - d_1)}\int_{d_1}^{d_2} d^{-2}\,dd = \frac{4 P L}{\pi E(d_2 - d_1)}\left(\frac{1}{d_1} - \frac{1}{d_2}\right) = \frac{4 P L}{\pi E\,d_1 d_2}.$$

Comparing this exact result against the naive arithmetic-mean-area approximation $A_{\text{avg}} = \frac{\pi}{8}(d_1^2 + d_2^2)$ gives the ratio:

$$\frac{\delta_{\text{exact}}}{\delta_{\text{avg}}} = \frac{d_1^2 + d_2^2}{2 d_1 d_2} = 1 + \frac{(d_1 - d_2)^2}{2 d_1 d_2} \ge 1.$$

By the AM–GM inequality, exact elongation strictly exceeds the average-area estimate whenever $d_1 \neq d_2$; for a $2{:}1$ taper ($d_1 = 2 d_2$), the average-area shortcut underpredicts elongation by $20\%$.

### B. Statically Indeterminate Force-Compatibility Superposition (Flexibility Method)

Consider a bar clamped at $x = 0$ and $x = L$ (initially separated from the right rigid wall by clearance $\Delta_{\text{gap}} \ge 0$), carrying an interior axial force $P$ at station $x = a$ (leaving $b = L - a$) and temperature rise $\Delta T$. Release the right wall constraint and treat the compressive wall reaction $R_B$ as an unknown redundant force. Because the operator $\frac{d}{dx}(EA \frac{du}{dx})$ is linear, total right-end displacement equals the superposition of unconstrained load displacement $\delta_{B,\text{free}}$ and reaction-induced contraction $-f_{BB} R_B$:

$$\delta_{B,\text{free}} - f_{BB}\,R_B = \Delta_{\text{gap}},$$

where total end-to-end compliance is $f_{BB} = \int_0^L \frac{dx}{E(x)A(x)}$. Contact occurs if and only if $\delta_{B,\text{free}} > \Delta_{\text{gap}}$; otherwise $R_B = 0$ and the system remains statically determinate. For a uniform prismatic bar with zero gap ($\Delta_{\text{gap}} = 0$, $\Delta T = 0$) loaded by force $P$ at $x = a$, unconstrained extension of the loaded left segment is $\delta_{B,\text{free}} = \frac{P a}{EA}$ while $f_{BB} = \frac{L}{EA}$, yielding immediately:

$$R_B = \frac{\delta_{B,\text{free}}}{f_{BB}} = P\,\frac{a}{L}, \qquad R_A = P - R_B = P\,\frac{b}{L}.$$

Notice that the stiffer (shorter) segment attracts the larger share of load in exact inverse proportion to its compliance. Likewise, for $m$ parallel bars of stiffness $k_i = E_i A_i / L$ sharing a rigid translating end plate under total load $P$ and uniform $\Delta T = 0$, enforcing equal elongation $\delta_1 = \delta_2 = \dots = \delta_m = \delta$ gives $N_i = k_i \delta$ and $\sum N_i = P$, so load partitions purely by axial stiffness:

$$\frac{N_i}{P} = \frac{k_i}{\sum_{j=1}^m k_j}, \qquad \sigma_i = \frac{E_i\,P}{\sum_{j=1}^m E_j A_j}.$$

### C. Constrained Thermal Stress and Elastic-Abutment Compliance Proof

For a uniform bar of length $L$, area $A$, modulus $E$, and expansion coefficient $\alpha$ clamped rigidly ($\Delta_{\text{gap}} = 0$) and heated by $\Delta T$, setting total strain $\varepsilon_{\text{tot}} = \frac{\sigma_{\text{th}}}{E} + \alpha\,\Delta T = 0$ yields the exact constrained thermal stress:

$$\sigma_{\text{th}} = -E\,\alpha\,\Delta T.$$

Remarkably, $\sigma_{\text{th}}$ is independent of both cross-sectional area $A$ and length $L$ because the required restraining force $P_{\text{th}} = E A \alpha \Delta T$ scales linearly with $A$. Now relax the infinitely rigid wall idealization by modeling the right abutment as a linear elastic foundation of finite axial stiffness $k_s$. Under compressive reaction $P_c$, the wall recedes by $P_c / k_s$, altering compatibility to:

$$\alpha\,\Delta T\,L - \frac{P_c L}{E A} = \frac{P_c}{k_s} \implies P_c = \frac{E A \alpha\,\Delta T}{1 + \frac{E A}{k_s L}}, \qquad \sigma_{\text{th}} = -\frac{E\,\alpha\,\Delta T}{1 + \frac{k_{\text{bar}}}{k_s}},$$

where $k_{\text{bar}} = E A / L$. When the support is ten times stiffer than the bar ($k_s = 10\,k_{\text{bar}}$), thermal stress drops by $9.1\%$; when the support matches bar stiffness ($k_s = k_{\text{bar}}$), stress drops by exactly $50\%$.

## 5. Quantitative Scaling & Regime Comparison

| Axial System Configuration | Dimensionless Parameter | Exact Load / Stress Scaling | Practical Modeling Caveat |
| --- | --- | --- | --- |
| Uniform bar under self-weight $\rho g A$ | $q(x) = \rho g A$ | $\delta = \frac{\rho g L^2}{2 E}$ (half of tip-load $W L / EA$) | Neglects dynamic shock during hoisting |
| Linearly tapered circular frustum | $\beta = d_1 / d_2$ | $\delta = \frac{4 P L}{\pi E d_1 d_2}$ ($\frac{1+\beta^2}{2\beta} \times \delta_{\text{avg}}$) | Valid only for small taper half-angles ($\lesssim 15^\circ$) |
| Parallel composite bars (isothermal) | $k_i / \sum k_j$ | $N_i / P = k_i / \sum k_j$; $\sigma_i \propto E_i$ | Rigid end plate assumed; fastener slip relaxes stiffer bar |
| Thermally constrained bar + elastic support | $\psi = k_{\text{bar}} / k_s$ | $\sigma_{\text{th}} = -\frac{E\alpha\Delta T}{1 + \psi}$ | Compressive thermal load can trigger Euler buckling before yield |
| Bilinear elastoplastic indeterminate bar | $P / P_y > 1$ | Tangent load shifts to elastic members; residual stress locks in on unloading | Requires monotonic no-buckling path; Bauschinger effect on reverse yield |

## 6. Worked Example: Fixed-Fixed Bimetallic Thermal Bar with Clearance

Consider a synthetic bimetallic assembly anchored between rigid walls: Segment 1 is aluminum ($L_1 = 0.50\text{ m}$, $A_1 = 900\text{ mm}^2$, $E_1 = 70.0\text{ GPa}$, $\alpha_1 = 23.0 \times 10^{-6}\text{ K}^{-1}$) in series with Segment 2 of titanium ($L_2 = 0.50\text{ m}$, $A_2 = 600\text{ mm}^2$, $E_2 = 110.0\text{ GPa}$, $\alpha_2 = 8.60 \times 10^{-6}\text{ K}^{-1}$), separated from the right wall by an initial gap $\Delta_{\text{gap}} = 0.25\text{ mm}$ before heating by $\Delta T = +80.0\text{ K}$:

1. **Unconstrained thermal expansion:**
   $$\delta_T = (\alpha_1 L_1 + \alpha_2 L_2)\,\Delta T = (23.0 \times 0.50 + 8.60 \times 0.50) \times 10^{-6} \times 80.0 = 1.264\text{ mm}.$$
   Because $\delta_T = 1.264\text{ mm} > \Delta_{\text{gap}} = 0.250\text{ mm}$, the bar contacts the right wall and builds uniform compressive force $P_c > 0$.
2. **Compatibility after contact ($\delta_{\text{net}} = \Delta_{\text{gap}}$):**
   $$\delta_T - P_c\left(\frac{L_1}{E_1 A_1} + \frac{L_2}{E_2 A_2}\right) = \Delta_{\text{gap}}.$$
   Individual compliances are $f_1 = \frac{0.50}{7.0 \times 10^{10} \times 9.0 \times 10^{-4}} = 7.9365 \times 10^{-9}\text{ m/N}$ and $f_2 = \frac{0.50}{1.1 \times 10^{11} \times 6.0 \times 10^{-4}} = 7.5758 \times 10^{-9}\text{ m/N}$, summing to $f_{\text{tot}} = 1.5512 \times 10^{-8}\text{ m/N}$.
3. **Compressive force and stresses:**
   $$P_c = \frac{(1.264 - 0.250) \times 10^{-3}}{1.5512 \times 10^{-8}} = 65.37\text{ kN},$$
   giving $\sigma_1 = -65{,}370 / 900 = -72.63\text{ MPa}$ and $\sigma_2 = -65{,}370 / 600 = -108.95\text{ MPa}$.

## 7. Model Breakdown & Experimental Confounders

1. **Finite abutment compliance and bolted-joint seating:** No physical anchor wall is infinitely rigid; bolt thread stretch, flange flexure, and foundation elasticity add series compliance $1/k_s$ that sharply lowers measured thermal forces relative to the rigid-wall prediction.
2. **Thermal-buckling instability in slender struts:** Even a modest temperature rise ($\Delta T = 40\text{ K}$ in steel gives $|\sigma_{\text{th}}| \approx 96\text{ MPa}$) can exceed the Euler buckling stress of a slender pinned rail or truss member long before material yield occurs, causing sudden lateral snap-through.
3. **Temperature-dependent moduli and creep relaxation:** Over broad temperature excursions ($\Delta T > 150\text{ K}$ in aluminum or polymers), $E(T)$ softens and $\alpha(T)$ rises nonlinearly, while thermally activated creep gradually relieves locked-in stresses over time.
4. **Stepped-bar fillet concentration and 3D transition zones:** At abrupt diameter steps or bonded bimetallic junctions, radial Poisson mismatch ($\nu_1 \neq \nu_2$) generates localized interfacial peel and shear stresses outside the 1D axial compatibility model.

All thermal, geometric, and stiffness parameters here are synthetic instructional models and imply no structural code stamping, licensed building design, or material certification.
