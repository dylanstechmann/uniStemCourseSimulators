# Convection–Diffusion Discretization, Cell Peclet Number, Upwind vs. Central Differencing & False Diffusion

## Learning aims

Pure heat conduction and static elasticity are strictly symmetric, elliptic phenomena where disturbances propagate equally in all directions—making centered finite elements and centered finite differences naturally stable and second-order accurate. The moment bulk fluid velocity $\mathbf{u}$ enters transport equations, directional **advection (convection)** competes with isotropic **molecular diffusion**! On coarse grids where advective transport overwhelms diffusive transport across a single cell, symmetric **central differencing** loses matrix diagonal dominance and erupts into wildly non-physical node-to-node spatial wiggles (temperatures below cold inlet values or negative species concentrations!). Switching blindly to **first-order upwind (FOU)** eliminates wiggles completely—yet secretly injects massive artificial **numerical (false) diffusion** that smears sharp thermal plumes, boundary layers, and shear layers into blurred mush!

This module develops the exact quantitative theory of convection–diffusion discretization: deriving the dimensionless **cell Peclet number** ($\mathrm{Pe}$), proving the exact $|\mathrm{Pe}| \le 2$ boundedness criterion for central differencing, deriving the exact modified-equation **1D numerical diffusivity** ($\Gamma_{\mathrm{num}} = u\Delta x/2$) and **2D skew-flow false diffusion** formula of first-order upwind, and explaining how **second-order upwind / QUICK** and **Total Variation Diminishing (TVD) flux limiters** achieve sharp, wiggle-free shock and layer capture simultaneously.

## 1D steady convection–diffusion balance and the cell Peclet threshold

Consider steady 1D transport of a scalar $\phi$ (temperature or passive tracer) in a constant-density flow of velocity $u > 0$ and kinematic diffusivity $\alpha = \Gamma / \rho$ (or dynamic diffusivity $\Gamma$ with mass flux $\rho u$) across a uniform finite-volume grid of cell width $\Delta x$:

$$
\frac{d(u\,\phi)}{dx} = \frac{d}{dx}\!\left(\alpha\,\frac{d\phi}{dx}\right) \implies F_e\,\phi_e - F_w\,\phi_w = D_e\,(\phi_E - \phi_P) - D_w\,(\phi_P - \phi_W),
$$

where the uniform advective flux rate is $F = u$ and the diffusive conductance is $D = \alpha / \Delta x$. Their dimensionless ratio defines the **cell Peclet number**:

$$
\mathrm{Pe} = \frac{F}{D} = \frac{u\,\Delta x}{\alpha} = \frac{\rho\,u\,\Delta x}{\Gamma}.
$$

Notice that $\mathrm{Pe}$ is a *grid-dependent* Reynolds/Peclet number: even in a gentle laminar flow, choosing a cell spacing $\Delta x$ that is too large produces $\mathrm{Pe} \gg 2$!

### 1. Central differencing (CD) and the $|\mathrm{Pe}| \le 2$ positivity barrier

Approximating face values linearly at the midpoint ($\phi_e = \frac{1}{2}(\phi_P + \phi_E)$, $\phi_w = \frac{1}{2}(\phi_W + \phi_P)$) gives second-order $O(\Delta x^2)$ truncation error and the discrete algebraic stencil $a_P \phi_P = a_W \phi_W + a_E \phi_E$:

$$
a_W = D + \frac{F}{2} = D\left(1 + \frac{\mathrm{Pe}}{2}\right), \qquad a_E = D - \frac{F}{2} = D\left(1 - \frac{\mathrm{Pe}}{2}\right), \qquad a_P = a_W + a_E = 2D.
$$

Inspect the downstream coefficient $a_E = D(1 - \mathrm{Pe}/2)$! Discrete **Scarborough / M-matrix boundedness** (guaranteeing every interior cell value stays bounded strictly between its neighbors without spurious overshoots or undershoots) requires $a_W \ge 0$ AND $a_E \ge 0$! The instant $|\mathrm{Pe}| > 2$, coefficient $a_E$ flips **negative**, violating physical transportiveness (a warmer downstream cell artificially cools the cell upstream!) and injecting alternating $(-1)^j$ spatial oscillations across the entire grid! Eliminating central-difference wiggles without changing schemes demands refining the grid below the maximum cell width:

$$
\Delta x_{\max} = \frac{2\,\alpha}{|u|} = \frac{2\,\Gamma}{\rho\,|u|}.
$$

In high-Reynolds industrial aerodynamics or water heat exchangers ($\mathrm{Re} \sim 10^5$–$10^7$), enforcing $\mathrm{Pe} \le 2$ everywhere requires astronomically fine meshes—driving CFD toward upwind-biased schemes!

## Derivation: first-order upwind numerical diffusion, 2D skew false diffusion, and TVD limiters

### 1. Modified equation and 1D numerical diffusivity of first-order upwind (FOU)

Recognizing that flow information advects *from upstream*, **first-order upwind (FOU)** sets each face scalar strictly equal to its upstream cell center ($\phi_e = \phi_P$, $\phi_w = \phi_W$ for $u > 0$). Substituting into the cell balance yields:

$$
a_W = D + F = D(1 + \mathrm{Pe}), \qquad a_E = D, \qquad a_P = 2D + F.
$$

Every coefficient is **unconditionally positive** for ALL $\mathrm{Pe} > 0$: FOU is rock-solid, unconditionally bounded, and completely free of spatial wiggles! Yet Taylor-expanding $\phi_W = \phi_P - \Delta x\,\phi_P' + \frac{\Delta x^2}{2}\phi_P'' - \dots$ inside the discrete advection term $(u/\Delta x)(\phi_P - \phi_W)$ exposes its hidden numerical cost—the **modified differential equation** actually solved by FOU:

$$
u\,\frac{\phi_P - \phi_W}{\Delta x} = u\,\phi_P' - \underbrace{\frac{u\,\Delta x}{2}}_{\Gamma_{\mathrm{num}}}\,\phi_P'' + O(\Delta x^2) \implies u\,\phi' = \underbrace{\left(\alpha + \frac{u\,\Delta x}{2}\right)}_{\Gamma_{\mathrm{eff}}}\,\phi'' + O(\Delta x^2).
$$

Moving the leading truncation term to the right-hand side reveals an exact **artificial numerical diffusivity** $\Gamma_{\mathrm{num}} = u\Delta x / 2$ (or $\rho u\Delta x/2$ in dynamic units) and **total effective diffusivity**:

$$
\Gamma_{\mathrm{eff}} = \Gamma_{\mathrm{phys}} + \frac{u\,\Delta x}{2} = \Gamma_{\mathrm{phys}}\left(1 + \frac{\mathrm{Pe}}{2}\right).
$$

Examine the factor $1 + \mathrm{Pe}/2$! At $\mathrm{Pe} = 2$, first-order upwind already **doubles** total diffusion; at $\mathrm{Pe} = 20$, artificial numerical smearing overwhelms physical molecular diffusion by **$10$-to-$1$**!

### 2. Multi-dimensional 2D skew-flow false diffusion (de Vahl Davis & Mallinson)

In 2D and 3D flows, first-order upwind suffers an even subtler artifact whenever streamlines cross structured grid lines obliquely at angle $\theta$! Even with zero physical streamwise diffusion, projecting oblique transport onto separate $x$- and $y$-face upwind differences smears cross-stream shear layers with an effective cross-stream **false diffusivity**:

$$
\Gamma_{\mathrm{false,2D}} = \frac{U\,\Delta x\,\Delta y\,\sin(2\theta)}{4\left(\Delta y\,\sin^3\theta + \Delta x\,\cos^3\theta\right)}.
$$

Check the angular behavior immediately: when flow aligns cleanly with grid lines ($\theta = 0^\circ$ or $90^\circ$), $\sin(2\theta) = 0$ and cross-stream false diffusion vanishes! Conversely, at the worst-case $45^\circ$ diagonal alignment on a square mesh ($\Delta x = \Delta y$), $\sin(90^\circ) = 1$ and $\sin^3(45^\circ) + \cos^3(45^\circ) = 1/\sqrt{2}$, maximizing cross-stream false diffusion at:

$$
\Gamma_{\mathrm{false,2D}}(\theta = 45^\circ, \Delta x = \Delta y) = \frac{U\,\Delta x}{2\sqrt{2}} \approx 0.3536\,U\,\Delta x.
$$

### 3. Second-order upwind (SOU), QUICK, and TVD flux limiters

Higher-order upwind schemes reconstruct the face value linearly from two upstream cells (**Second-Order Upwind**, $O(\Delta x^2)$) or quadratically using two upstream plus one downstream cell (**QUICK**, $O(\Delta x^3)$ on uniform grids), slashing numerical diffusion dramatically—yet unconstrained linear/quadratic reconstructions can still overshoot sharp fronts! **Total Variation Diminishing (TVD)** schemes resolve this fundamental dilemma (Godunov's theorem forbids any *linear* monotone scheme above first order!) by inserting a nonlinear **flux limiter** $\psi(r)$ governed by the local ratio of consecutive gradients $r = (\phi_P - \phi_W)/(\phi_E - \phi_P)$:

$$
\phi_e = \phi_P + \frac{1}{2}\,\psi(r)\left(\phi_E - \phi_P\right).
$$

Inside smooth regions ($r \approx 1$), symmetric limiters like **van Leer** ($\psi(r) = \frac{r + |r|}{1 + |r|}$) or **Minmod** return $\psi(1) = 1$, recovering full second-order accuracy; near sharp discontinuities or local extrema ($r \le 0$), $\psi(r) = 0$, automatically blending locally back to monotone first-order upwind to eliminate wiggles completely!

| Advection Scheme | Formal Accuracy | Bounded / Wiggle-Free? | Artificial Diffusion | Recommended Production Role |
|---|---|---|---|---|
| Central Differencing (CD) | 2nd order $O(\Delta x^2)$ | Only if $|\mathrm{Pe}| \le 2$ | Zero (dispersive error) | Low-$\mathrm{Pe}$ DNS/LES; diffusive fluxes |
| First-Order Upwind (FOU) | 1st order $O(\Delta x)$ | Unconditionally yes | Severe ($\frac{1}{2}u\Delta x$ + 2D skew) | Startup initialization ONLY; never final answer! |
| Second-Order Upwind (SOU) | 2nd order $O(\Delta x^2)$ | Mild overshoots near jumps | Small 3rd-order dispersion | Smooth RANS momentum/energy with gradient limiter |
| TVD Limited (van Leer / Superbee) | 2nd order smooth / 1st at extrema | Strictly TVD monotone | Minimal outside steep fronts | Production CFD scalars, turbulence, and sharp fronts |

## Fully worked example

Quantify cell Peclet limits, central-difference mesh bounds, 1D numerical diffusivity, and 2D skew-flow false diffusion.

1. **Cell Peclet number and central-difference mesh threshold:**
   A laminar micro-channel carries liquid at $u = 0.250\ \mathrm{m/s}$ with thermal diffusivity $\alpha = 2.00 \times 10^{-4}\ \mathrm{m^2/s}$ on grid spacing $\Delta x = 4.00\ \mathrm{mm} = 4.00 \times 10^{-3}\ \mathrm{m}$:

$$
\mathrm{Pe} = \frac{u\,\Delta x}{\alpha} = \frac{(0.250)(4.00 \times 10^{-3})}{2.00 \times 10^{-4}} = 5.000 > 2.00\ (\text{central differencing oscillates!}).
$$

   *(Check variant: refining grid spacing to $\Delta x = 1.60\ \mathrm{mm}$ drops $\mathrm{Pe} = (0.250)(1.60 \times 10^{-3})/(2.00 \times 10^{-4}) = 2.000$, right at the exact boundedness ceiling!)*
   For a faster stream at $u = 0.400\ \mathrm{m/s}$ and $\alpha = 1.60 \times 10^{-4}\ \mathrm{m^2/s}$, the maximum wiggle-free central-difference spacing is:

$$
\Delta x_{\max} = \frac{2\,\alpha}{u} = \frac{2(1.60 \times 10^{-4})}{0.400} = 8.00 \times 10^{-4}\ \mathrm{m} = 0.800\ \mathrm{mm}.
$$

2. **1D first-order upwind numerical diffusivity and Peclet magnification:**
   At $u = 0.600\ \mathrm{m/s}$ and $\Delta x = 5.00\ \mathrm{mm} = 5.00 \times 10^{-3}\ \mathrm{m}$:

$$
\Gamma_{\mathrm{num}} = \frac{u\,\Delta x}{2} = \frac{(0.600)(5.00 \times 10^{-3})}{2} = 0.00150\ \mathrm{m^2/s}.
$$

   If physical diffusivity is $\Gamma = 0.00025\ \mathrm{m^2/s}$, then $\mathrm{Pe} = 6.00$ and the effective diffusivity ratio inflates to $\Gamma_{\mathrm{eff}}/\Gamma = 1 + \mathrm{Pe}/2 = 1 + 6.00/2 = 4.00\ \text{fold}$—meaning $75\%$ of observed thermal spreading is pure numerical artifact!

3. **2D worst-case $45^\circ$ skew-flow false diffusion:**
   A $U = 1.00\ \mathrm{m/s}$ jet crosses a uniform square grid ($\Delta x = \Delta y = 10.0\ \mathrm{mm} = 0.010\ \mathrm{m}$) at $\theta = 45^\circ$:

$$
\Gamma_{\mathrm{false,2D}} = \frac{U\,\Delta x}{2\sqrt{2}} = \frac{(1.00)(0.010)}{2.82843} = 0.003536\ \mathrm{m^2/s}.
$$

   Simply rotating the mesh to align with the primary flow direction (or upgrading to TVD second-order upwind) collapses this spurious cross-stream smearing!

## Regimes, assumptions, and non-operational scope boundaries

Running production CFD with first-order upwind solely because it converges smoothly is one of the most dangerous traps in computational engineering: smooth residual plots mask massive false diffusion that under-predicts peak thermal hot spots and smears wake separation bubbles! Always verify spatial scheme order via mesh refinement (Module 12) and switch from FOU initialization to TVD/second-order advection before extracting engineering quantities. All convection–diffusion models and worked examples in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) design stamp, no ASME BPVC or nuclear safety qualification, no FAA/EASA flight certification, no university academic credit, and no HR credentialing**.
