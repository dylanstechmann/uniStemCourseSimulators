# Reactor Criticality I: Four-Factor and Six-Factor Formulas and One-Group Bare Core Buckling

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Neutron Multiplication Factor: $k_\infty$ and $k_{\text{eff}}$

A fission chain reaction sustains itself when the neutron population balances births against absorption and boundary leakage across successive generations. Defining the effective multiplication factor $k_{\text{eff}}$ as the ratio of neutrons produced in one generation to total neutrons lost by absorption and leakage in the preceding generation:
- $k_{\text{eff}} < 1$: subcritical (chain reaction decays exponentially).
- $k_{\text{eff}} = 1$: critical (steady-state self-sustaining population).
- $k_{\text{eff}} > 1$: supercritical (population grows exponentially).

For an infinite lattice with zero leakage, the infinite-medium multiplication factor $k_\infty$ follows the **four-factor formula**, tracing a generation of thermal neutrons through one complete cycle:

$$k_\infty = \eta\,f\,p\,\varepsilon.$$

Each dimensionless factor captures a distinct physical stage:
1. **Thermal fission reproduction factor ($\eta$):** Average fission neutrons emitted per thermal neutron absorbed in fuel, $\eta = \nu\,\Sigma_{f,\text{fuel}} / \Sigma_{a,\text{fuel}}$.
2. **Thermal utilization factor ($f$):** Fraction of all thermal absorptions occurring in fuel rather than moderator, structure, or coolant: $f = \Sigma_{a,\text{fuel}} / \Sigma_{a,\text{tot}}$.
3. **Resonance escape probability ($p$):** Fraction of fission neutrons slowing down past epithermal fuel resonances without parasitic capture.
4. **Fast fission factor ($\varepsilon$):** Ratio of total fission neutrons (fast plus thermal) to neutrons produced by thermal fission alone ($\varepsilon \ge 1$, typically $1.02\text{–}1.08$ in thermal lattices).

In a finite core of bounded geometry, neutrons can leak out before slowing down or before being absorbed thermally. Multiplying $k_\infty$ by fast non-leakage probability $P_{\text{FNL}}$ and thermal non-leakage probability $P_{\text{TNL}}$ produces the **six-factor formula**:

$$k_{\text{eff}} = k_\infty\,P_{\text{FNL}}\,P_{\text{TNL}} = \eta\,f\,p\,\varepsilon\,P_{\text{FNL}}\,P_{\text{TNL}}.$$

## 2. One-Group Diffusion Criticality and Buckling ($B_m^2 = B_g^2$)

To compute non-leakage probability and critical core dimensions quantitatively, couple Fick's-law diffusion to fission neutron production $S = k_\infty \Sigma_a \phi$ (using migration area $M^2 = L^2 + \tau_{\text{th}}$ in modified one-group theory, where $\tau_{\text{th}}$ is the Fermi age to thermalization, or $L^2$ in pure one-speed theory). The steady-state critical reactor equation becomes the Helmholtz eigenvalue problem:

$$-D\,\nabla^2 \phi(\mathbf{r}) + \Sigma_a\,\phi(\mathbf{r}) = k_\infty\,\Sigma_a\,\phi(\mathbf{r}) \quad \Longrightarrow \quad \nabla^2\phi(\mathbf{r}) + B_m^2\,\phi(\mathbf{r}) = 0,$$

where **material buckling** $B_m^2$ ($\text{cm}^{-2}$) depends strictly on core composition:

$$B_m^2 = \frac{k_\infty - 1}{L^2} \quad \text{(one-group)}, \qquad B_m^2 = \frac{k_\infty - 1}{M^2} \quad \text{(modified one-group, } M^2 = L^2 + \tau_{\text{th}}\text{)}.$$

Requiring the fundamental mode $\phi(\mathbf{r}) > 0$ inside the core and $\phi = 0$ on the extrapolated vacuum boundary defines the **geometric buckling** $B_g^2$ ($\text{cm}^{-2}$) for bare homogeneous geometries (with extrapolated dimensions $\tilde{a} = a + d$, $\tilde{R} = R + d$, $\tilde{H} = H + 2d$):
- **Bare slab of physical thickness $a$ (half-thickness $a/2$, or full width $a$):** Using full extrapolated width $\tilde{a} = a + 2d$, $\phi(x) = A\cos(\pi x / \tilde{a})$ gives $B_g^2 = \left(\frac{\pi}{\tilde{a}}\right)^2$.
- **Bare sphere of physical radius $R$ ($\tilde{R} = R + d$):** $\phi(r) = A\,\frac{\sin(\pi r / \tilde{R})}{r}$ gives $B_g^2 = \left(\frac{\pi}{\tilde{R}}\right)^2$.
- **Bare finite cylinder of physical radius $R$ and height $H$ ($\tilde{R} = R + d$, $\tilde{H} = H + 2d$):** $\phi(r, z) = A\,J_0(2.4048\,r / \tilde{R})\cos(\pi z / \tilde{H})$ gives:
  $$B_g^2 = \left(\frac{\nu_0}{\tilde{R}}\right)^2 + \left(\frac{\pi}{\tilde{H}}\right)^2, \qquad \nu_0 = 2.4048256.$$

A bare core is **critical** ($k_{\text{eff}} = 1$) if and only if material buckling matches geometric buckling:

$$B_m^2 = B_g^2.$$

Substituting $B_g^2$ directly yields the non-leakage probability and $k_{\text{eff}}$ for any core size:

$$P_{\text{NL}} = \frac{1}{1 + L^2 B_g^2} \quad \text{(one-group)}, \qquad k_{\text{eff}} = \frac{k_\infty}{1 + M^2 B_g^2} \quad \text{(modified one-group)}.$$

For fixed composition ($B_m^2 > 0$), minimizing the critical volume $V = \pi R^2 H$ of a bare cylinder subject to $(\nu_0 / \tilde{R})^2 + (\pi / \tilde{H})^2 = B_m^2$ (neglecting $d \ll R, H$) gives the minimum-leakage aspect ratio $H / (2R) = \frac{\pi}{\sqrt{2}\,\nu_0} \approx 0.9236$, nearly a square cylinder ($H \approx 1.847 R$).

## 3. Worked Example: Synthetic Bare Cylindrical Core Criticality

Consider a synthetic homogeneous core material with $\eta = 1.650$, $f = 0.800$, $p = 0.880$, $\varepsilon = 1.040$, thermal diffusion area $L^2 = 30.0\text{ cm}^2$, Fermi age $\tau_{\text{th}} = 45.0\text{ cm}^2$, and extrapolation distance $d = 2.20\text{ cm}$:

1. **Infinite multiplication factor and migration area:**
   $$k_\infty = 1.650 \times 0.800 \times 0.880 \times 1.040 = 1.20806, \qquad M^2 = L^2 + \tau_{\text{th}} = 30.0 + 45.0 = 75.0\text{ cm}^2.$$
2. **Material buckling (modified one-group):**
   $$B_m^2 = \frac{k_\infty - 1}{M^2} = \frac{0.20806}{75.0} = 2.7742 \times 10^{-3}\text{ cm}^{-2}.$$
3. **Evaluate a candidate bare cylinder of radius $R = 50.0\text{ cm}$ and height $H = 100.0\text{ cm}$:**
   - Extrapolated dimensions: $\tilde{R} = 50.0 + 2.20 = 52.20\text{ cm}$, $\tilde{H} = 100.0 + 2(2.20) = 104.40\text{ cm}$.
   - Geometric buckling:
     $$B_g^2 = \left(\frac{2.4048}{52.20}\right)^2 + \left(\frac{\pi}{104.40}\right)^2 = 2.1224 \times 10^{-3} + 0.9055 \times 10^{-3} = 3.0279 \times 10^{-3}\text{ cm}^{-2}.$$
4. **Effective multiplication factor:**
   $$k_{\text{eff}} = \frac{1.20806}{1 + 75.0 \times 3.0279 \times 10^{-3}} = \frac{1.20806}{1.22709} = 0.9845.$$
   Because $B_g^2 > B_m^2$, leakage is slightly too high and the bare cylinder is subcritical by $\Delta k = -0.0155$; increasing radius to $\tilde{R} = 55.6\text{ cm}$ ($R = 53.4\text{ cm}$) at $H = 100\text{ cm}$ restores $B_g^2 = B_m^2$ and $k_{\text{eff}} = 1.000$.

## 4. Model Assumptions and Scope Boundaries

One-group and modified one-group buckling models assume a spatially uniform core, separable boundary geometry, and $k_\infty > 1$ (if $k_\infty \le 1$, no finite bare core can ever reach criticality). Real heterogeneous lattices introduce spatial self-shielding, water-gap peaking, and control absorbers that require multi-group spatial diffusion or transport codes. All parameters above are synthetic teaching inputs; operational core loading, enrichment selection, and licensing analysis remain excluded.
