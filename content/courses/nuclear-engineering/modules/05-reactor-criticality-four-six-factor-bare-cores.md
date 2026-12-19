# Reactor Criticality I: Four-Factor and Six-Factor Formulas and One-Group Bare Core Buckling

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Neutron Multiplication Factor: $k_\infty$ and $k_{\text{eff}}$

A fission chain reaction sustains itself when neutron production balances absorption and boundary leakage across successive generations. Defining the effective multiplication factor $k_{\text{eff}}$ as the ratio of neutrons born in one generation to total neutrons lost by absorption and leakage in the preceding generation partitions core states cleanly: $k_{\text{eff}} < 1$ (subcritical decay), $k_{\text{eff}} = 1$ (steady critical), and $k_{\text{eff}} > 1$ (supercritical growth).

For an infinite lattice with zero leakage, tracing one neutron generation through thermal absorption, fission, fast amplification, and resonance moderation defines the **four-factor formula**:

$$k_\infty = \eta\,f\,p\,\varepsilon,$$

where:
1. **Thermal fission reproduction factor ($\eta$):** Average fission neutrons emitted per thermal neutron absorbed in fuel, $\eta = \nu\,\Sigma_{f,\text{fuel}} / \Sigma_{a,\text{fuel}}$.
2. **Thermal utilization factor ($f$):** Fraction of all thermal absorptions occurring in fuel rather than moderator, coolant, or structure, $f = \Sigma_{a,\text{fuel}} / \Sigma_{a,\text{tot}}$.
3. **Resonance escape probability ($p$):** Fraction of slowing-down neutrons bypassing epithermal capture resonances.
4. **Fast fission factor ($\varepsilon$):** Ratio of total fission neutrons (fast plus thermal) to neutrons produced by thermal fission alone ($\varepsilon \ge 1$).

## 2. First-Principles Derivations

### 2.1 Helmholtz Bare-Core Criticality Eigenvalue Problem

In a uniform bare multiplying core occupying domain $\mathcal{V}$ with extrapolated vacuum boundary $\partial\tilde{\mathcal{V}}$ ($\phi = 0$ on $\partial\tilde{\mathcal{V}}$), steady-state one-group neutron balance equates leakage plus absorption to fission production scaled by eigenvalue $1/k_{\text{eff}}$:

$$-D\,\nabla^2 \phi(\mathbf{r}) + \Sigma_a\,\phi(\mathbf{r}) = \frac{1}{k_{\text{eff}}}\,k_\infty\,\Sigma_a\,\phi(\mathbf{r}).$$

Dividing through by $D$ and substituting $L^2 = D/\Sigma_a$ rearranges the balance into a homogeneous **Helmholtz eigenvalue equation**:

$$\nabla^2 \phi(\mathbf{r}) + B^2\,\phi(\mathbf{r}) = 0, \qquad B^2 = \frac{k_\infty / k_{\text{eff}} - 1}{L^2}.$$

Let $\{B_n^2, \psi_n(\mathbf{r})\}$ be the complete orthogonal set of Dirichlet eigenmodes of $-\nabla^2$ on $\tilde{\mathcal{V}}$ ordered $0 < B_1^2 < B_2^2 \le B_3^2 \le \cdots$. Physically, scalar neutron flux must be strictly non-negative everywhere inside the core ($\phi(\mathbf{r}) > 0$ on $\mathcal{V}$). Because every higher harmonic $\psi_n$ ($n \ge 2$) changes sign inside $\tilde{\mathcal{V}}$, only the **fundamental mode** $\psi_1(\mathbf{r})$ is physically admissible in steady state! Its lowest eigenvalue defines the **geometric buckling** $B_g^2 \equiv B_1^2$. Equating $B^2 = B_g^2$ and defining the composition-dependent **material buckling** $B_m^2$ yields:

$$B_m^2 = \frac{k_\infty - 1}{L^2} \quad \text{(one-group)}, \qquad B_m^2 = \frac{k_\infty - 1}{M^2} \quad \text{(modified one-group, } M^2 = L^2 + \tau_{\text{th}}\text{)},$$

and criticality ($k_{\text{eff}} = 1$) occurs if and only if $B_m^2 = B_g^2$.

### 2.2 Cylindrical, Spherical, and Slab Buckling Eigenfunctions and Minimum-Volume Optimization

Solving $\nabla^2 \phi + B_g^2 \phi = 0$ by separation of variables across canonical bare geometries gives exact fundamental modes and geometric bucklings:

1. **Bare slab** ($|x| \le a/2$, full extrapolated thickness $\tilde{a} = a + 2d$): $\phi'' + B_g^2 \phi = 0$ with symmetry $\phi'(0) = 0$ and $\phi(\pm \tilde{a}/2) = 0$ selects $\phi(x) = A\cos(\pi x / \tilde{a})$, yielding $B_g^2 = (\pi / \tilde{a})^2$.
2. **Bare sphere** ($0 \le r \le R$, $\tilde{R} = R + d$): Substituting $u(r) = r\phi(r)$ converts $\frac{1}{r^2}\frac{d}{dr}\!\left(r^2\frac{d\phi}{dr}\right) + B_g^2\phi = 0$ into $u'' + B_g^2 u = 0$. Finiteness at $r = 0$ forces $u(0) = 0 \implies u(r) = A\sin(B_g r)$, and $\phi(\tilde{R}) = 0$ gives the first positive root $B_g \tilde{R} = \pi$:
   $$\phi(r) = A\,\frac{\sin(\pi r / \tilde{R})}{r}, \qquad B_g^2 = \left(\frac{\pi}{\tilde{R}}\right)^2.$$
3. **Bare finite cylinder** ($0 \le r \le R$, $|z| \le H/2$, $\tilde{R} = R + d$, $\tilde{H} = H + 2d$): Separating $\phi(r, z) = \mathcal{R}(r)\,\mathcal{Z}(z)$ splits the cylindrical Laplacian into radial and axial eigenvalues $\alpha^2 + \gamma^2 = B_g^2$:
   $$\frac{d^2\mathcal{Z}}{dz^2} + \gamma^2 \mathcal{Z} = 0 \implies \mathcal{Z}(z) = \cos\!\left(\frac{\pi z}{\tilde{H}}\right), \quad \gamma = \frac{\pi}{\tilde{H}},$$
   $$\frac{d^2\mathcal{R}}{dr^2} + \frac{1}{r}\frac{d\mathcal{R}}{dr} + \alpha^2 \mathcal{R} = 0 \implies \mathcal{R}(r) = J_0(\alpha r), \quad \alpha = \frac{\nu_0}{\tilde{R}},$$
   where $J_0$ is the zeroth-order Bessel function of the first kind (rejecting $Y_0$, which diverges at $r = 0$) and $\nu_0 = 2.4048256$ is its first zero. Combining eigenvalues gives:
   $$\phi(r, z) = A\,J_0\!\left(\frac{\nu_0 r}{\tilde{R}}\right)\cos\!\left(\frac{\pi z}{\tilde{H}}\right), \qquad B_g^2 = \left(\frac{\nu_0}{\tilde{R}}\right)^2 + \left(\frac{\pi}{\tilde{H}}\right)^2.$$

To minimize bare cylindrical critical volume $V = \pi \tilde{R}^2 \tilde{H}$ at fixed material buckling $B_m^2$ (neglecting $d \ll R, H$), form the Lagrangian $\mathcal{L} = \pi \tilde{R}^2 \tilde{H} + \lambda_{\text{Lag}}\left(\nu_0^2 \tilde{R}^{-2} + \pi^2 \tilde{H}^{-2} - B_m^2\right)$. Setting $\partial\mathcal{L}/\partial \tilde{R} = 0$ and $\partial\mathcal{L}/\partial \tilde{H} = 0$ yields:

$$\pi \tilde{R}^2 \tilde{H} = \lambda_{\text{Lag}}\,\frac{\nu_0^2}{\tilde{R}^2} = 2\lambda_{\text{Lag}}\,\frac{\pi^2}{\tilde{H}^2} \quad \Longrightarrow \quad \frac{\nu_0^2}{\tilde{R}^2} = \frac{2\pi^2}{\tilde{H}^2}.$$

Thus radial buckling takes exactly two-thirds of $B_m^2$ and axial buckling takes one-third, yielding the exact minimum-volume dimensions and aspect ratio:

$$\tilde{H}_{\text{opt}} = \frac{\sqrt{3}\,\pi}{B_m}, \qquad \tilde{R}_{\text{opt}} = \sqrt{\frac{3}{2}}\,\frac{\nu_0}{B_m}, \qquad \frac{\tilde{H}_{\text{opt}}}{2\tilde{R}_{\text{opt}}} = \frac{\pi}{\sqrt{2}\,\nu_0} \approx 0.9236, \qquad V_{\text{cyl,min}} = \frac{148.3}{B_m^3}.$$

For comparison, a sphere achieves the absolute minimum surface-to-volume ratio with $V_{\text{sph}} = \frac{4}{3}\pi(\pi/B_m)^3 = \frac{129.9}{B_m^3}$—about $12.4\%$ smaller than the optimal cylinder and $19.6\%$ smaller than a bare cube ($V_{\text{cube}} = ( \sqrt{3}\pi/B_m )^3 = 161.5 / B_m^3$).

### 2.3 Six-Factor Closure and Modified One-Group Non-Leakage

Integrating the diffusion equation over the entire core volume $\mathcal{V}$ links buckling directly to neutron leakage probability. Because $-\nabla^2 \phi = B_g^2 \phi$ throughout the fundamental mode, total leakage rate is $L_{\text{rate}} = \int_{\mathcal{V}} (-D\nabla^2 \phi)\,dV = D B_g^2 \int_{\mathcal{V}} \phi\,dV$, while total thermal absorption rate is $A_{\text{rate}} = \Sigma_a \int_{\mathcal{V}} \phi\,dV$. Hence the **thermal non-leakage probability** $P_{\text{TNL}}$ is the ratio of absorption to absorption plus leakage:

$$P_{\text{TNL}} = \frac{A_{\text{rate}}}{A_{\text{rate}} + L_{\text{rate}}} = \frac{\Sigma_a}{\Sigma_a + D B_g^2} = \frac{1}{1 + L^2 B_g^2}.$$

Separating fast slowing-down leakage via Fermi age $\tau_{\text{th}}$ (where $P_{\text{FNL}} = e^{-\tau_{\text{th}} B_g^2} \approx (1 + \tau_{\text{th}} B_g^2)^{-1}$ for small $\tau_{\text{th}} B_g^2$) closes the **six-factor formula**:

$$k_{\text{eff}} = k_\infty\,P_{\text{FNL}}\,P_{\text{TNL}} = \eta\,f\,p\,\varepsilon\,P_{\text{FNL}}\,P_{\text{TNL}}.$$

Multiplying $(1 + \tau_{\text{th}} B_g^2)(1 + L^2 B_g^2) = 1 + (L^2 + \tau_{\text{th}})B_g^2 + L^2 \tau_{\text{th}} B_g^4$ and dropping the $\mathcal{O}(B_g^4)$ leakage cross term for large cores ($M^2 B_g^2 \ll 1$) produces the **modified one-group criticality formula** with migration area $M^2 = L^2 + \tau_{\text{th}}$:

$$k_{\text{eff}} = \frac{k_\infty}{1 + M^2 B_g^2}.$$

## 3. Quantitative Scaling & Regime Comparison

| Core Geometry / Theory | Geometric Buckling $B_g^2$ | Critical Volume Coefficient ($V \cdot B_m^3$) | Peak-to-Average Flux Ratio $\phi_{\max}/\bar{\phi}$ | Regime Notes |
| --- | --- | --- | --- | --- |
| Bare slab (width $\tilde{a}$) | $(\pi / \tilde{a})^2$ | $\infty$ (1D unbounded) | $\pi / 2 = 1.571$ | Reference 1D analytical benchmark |
| Bare sphere (radius $\tilde{R}$) | $(\pi / \tilde{R})^2$ | $\dfrac{4}{3}\pi^4 = 129.9$ | $\pi^2 / 3 = 3.290$ | Minimum possible bare critical volume |
| Optimal bare cylinder ($\tilde{H} \approx 1.847\tilde{R}$) | $(\nu_0/\tilde{R})^2 + (\pi/\tilde{H})^2$ | $\dfrac{3\sqrt{3}}{2}\pi^2 \nu_0^2 = 148.3$ | $\dfrac{\pi}{2}\cdot\dfrac{\nu_0}{2 J_1(\nu_0)} = 3.639$ | Standard core envelope; $2.316$ radial $\times$ $1.571$ axial |
| Bare cube (side $\tilde{a}$) | $3(\pi/\tilde{a})^2$ | $3\sqrt{3}\pi^3 = 161.5$ | $(\pi/2)^3 = 3.876$ | Corner leakage raises required volume |
| Modified one-group vs. Fermi-age | $M^2 B_g^2 \ll 1$ | Error $\sim L^2 \tau_{\text{th}} B_g^4$ | Same fundamental mode | Underpredicts leakage slightly in small high-$B_g^2$ cores |

## 4. Worked Example: Synthetic Bare Cylindrical Core Criticality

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

## 5. Model Breakdown & Engineering Confounders

- **Lattice heterogeneity and the $f$–$p$ trade-off:** In real fuel-pin lattices, increasing the moderator-to-fuel volume ratio raises resonance escape $p$ (more moderation away from fuel) while lowering thermal utilization $f$ (more parasitic capture in moderator). Consequently, $k_\infty(V_m/V_f)$ exhibits a single peak; practical thermal cores operate strictly on the under-moderated left flank so coolant density loss lowers $k_\infty$.
- **Small-core breakdown of modified one-group leakage:** When $M^2 B_g^2 \gtrsim 0.3$, the omitted $L^2\tau_{\text{th}}B_g^4$ term and fast-neutron boundary transport effects make modified one-group theory overly optimistic; two-group or multi-group transport is mandatory.
- **Non-uniform burnup and control absorbers:** Spatially varying depletion, burnable absorbers, and control-element insertion distort the cosine/$J_0$ fundamental shape, breaking simple Helmholtz separation and altering power peaking factors.
- **No criticality when $k_\infty \le 1$:** Regardless of core size or reflector thickness, a lattice with $k_\infty \le 1$ has $B_m^2 \le 0$ and can never achieve a self-sustaining chain reaction.

All parameters above are synthetic teaching inputs; operational core loading, enrichment selection, and licensing analysis remain strictly excluded.
