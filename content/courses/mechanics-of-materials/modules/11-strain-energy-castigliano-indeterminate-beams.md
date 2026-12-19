# Elastic Strain Energy, Castigliano's Second Theorem, and Statically Indeterminate Beams

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Elastic Strain Energy Across Axial, Torsional, Flexural, and Shear Modes

When conservative external loads quasi-statically deform a linear-elastic body, external work converts reversibly into internal elastic strain energy $U = \frac{1}{2}\int_V \sigma_{ij}\varepsilon_{ij}\,dV$. Integrating across beam and shaft cross sections yields the four classical structural strain-energy integrals along length $L$:

$$U = \int_0^L \frac{N(x)^2}{2 E A}\,dx + \int_0^L \frac{T(x)^2}{2 G J}\,dx + \int_0^L \frac{M(x)^2}{2 E I}\,dx + \int_0^L \frac{f_s\,V(x)^2}{2 G A}\,dx,$$

where $f_s$ is the shear form factor ($f_s = 6/5$ for a rectangular cross section and $10/9$ for a solid circle). Because strain energy depends *quadratically* on internal resultants, superposition does **not** hold for strain energy ($U(P_1 + P_2) \neq U(P_1) + U(P_2)$ unless the cross-term work $P_1 \delta_2$ vanishes). For slender beams ($L/h \ge 10$), bending energy typically exceeds transverse shear energy by two orders of magnitude.

## 2. Castigliano's Second Theorem and Dummy Load Evaluation

For any linear-elastic structure with stationary, unyielding supports, Castigliano's second theorem states that the generalized displacement $\delta_i$ (or rotation $\theta_i$) at the point of application and along the line of action of an independent generalized force $P_i$ (or couple $M_i$) equals the partial derivative of total strain energy with respect to that load:

$$\delta_i = \frac{\partial U}{\partial P_i} = \int_0^L \frac{N}{EA}\frac{\partial N}{\partial P_i}\,dx + \int_0^L \frac{T}{GJ}\frac{\partial T}{\partial P_i}\,dx + \int_0^L \frac{M}{EI}\frac{\partial M}{\partial P_i}\,dx.$$

To avoid computing $U$ first and differentiating a squared expression, differentiate **under the integral sign** before integrating. When displacement is sought at a point or direction carrying no physical load, insert a fictitious dummy force $Q$, form $M(x, Q)$ and $\partial M / \partial Q$, and set $Q = 0$ immediately inside the integrand before integrating. Crucially, setting $Q = 0$ *before* taking $\partial M/\partial Q$ destroys the derivative and yields zero erroneously.

## 3. Statically Indeterminate Beams via Castigliano Compatibility

Castigliano's theorem resolves statically indeterminate beams directly by treating each redundant support reaction $R_B$ as an unknown load and enforcing the kinematic support constraint $\partial U / \partial R_B = \Delta_B$ (zero for an unyielding prop, or $-\Delta_s$ for downward support settlement $\Delta_s$). Differentiating with respect to $R_B$ yields one linear algebraic equation per degree of static redundancy, directly recovering $R_B$ and all remaining equilibrium reactions without tracking piecewise integration constants across multiple load zones.

## 4. Worked Example: Propped Cantilever with Distributed and Midspan Loads

Consider a uniform propped cantilever of span $L = 3.60\text{ m}$ ($E I = 9.00\text{ MN}\cdot\text{m}^2$) clamped at $x = 0$ and resting on an unyielding roller prop at $x = L$, carrying a downward uniform load $w = 12.0\text{ kN/m}$ over $[0, L]$ plus a downward midspan force $P = 18.0\text{ kN}$ at $x = L/2 = 1.80\text{ m}$:

1. **Bending moment measured from the right prop ($u = L - x \in [0, L]$):**
   $$M(u) = R_B u - \frac{w u^2}{2} - P\left\langle u - \frac{L}{2}\right\rangle^1, \qquad \frac{\partial M}{\partial R_B} = u.$$
2. **Enforce zero vertical displacement at the prop ($\partial U / \partial R_B = 0$):**
   $$\int_0^L \left(R_B u^2 - \frac{w u^3}{2}\right)du - \int_{L/2}^L P\left(u - \frac{L}{2}\right)u\,du = 0$$
   $$\implies R_B \frac{L^3}{3} = \frac{w L^4}{8} + P \frac{5 L^3}{48} \implies R_B = \frac{3}{8}w L + \frac{5}{16}P.$$
3. **Substitute numbers:**
   $$R_B = \frac{3}{8}(12.0)(3.60) + \frac{5}{16}(18.0) = 16.200 + 5.625 = 21.825\text{ kN}.$$
   Moment equilibrium at the clamped wall gives $M_A = \frac{12.0(3.60)^2}{2} + 18.0(1.80) - 21.825(3.60) = 31.590\text{ kN}\cdot\text{m}$ (hogging), and integrating $M(u)^2 / (2 E I)$ yields total bending strain energy $U = 43.77\text{ J}$.

## 5. Model Boundaries

Castigliano's second theorem requires linear load-displacement elasticity (small rotations, no geometric stiffening, and no friction at roller props); for nonlinear materials, Engesser's complementary energy theorem replaces $U$ with complementary strain energy $U^*$.
