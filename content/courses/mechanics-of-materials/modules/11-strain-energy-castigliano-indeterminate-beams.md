# Elastic Strain Energy, Castigliano's Second Theorem, and Statically Indeterminate Beams

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Elastic Strain Energy Across Axial, Torsional, Flexural, and Shear Modes

When conservative external forces deform a linear-elastic structure quasi-statically, mechanical work converts reversibly into internal elastic strain energy $U = \frac{1}{2}\int_V \sigma_{ij}\varepsilon_{ij}\,dV$. Integrating across prismatic member cross sections yields the four canonical structural strain-energy integrals along span $L$:

$$U = \int_0^L \frac{N(x)^2}{2 E A}\,dx + \int_0^L \frac{T(x)^2}{2 G J}\,dx + \int_0^L \frac{M(x)^2}{2 E I}\,dx + \int_0^L \frac{f_s\,V(x)^2}{2 G A}\,dx,$$

where $f_s$ is the dimensionless shear form factor ($f_s = 6/5$ for a solid rectangle and $10/9$ for a solid circle). Because strain energy is a **quadratic** functional of internal forces, linear superposition does **not** hold for strain energy: $U(P_1 + P_2) = U(P_1) + U(P_2) + P_1\delta_{12}$, where the cross term represents mutual work.

## 2. Castigliano's Second Theorem and Fictitious Dummy Loads

For any linear-elastic structure resting on stationary, unyielding supports, Castigliano's second theorem proves that the generalized displacement $\delta_i$ (or slope rotation $\theta_i$) at the point of application and along the line of action of an independent generalized force $P_i$ (or couple $M_i$) equals the partial derivative of total strain energy with respect to that load:

$$\delta_i = \frac{\partial U}{\partial P_i} = \int_0^L \frac{N}{E A}\frac{\partial N}{\partial P_i}\,dx + \int_0^L \frac{T}{G J}\frac{\partial T}{\partial P_i}\,dx + \int_0^L \frac{M}{E I}\frac{\partial M}{\partial P_i}\,dx + \int_0^L \frac{f_s\,V}{G A}\frac{\partial V}{\partial P_i}\,dx.$$

Always differentiate **under the integral sign** before evaluating the spatial integral. When deflection is desired at a point or direction carrying no physical external load, introduce a symbolic dummy force $Q$ (or dummy couple $M_0$), express $M(x, Q)$ and $\partial M/\partial Q$, and set $Q = 0$ inside the integrand strictly *after* differentiation.

## 3. Statically Indeterminate Beams via Strain-Energy Compatibility

For statically indeterminate beams (such as propped cantilevers or fixed–fixed beams), selecting each redundant support reaction $R_k$ as an unknown load and enforcing the kinematic boundary constraint $\partial U / \partial R_k = \Delta_k$ (zero for an unyielding support, or $-\Delta_s$ for prescribed downward settlement $\Delta_s$) yields one linear algebraic equation per degree of static redundancy, directly solving for all redundant reactions without tracking piecewise integration constants.

## 4. First-Principles Derivation

### A. Elastic Strain-Energy Density, Shear Form Factor, and Proof of Castigliano's Second Theorem

Under quasi-static linear-elastic loading of an infinitesimal material element from zero state to $(\boldsymbol{\sigma}, \boldsymbol{\varepsilon})$, reversible internal work per unit volume defines elastic strain-energy density:

$$u_0 = \int_0^{\boldsymbol{\varepsilon}} \sigma_{ij}\,d\varepsilon_{ij} = \frac{1}{2}\sigma_{ij}\varepsilon_{ij}.$$

For pure bending $\sigma_x = -My/I$ and $\varepsilon_x = \sigma_x / E$, integrating over cross-sectional area $A$ gives $dU / dx = \frac{1}{2E}\int_A \frac{M^2 y^2}{I^2}\,dA = \frac{M^2}{2 E I}$. For transverse shear on a solid rectangle ($b \times h$), substituting the Jourawski parabolic profile $\tau(y) = \frac{3V}{2bh}\left(1 - \frac{4y^2}{h^2}\right)$ into $\frac{1}{2G}\int_A \tau^2\,dA$ yields the exact shear form factor $f_s = 6/5$:

$$\frac{dU_{\text{shear}}}{dx} = \frac{1}{2 G}\int_{-h/2}^{h/2} \frac{9 V^2}{4 b^2 h^2}\left(1 - \frac{8 y^2}{h^2} + \frac{16 y^4}{h^4}\right)b\,dy = \frac{9 V^2}{8 G b h}\left(1 - \frac{2}{3} + \frac{1}{5}\right) = \frac{6}{5}\,\frac{V^2}{2 G A}.$$

Now prove Castigliano's Second Theorem for an arbitrary conservative linear-elastic structure carrying $n$ independent point loads $(P_1, \dots, P_n)$ with corresponding displacements $(\delta_1, \dots, \delta_n)$. By linearity, total work equals total strain energy via Clapeyron's theorem:

$$U(P_1, \dots, P_n) = \frac{1}{2}\sum_{j=1}^n P_j\,\delta_j.$$

Consider two alternate quasi-static paths to reach the slightly perturbed load state $(P_1, \dots, P_i + dP_i, \dots, P_n)$:
1. **Path 1 (apply $P_1, \dots, P_n$ first, then add $dP_i$):** Applying $(P_1, \dots, P_n)$ stores energy $U$. Adding $dP_i$ shifts the point of application of $P_i$ by $d\delta_i$ while shifting every load $P_j$ by $\frac{\partial \delta_j}{\partial P_i}dP_i$, giving final energy:
   $$U_{\text{final}} = U + \frac{\partial U}{\partial P_i}dP_i.$$
2. **Path 2 (apply $dP_i$ first, then ramp $P_1, \dots, P_n$ proportionally):** Applying $dP_i$ alone performs second-order work $\frac{1}{2}dP_i\,d\delta_i^{(0)} = O((dP_i)^2)$. Next, ramping $(P_1, \dots, P_n)$ from zero to full value stores internal work $U$ while the already-present constant load $dP_i$ rides along through the full displacement $\delta_i$ produced by $(P_1, \dots, P_n)$, doing additional external work $dP_i\,\delta_i$:
   $$U_{\text{final}} = \frac{1}{2}dP_i\,d\delta_i^{(0)} + U + \delta_i\,dP_i.$$

Because a conservative elastic solid's stored energy is strictly path-independent, equating $U_{\text{final}}$ from Path 1 and Path 2 and discarding $O((dP_i)^2)$ proves Castigliano's Second Theorem:

$$\frac{\partial U}{\partial P_i} = \delta_i.$$

### B. Menabrea–Castigliano Theorem of Least Work for Indeterminate Beams

When a linear-elastic structure is statically indeterminate to degree $r$ with unyielding supports corresponding to redundant reactions $(R_1, \dots, R_r)$, applying Castigliano's second theorem to each redundant reaction imposes zero support displacement:

$$\frac{\partial U}{\partial R_k} = 0 \qquad (k = 1, \dots, r).$$

Moreover, because $U$ is a strictly convex quadratic function of $(R_1, \dots, R_r)$—its Hessian $\frac{\partial^2 U}{\partial R_k^2} = \int_0^L \frac{1}{EI}\left(\frac{\partial M}{\partial R_k}\right)^2 dx > 0$ is strictly positive definite—the true statically indeterminate reactions uniquely **minimize** total elastic strain energy among all statically admissible equilibrium force systems (**Menabrea's Theorem of Least Work**).

Apply this directly to a uniform fixed–fixed beam of span $L$ carrying a downward point load $P$ at distance $a$ from left wall $A$ ($b = L - a$). Release wall $A$ into a free end carrying redundant upward reaction $R_A$ and counterclockwise hogging moment $M_A$ (measuring $x$ from wall $A$):

$$M(x) = R_A x - M_A - P\langle x - a \rangle^1, \qquad \frac{\partial M}{\partial R_A} = x, \qquad \frac{\partial M}{\partial M_A} = -1.$$

Enforcing zero slope $\frac{\partial U}{\partial M_A} = 0$ and zero deflection $\frac{\partial U}{\partial R_A} = 0$ produces two exact linear equations:

$$\int_0^L \left(R_A x - M_A\right)dx - \int_a^L P(x - a)\,dx = 0 \implies \frac{L^2}{2}R_A - L M_A = \frac{P b^2}{2},$$

$$\int_0^L \left(R_A x^2 - M_A x\right)dx - \int_a^L P(x - a)x\,dx = 0 \implies \frac{L^3}{3}R_A - \frac{L^2}{2}M_A = \frac{P b^2(3 a + 2 b)}{6}.$$

Eliminating $M_A$ between these two equations proves the exact fixed–fixed reaction and wall-moment formulas:

$$R_A = \frac{P b^2(3 a + b)}{L^3}, \qquad M_A = \frac{P a b^2}{L^2}.$$

### C. Axial vs. Bending vs. Transverse-Shear Energy Scaling Proof

Compare the relative magnitudes of bending, transverse-shear, and axial strain energies in a rectangular cantilever beam of width $b$, depth $h$, area $A = bh$, second moment $I = bh^3 / 12$, and length $L$ loaded at its tip by transverse force $P$ (for bending and shear) versus an equal-magnitude axial force $P$:

$$U_{\text{axial}} = \frac{P^2 L}{2 E A}, \qquad U_{\text{shear}} = \frac{6}{5}\frac{P^2 L}{2 G A}, \qquad U_{\text{bend}} = \int_0^L \frac{(P u)^2}{2 E I}\,du = \frac{P^2 L^3}{6 E I} = \frac{2 P^2 L}{E A}\left(\frac{L}{h}\right)^2.$$

Taking dimensionless ratios (using $E / G = 2(1 + \nu)$) reveals the exact slenderness scaling laws:

$$\frac{U_{\text{shear}}}{U_{\text{bend}}} = \frac{\delta_{\text{shear}}}{\delta_{\text{bend}}} = \frac{\frac{6}{5}\frac{P L}{G A}}{\frac{P L^3}{3 E I}} = \frac{3}{5}(1 + \nu)\left(\frac{h}{L}\right)^2, \qquad \frac{U_{\text{axial}}}{U_{\text{bend}}} = \frac{1}{4}\left(\frac{h}{L}\right)^2.$$

At typical metal Poisson ratio $\nu = 0.30$:
- When $L/h = 10$ (slender beam), $\delta_{\text{shear}} / \delta_{\text{bend}} = 0.78 \times 0.01 = 0.78\%$, justifying pure Euler–Bernoulli theory.
- When $L/h = 3$ (deep stubby bracket), $\delta_{\text{shear}} / \delta_{\text{bend}} = 0.78 / 9 = 8.7\%$; for a simply supported rectangular beam under midspan load ($\delta_b = PL^3/(48EI)$, $\delta_s = \frac{3}{10}PL/(GA)$), the shear-to-bending ratio is $4\times$ larger: $\frac{\delta_s}{\delta_b} = \frac{12}{5}(1 + \nu)(h/L)^2$, reaching $34.7\%$ at $L/h = 3$!

## 5. Quantitative Scaling & Regime Comparison

| Energy Mode / Structural Regime | Strain Energy Integral | Slenderness Scaling vs. $U_{\text{bend}}$ | When Mode Must Be Retained |
| --- | --- | --- | --- |
| Axial extension / compression | $\int \frac{N^2}{2 E A}\,dx$ | $\propto (h/L)^2$ under comparable force | Trusses, cables, arches, and short frames |
| Flexural bending | $\int \frac{M^2}{2 E I}\,dx$ | $1$ (dominant in slender beams) | All beams and frames with $L/h \gtrsim 5$ |
| Transverse shear (rectangular) | $\int \frac{6 V^2}{10 G A}\,dx$ | $\frac{3}{5}(1+\nu)(h/L)^2$ (cantilever) | Deep beams ($L/h < 6$), I-beams with thin webs, sandwich cores |
| Circular shaft torsion | $\int \frac{T^2}{2 G J}\,dx$ | Comparable to $U_{\text{bend}}$ in 3D cranks | Curved brackets, helical springs, out-of-plane frames |
| Stepped rigidity $E I(x)$ | $\sum \int_{L_k} \frac{M^2}{2 E I_k}\,dx$ | Local energy concentrates where $M^2 / I_k$ peaks | Reinforcing high-moment root zones yields highest stiffness gain |

## 6. Worked Example: Propped Cantilever with Distributed and Midspan Loads

Consider a uniform propped cantilever of span $L = 3.60\text{ m}$ ($E I = 9.00\text{ MN}\cdot\text{m}^2$) clamped at $x = 0$ and resting on an unyielding roller prop at $x = L$, carrying a downward uniform load $w = 12.0\text{ kN/m}$ over $[0, L]$ plus a downward midspan force $P = 18.0\text{ kN}$ at $x = L/2 = 1.80\text{ m}$:

1. **Bending moment measured from the right prop ($u = L - x \in [0, L]$):**
   $$M(u) = R_B u - \frac{w u^2}{2} - P\left\langle u - \frac{L}{2}\right\rangle^1, \qquad \frac{\partial M}{\partial R_B} = u.$$
2. **Enforce zero vertical prop displacement ($\partial U / \partial R_B = 0$):**
   $$\int_0^L \left(R_B u^2 - \frac{w u^3}{2}\right)du - \int_{L/2}^L P\left(u - \frac{L}{2}\right)u\,du = 0$$
   $$\implies R_B\frac{L^3}{3} = \frac{w L^4}{8} + P\frac{5 L^3}{48} \implies R_B = \frac{3}{8}w L + \frac{5}{16}P.$$
3. **Substitute numerical values:**
   $$R_B = \frac{3}{8}(12.0)(3.60) + \frac{5}{16}(18.0) = 16.200 + 5.625 = 21.825\text{ kN}.$$
   Moment equilibrium at the clamped wall yields $M_A = \frac{12.0(3.60)^2}{2} + 18.0(1.80) - 21.825(3.60) = 31.590\text{ kN}\cdot\text{m}$ (hogging), and integrating $M(u)^2 / (2 E I)$ over $[0, L]$ confirms total bending strain energy $U = 43.77\text{ J}$.

## 7. Model Breakdown & Experimental Confounders

1. **Material nonlinearity and Engesser complementary energy:** Castigliano's second theorem $\delta_i = \partial U / \partial P_i$ relies strictly on linear load–displacement proportionality ($U = U^*$); for nonlinear elastic solids (such as rubber or power-law alloys), displacements equal the derivative of **complementary strain energy** $\partial U^* / \partial P_i$ rather than $\partial U / \partial P_i$.
2. **Support settlement and thermal expansion in Menabrea's theorem:** Setting $\partial U / \partial R_k = 0$ holds exclusively for unyielding isothermal supports; if a roller settles downward by $\Delta_s$ or a frame warms unevenly, $\partial U / \partial R_k$ must equal the prescribed kinematic shift, not zero.
3. **High web-shear compliance in wide-flange I-beams:** Unlike solid rectangles ($f_s = 1.20$), wide-flange I-beams carry virtually all shear inside a thin web of area $A_{\text{web}} \ll A$, raising their effective shear form factor to $f_s \approx A / A_{\text{web}} \approx 2.5\text{–}4.0$ and amplifying shear deflection noticeably even near $L/h \approx 8$.
4. **Geometric $P$–$\Delta$ coupling and contact friction:** Large axial compression softens transverse stiffness nonlinearly (violating quadratic $U(P)$), and sliding friction at pinned rollers dissipates non-conservative energy absent from elastic potentials.

All beam geometries, stiffnesses, and indeterminate solutions here are synthetic instructional models and imply no structural code certification or licensed engineering approval.
