# Incompressible Navier–Stokes Pressure–Velocity Coupling (SIMPLE / PISO) & Checkerboard Avoidance

## Learning aims

Solving the compressible Euler or Navier–Stokes equations gives every conserved variable—density, momentum, and energy—its own explicit evolution equation, with pressure recovered algebraically from an equation of state $p(\rho, T)$. In low-Mach **incompressible flow** ($\mathrm{Ma} < 0.3$, constant density $\rho$), that direct link disappears completely! Pressure $p$ has **zero time derivative** and does not even appear in the continuity equation $\nabla\cdot\mathbf{u} = 0$; instead, pressure acts as a global, instantaneous **Lagrange multiplier** enforcing a divergence-free velocity field everywhere simultaneously. Worse still, storing pressure and velocity at the same cell centers (**collocated grid**) and differentiating pressure with naive central differences makes the momentum equations completely blind to high-frequency alternating **odd–even pressure checkerboards**, destroying solution stability unless cured via **staggered MAC grids** or **Rhie–Chow momentum interpolation**!

Building on fluid mechanics (`fluid-mechanics`) and Modules 6–8, this module analyzes the incompressible saddle-point structure, proves mathematically why collocated central differencing decouples odd–even pressure modes, derives **Rhie–Chow collocated face-velocity dissipation**, formulates the **SIMPLE (Semi-Implicit Method for Pressure-Linked Equations)** pressure-correction Poisson equation and under-relaxation strategy, and contrasts steady **SIMPLE** against transient two-corrector **PISO (Pressure-Implicit with Splitting of Operators)** splitting.

## Saddle-point continuity coupling and the collocated pressure checkerboard pathology

The incompressible Navier–Stokes equations express vector momentum balance coupled to the kinematic solenoidal constraint:

$$
\rho\frac{\partial \mathbf{u}}{\partial t} + \rho(\mathbf{u}\cdot\nabla)\mathbf{u} = -\nabla p + \mu\nabla^2\mathbf{u} + \mathbf{f}_b, \qquad \nabla\cdot\mathbf{u} = 0.
$$

Taking the divergence of the momentum equation produces an elliptic **pressure Poisson equation** linking pressure instantaneously across the entire domain. Yet watch what happens when a naive finite-volume code stores $u_i$ and $p_i$ at identical cell centers $x_i = i\Delta x$ on a 1D uniform mesh and evaluates the pressure gradient at cell $i$ via central differencing of linearly interpolated face pressures:

$$
\left(\frac{\partial p}{\partial x}\right)_i \approx \frac{p_{i+1/2} - p_{i-1/2}}{\Delta x} = \frac{\frac{1}{2}(p_{i+1} + p_i) - \frac{1}{2}(p_i + p_{i-1})}{\Delta x} = \frac{p_{i+1} - p_{i-1}}{2\,\Delta x}.
$$

Notice that **$p_i$ cancels out completely!** Now inject a violent sawtooth **checkerboard pressure field** $p_i = 100$ at even cells and $p_i = 0$ at odd cells ($p = [100, 0, 100, 0, \dots]\ \mathrm{Pa}$). At EVERY cell $i$, $p_{i+1} - p_{i-1} = 0$ identically! The momentum equation perceives a completely flat zero pressure gradient—allowing arbitrary wild checkerboard pressure oscillations to contaminate the solution undetected!

Two classic CFD architectures eliminate odd–even pressure–velocity decoupling completely:
1. **Staggered MAC (Marker-and-Cell) grid (Harlow & Welch):** Store scalar pressure $p$ at cell centers $(i, j)$ while storing normal velocities $u$ at vertical cell faces $(i \pm \frac{1}{2}, j)$ and $v$ at horizontal faces $(i, j \pm \frac{1}{2})$. The pressure force driving velocity $u_{i+1/2}$ then uses the compact adjacent difference $(p_{i+1} - p_i)/\Delta x$, which responds with full strength to every alternating mode! However, staggered grids become book-keeping nightmares on general unstructured polyhedral meshes.
2. **Collocated grid with Rhie–Chow momentum interpolation (standard in OpenFOAM, Fluent, STAR-CCM+):** Keep all variables at cell centers for arbitrary unstructured meshes, but compute the mass-conserving **face velocity** $u_f$ by blending linearly interpolated momentum velocity with the difference between the **compact face pressure gradient** and the **interpolated cell-center pressure gradient**:

$$
u_f = \overline{u}_f - \left(\frac{\Delta V}{a_P}\right)_f\left[\left(\frac{\partial p}{\partial x}\right)_f^{\text{compact}} - \overline{\left(\frac{\partial p}{\partial x}\right)}_f^{\text{cell}}\right].
$$

Check how Rhie–Chow acts on BOTH smooth and checkerboard fields! For a smooth linear pressure gradient, the compact face difference $(p_E - p_P)/\Delta x$ equals the averaged cell-center gradient identically, so the extra bracket **vanishes** (preserving full second-order accuracy!). For a checkerboard pressure field $[100, 0, 100, 0]\ \mathrm{Pa}$, the averaged cell-center gradient $\overline{\nabla p}_f = 0$ while the compact face difference $(p_E - p_P)/\Delta x = \mp 100/\Delta x$ fires at full amplitude, injecting an exact fourth-order pressure-smoothing velocity term that crushes checkerboard modes instantly!

## Derivation: SIMPLE pressure-correction equations, under-relaxation, and PISO splitting

### 1. The SIMPLE predictor–corrector algorithm (Patankar & Spalding)

Write the discretized $x$-momentum equation for staggered face velocity $u_e$ (or Rhie–Chow face velocity) separating its diagonal coefficient $a_e$, off-diagonal neighbor sum $\sum a_{\mathrm{nb}} u_{\mathrm{nb}}$, and compact pressure force $A_e(p_P - p_E)$:

$$
a_e\,u_e = \sum a_{\mathrm{nb}}\,u_{\mathrm{nb}} + A_e\,(p_P - p_E) + b_e.
$$

1. **Momentum predictor:** Using a guessed pressure field $p^*$, solve the momentum system for intermediate velocity field $u^*$:

$$
a_e\,u_e^* = \sum a_{\mathrm{nb}}\,u_{\mathrm{nb}}^* + A_e\,(p_P^* - p_E^*) + b_e.
$$

   In general, $u^*$ does NOT satisfy discrete continuity—cell $P$ exhibits a nonzero mass-imbalance source $b_P = \sum_f \rho A_f u_f^*$ (in 1D, $b_P = \rho A(u_w^* - u_e^*)$).
2. **Velocity and pressure corrections:** Define corrections $p = p^* + p'$ and $u = u^* + u'$. Subtracting the predictor from the exact momentum equation yields:

$$
a_e\,u_e' = \underbrace{\sum a_{\mathrm{nb}}\,u_{\mathrm{nb}}'}_{\text{dropped in SIMPLE!}} + A_e\,(p_P' - p_E').
$$

   **The defining SIMPLE approximation drops the neighbor velocity-correction sum $\sum a_{\mathrm{nb}} u_{\mathrm{nb}}'$**, leaving a purely local algebraic relation between velocity correction and pressure-correction gradient:

$$
u_e' = d_e\,(p_P' - p_E'), \qquad d_e = \frac{A_e}{a_e}.
$$

3. **Pressure-correction Poisson equation:** Substituting $u_e = u_e^* + d_e(p_P' - p_E')$ into discrete continuity $\sum_f \rho A_f u_f = 0$ yields a symmetric positive definite elliptic Poisson equation for $p'$ driven by the continuity mass-source imbalance $b_P$:

$$
a_P^{p'}\,p_P' = \sum_{\mathrm{nb}} a_{\mathrm{nb}}^{p'}\,p_{\mathrm{nb}}' + b_P, \qquad a_E^{p'} = \rho\,A_e\,d_e, \qquad b_P = \rho\,A\left(u_w^* - u_e^*\right).
$$

4. **Under-relaxation for steady convergence:** Because dropping $\sum a_{\mathrm{nb}} u_{\mathrm{nb}}'$ causes $p'$ to **over-predict** the true pressure change (even though velocity corrections $u'$ enforce exact continuity immediately!), updating $p = p^* + p'$ unrelaxed causes divergence! SIMPLE therefore applies **explicit pressure under-relaxation** ($\alpha_p \in (0.1, 0.4)$) together with implicit momentum under-relaxation ($\alpha_u \in (0.5, 0.8)$), obeying the classic Patankar–Perić optimal heuristic $\alpha_u + \alpha_p \approx 1.0$:

$$
p^{\mathrm{new}} = p^* + \alpha_p\,p', \qquad u_e^{\mathrm{new}} = u_e^* + d_e\,(p_P' - p_E').
$$

   At final convergence ($p' \to 0$, $u' \to 0$), the dropped neighbor term $\sum a_{\mathrm{nb}} u_{\mathrm{nb}}'$ vanishes identically, so SIMPLE recovers the EXACT unapproximated discrete Navier–Stokes solution!

### 2. PISO (Issa) and PIMPLE for transient flows

Dropping $\sum a_{\mathrm{nb}} u_{\mathrm{nb}}'$ makes SIMPLE slow inside transient time steps because dozens of outer iterations would be needed per $\Delta t$. **PISO** keeps the transient algorithm non-iterative at moderate $\mathrm{CFL} \lesssim 1$ by performing **one momentum predictor followed by two (or more) pressure-correction steps**: the first corrector computes $p'$ and $u^{**}$ exactly like SIMPLE, and the **second corrector explicitly restores the dropped neighbor velocity-correction term** $\sum a_{\mathrm{nb}} u_{\mathrm{nb}}'$ to solve a second Poisson equation for $p''$! This reduces temporal splitting error to $O(\Delta t^3)$ without under-relaxation. **PIMPLE** (OpenFOAM's transient workhorse) simply wraps PISO inner correctors inside outer SIMPLE under-relaxed loops to permit larger transient Courant numbers ($\mathrm{CFL} > 1$).

| Coupling Algorithm | Primary Flow Regime | Neighbor $u'_{\mathrm{nb}}$ Handling | Under-Relaxation Needed? | Typical Cost per Step |
|---|---|---|---|---|
| **SIMPLE** | Steady incompressible RANS/laminar | Dropped (recovers at convergence) | Yes ($\alpha_u \approx 0.7$, $\alpha_p \approx 0.3$) | 1 momentum + 1 pressure Poisson / outer iter |
| **SIMPLEC** | Steady incompressible (faster) | Approximated via $(a_e - \sum a_{\mathrm{nb}})$ | Mild ($\alpha_p \approx 0.7$–$1.0$) | 1 momentum + 1 pressure Poisson / outer iter |
| **PISO** | Transient LES/DNS/URANS ($\mathrm{CFL} \le 1$) | Restored in 2nd pressure corrector | None (time-accurate!) | 1 momentum + 2 pressure Poissons / $\Delta t$ |
| **PIMPLE** | Transient stiff flows ($\mathrm{CFL} > 1$) | Outer SIMPLE + inner PISO | Outer yes; final step $\alpha = 1$ | Multiple outer loops + inner PISO |

## Fully worked example

Compute staggered SIMPLE velocity correction, pressure under-relaxation, Rhie–Chow checkerboard dissipation, continuity mass residual, and relaxation pairing.

1. **1D staggered-grid SIMPLE velocity correction ($u_e'$):**
   Given cell face area $A_e = 0.010\ \mathrm{m^2}$, momentum diagonal $a_e = 2.50\ \mathrm{kg/s}$, and solved pressure-correction difference $p_P' - p_E' = 40.0\ \mathrm{Pa}$:

$$
d_e = \frac{A_e}{a_e} = \frac{0.010}{2.50} = 4.00 \times 10^{-3}\ \mathrm{m^2\cdot s/kg}, \qquad u_e' = d_e\,(p_P' - p_E') = (4.00 \times 10^{-3})(40.0) = 0.160\ \mathrm{m/s}.
$$

   *(Check variant: increasing the pressure-correction drop to $p_P' - p_E' = 75.0\ \mathrm{Pa}$ increases the velocity correction linearly to $u_e' = (4.00 \times 10^{-3})(75.0) = 0.300\ \mathrm{m/s}$.)*

2. **SIMPLE under-relaxed pressure update and heuristic pairing:**
   - Starting from guessed cell pressure $p^* = 101{,}200\ \mathrm{Pa}$ with raw solved correction $p' = 450.0\ \mathrm{Pa}$ and pressure relaxation factor $\alpha_p = 0.30$:

$$
p^{\mathrm{new}} = p^* + \alpha_p\,p' = 101{,}200 + 0.30(450.0) = 101{,}335\ \mathrm{Pa}.
$$

   - With momentum under-relaxation set at $\alpha_u = 0.70$, the Patankar–Perić heuristic selects $\alpha_p = 1 - \alpha_u = 0.30$ to balance momentum lag against pressure-correction overshoot.

3. **Rhie–Chow collocated checkerboard velocity dissipation:**
   Inspect a 1D collocated mesh ($\Delta x = 0.010\ \mathrm{m}$) carrying a pure alternating pressure checkerboard $p = [100, 0, 100, 0]\ \mathrm{Pa}$ with momentum coefficient ratio $(\Delta V / a_P)_f = 5.00 \times 10^{-5}\ \mathrm{m^2\cdot s/kg}$. At every cell center, the central gradient $(p_{i+1} - p_{i-1})/(2\Delta x) = 0$, so $\overline{\nabla p}_f = 0$, whereas the compact face difference at face $e$ between $p_P = 100\ \mathrm{Pa}$ and $p_E = 0\ \mathrm{Pa}$ is $(p_E - p_P)/\Delta x = -10{,}000\ \mathrm{Pa/m}$:

$$
\left|\Delta u_{\mathrm{RC}}\right| = \left(\frac{\Delta V}{a_P}\right)_f \left|\frac{p_E - p_P}{\Delta x} - 0\right| = (5.00 \times 10^{-5})(10{,}000) = 0.500\ \mathrm{m/s}!
$$

   This strong corrective face velocity injects immediate mass divergence into the pressure-correction Poisson equation, wiping out the checkerboard mode cleanly!

4. **1D continuity mass-imbalance source ($b_P$):**
   For water ($\rho = 1000\ \mathrm{kg/m^3}$) entering a control volume of area $A = 0.0050\ \mathrm{m^2}$ with predicted face speeds $u_w^* = 1.25\ \mathrm{m/s}$ and $u_e^* = 1.05\ \mathrm{m/s}$:

$$
b_P = \rho\,A\,(u_w^* - u_e^*) = (1000)(0.0050)(1.25 - 1.05) = 1.000\ \mathrm{kg/s},
$$

   requiring positive cell pressure correction $p_P'$ to accelerate outflow $u_e$ and decelerate inflow $u_w$ until net mass imbalance vanishes!

## Regimes, assumptions, and non-operational scope boundaries

Standard incompressible SIMPLE and PISO formulations assume constant fluid density and low Mach number ($\mathrm{Ma} < 0.3$); transonic or supersonic compressible flows require density-based Riemann solvers or pressure-based compressible SIMPLE variants incorporating the ideal-gas density correction $\rho' = p'/(RT)$. In strongly swirling flows or tight unstructured meshes with severe non-orthogonality ($\theta_{\mathrm{no}} > 60^\circ$), multiple non-orthogonal pressure correctors inside each SIMPLE/PISO iteration are mandatory to prevent divergence. All CFD coupling algorithms and numerical exercises in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) design stamp, no ASME BPVC or nuclear thermal-hydraulics qualification, no FAA/EASA aerodynamic certification, no university academic credit, and no HR credentialing**.
