# Two-Dimensional Conduction, Shape Factors, and Finite-Difference Methods

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no commercial CFD software validation or structural safety certification claims.

## 1. Multidimensional Conduction and Discrete Conservation

Real thermal hardware—buried conduits, furnace corners, electronic heat spreaders, and eccentric pipes—exhibits heat flow in two or three dimensions governed by Laplace's equation ($\nabla^2 T = 0$, steady without generation) or Poisson's equation ($\nabla^2 T + \dot{q}/k = 0$, steady with generation). Analytical separation of variables or conformal mapping yields closed-form **conduction shape factors** for clean two-isotherm domains, whereas arbitrary geometries, spatially varying convection boundaries, and transients require discretizing the domain onto a computational mesh via **control-volume finite-difference energy balances**.

Writing finite-difference stencils directly from energy conservation over each nodal cell (rather than blindly replacing derivatives) automatically preserves global heat-flux conservation across irregular walls, insulated axes of symmetry, and exposed corners—and immediately exposes the thermodynamic positivity constraints that dictate explicit time-step stability.

## 2. First-Principles Derivation

### 2.1 Conduction Shape-Factor Scaling and Buried-Pipe Method of Images

Consider steady 2D conduction with $\dot{q} = 0$ and constant $k$ between two isothermal surfaces held at $T_1$ and $T_2$. Normalizing temperature as $\theta(x, y) = (T - T_2)/(T_1 - T_2)$ reduces Laplace's equation to $\nabla^2 \theta = 0$ with $\theta = 1$ on surface 1 and $\theta = 0$ on surface 2. Because $\theta(x, y)$ depends *strictly on geometry* (independent of $k$, $T_1$, and $T_2$), integrating the conductive heat rate over surface 1 factors cleanly into geometry times conductivity times temperature difference:

$$q = \iint_{A_1} (-k\,\nabla T) \cdot \mathbf{n}\,dA = k(T_1 - T_2) \underbrace{\iint_{A_1} (-\nabla \theta) \cdot \mathbf{n}\,dA}_{S\text{ (shape factor, m)}} = S\,k\,(T_1 - T_2), \qquad R_{\text{th},2D} = \frac{1}{S k}.$$

To derive the classic **buried isothermal pipe** shape factor ($D$ diameter, length $L$, buried at centerline depth $z$ beneath an isothermal flat ground surface $y = 0$), superpose a 2D line heat source $+q'$ at $y = -z_0$ and an equal image sink $-q'$ at $y = +z_0$ in an infinite medium. By logarithmic superposition, $T(x, y) - T_2 = \frac{q'}{2\pi k}\ln\frac{r_+}{r_-}$, which vanishes identically along $y = 0$ and generates exact circular isotherms around $y = -z$. Matching the circle of diameter $D$ centered at depth $z = \sqrt{z_0^2 + (D/2)^2}$ gives the exact conformal shape factor:

$$S = \frac{2\pi L}{\operatorname{arccosh}(2z / D)} = \frac{2\pi L}{\ln\left[\frac{2z}{D} + \sqrt{\left(\frac{2z}{D}\right)^2 - 1}\right]}.$$

When burial depth satisfies $z > 1.5D$, $\sqrt{(2z/D)^2 - 1} \approx 2z/D$ within $3\%$, simplifying to the standard engineering form $S \approx \frac{2\pi L}{\ln(4z/D)}$. Similarly, a perpendicular wall-edge corner of length $L_e$ (wall thickness $L_w$) contributes extra 2D corner spreading $S_{\text{edge}} = 0.54 L_e$ beyond the 1D plane-wall segments.

### 2.2 Control-Volume Finite-Difference Stencils (Interior, Boundary, and Corners)

Discretize a 2D domain onto a uniform square grid ($\Delta x = \Delta y$) with nodal indices $(m, n)$ and unit depth into the page. Assuming all heat flows *into* the control volume centered on node $(m, n)$ and equating the sum of conductive, convective, and volumetric generation terms to zero yields exact conservative stencils:

1. **Interior node (full cell $\Delta x \times \Delta x$):** Conduction enters across four faces of area $\Delta x \cdot 1$ over distance $\Delta x$, while uniform generation releases $\dot{q}\Delta x^2$:
   $$k\Delta x \frac{T_{m+1,n} - T_{m,n}}{\Delta x} + k\Delta x \frac{T_{m-1,n} - T_{m,n}}{\Delta x} + k\Delta x \frac{T_{m,n+1} - T_{m,n}}{\Delta x} + k\Delta x \frac{T_{m,n-1} - T_{m,n}}{\Delta x} + \dot{q}\Delta x^2 = 0,$$
   which simplifies to the 5-point Poisson stencil:
   $$T_{m+1,n} + T_{m-1,n} + T_{m,n+1} + T_{m,n-1} - 4 T_{m,n} + \frac{\dot{q}\,\Delta x^2}{k} = 0.$$
   Expanding $T_{m\pm 1,n}$ and $T_{m,n\pm 1}$ in Taylor series around $(m,n)$ confirms that odd derivatives cancel identically, yielding **second-order spatial accuracy** $\mathcal{O}(\Delta x^2)$.
2. **Flat convective boundary node (half-cell $\frac{\Delta x}{2} \times \Delta x$, convecting on the right face):** Conduction crosses one full interior face ($\Delta x$) from $(m-1,n)$ and two half-faces ($\Delta x/2$) from $(m,n\pm 1)$, convection crosses length $\Delta x$ to $T_\infty$, and generation occurs over area $\Delta x^2 / 2$:
   $$k(T_{m-1,n} - T_{m,n}) + \frac{k}{2}(T_{m,n+1} - T_{m,n}) + \frac{k}{2}(T_{m,n-1} - T_{m,n}) + h\Delta x(T_\infty - T_{m,n}) + \frac{\dot{q}\Delta x^2}{2} = 0.$$
   Multiplying by $2/k$ and introducing the **mesh Biot number** $Bi_{\Delta x} = h\Delta x / k$ gives:
   $$2 T_{m-1,n} + T_{m,n+1} + T_{m,n-1} + 2 Bi_{\Delta x} T_\infty + \frac{\dot{q}\Delta x^2}{k} - 2(2 + Bi_{\Delta x})T_{m,n} = 0.$$
   Setting $Bi_{\Delta x} = 0$ immediately recovers the **adiabatic (insulated) boundary** stencil, equivalent to mirroring an imaginary ghost node $T_{m+1,n} = T_{m-1,n}$ into the interior equation.
3. **Exterior convective corner node (quarter-cell $\frac{\Delta x}{2} \times \frac{\Delta x}{2}$, convecting on top and right faces):** Two conductive half-faces ($\Delta x/2$) meet two convective half-faces (total convective length $\Delta x$), with quarter-cell generation $\dot{q}\Delta x^2 / 4$:
   $$\frac{k}{2}(T_{m-1,n} - T_{m,n}) + \frac{k}{2}(T_{m,n-1} - T_{m,n}) + h\Delta x(T_\infty - T_{m,n}) + \frac{\dot{q}\Delta x^2}{4} = 0,$$
   giving after multiplying by $2/k$:
   $$T_{m-1,n} + T_{m,n-1} + 2 Bi_{\Delta x} T_\infty + \frac{\dot{q}\Delta x^2}{2k} - 2(1 + Bi_{\Delta x})T_{m,n} = 0.$$
4. **Interior re-entrant convective corner (three-quarter cell $\frac{3}{4}\Delta x^2$):** Two full conduction faces plus two half conduction faces plus two convective half-faces yield $2(T_{m-1,n} + T_{m,n+1}) + T_{m+1,n} + T_{m,n-1} + 2 Bi_{\Delta x} T_\infty - 2(3 + Bi_{\Delta x})T_{m,n} = 0$ (for $\dot{q} = 0$).

### 2.3 Explicit FTCS Stability Criteria and von Neumann Proof

Retaining the transient storage term $\rho c_p V_{\text{cell}} \frac{T_{m,n}^{p+1} - T_{m,n}^p}{\Delta t}$ with explicit **Forward-Time Central-Space (FTCS)** evaluation of right-hand fluxes at current time level $p$ introduces the **mesh Fourier number** $Fo_{\Delta x} = \alpha \Delta t / \Delta x^2$. For a 2D interior node ($V_{\text{cell}} = \Delta x^2$, $\dot{q} = 0$):

$$T_{m,n}^{p+1} = Fo_{\Delta x}\left(T_{m+1,n}^p + T_{m-1,n}^p + T_{m,n+1}^p + T_{m,n-1}^p\right) + (1 - 4 Fo_{\Delta x}) T_{m,n}^p.$$

To prove numerical stability rigorously, substitute a 2D discrete Fourier error mode $\epsilon_{m,n}^p = G^p \exp\left(i(m\theta_x + n\theta_y)\right)$ into the homogeneous error equation. Using $e^{i\theta} + e^{-i\theta} = 2\cos\theta = 2 - 4\sin^2(\theta/2)$ yields the **von Neumann amplification factor**:

$$G(\theta_x, \theta_y) = 1 - 4 Fo_{\Delta x}\left[\sin^2\left(\frac{\theta_x}{2}\right) + \sin^2\left(\frac{\theta_y}{2}\right)\right].$$

Bounded error growth requires $|G| \le 1$ across all wave numbers $(\theta_x, \theta_y) \in [-\pi, \pi]^2$. The worst-case Nyquist checkerboard mode ($\theta_x = \theta_y = \pi$, where $\sin^2 = 1$) gives $G_{\min} = 1 - 8 Fo_{\Delta x} \ge -1 \implies Fo_{\Delta x} \le \frac{1}{4}$—matching the discrete thermodynamic positivity rule requiring the coefficient of $T_{m,n}^p$ to remain non-negative ($1 - 4 Fo_{\Delta x} \ge 0$).

Applying the same storage balance to boundary control volumes—where reduced cell volume $V_{\text{cell}}$ magnifies thermal response speed—tightens the allowable explicit time step dramatically:
- **1D interior node:** $1 - 2 Fo_{\Delta x} \ge 0 \implies Fo_{\Delta x} \le \frac{1}{2}$.
- **1D convective boundary node (half-cell $\Delta x/2$):** $1 - 2 Fo_{\Delta x}(1 + Bi_{\Delta x}) \ge 0 \implies Fo_{\Delta x}(1 + Bi_{\Delta x}) \le \frac{1}{2}$.
- **2D interior node:** $1 - 4 Fo_{\Delta x} \ge 0 \implies Fo_{\Delta x} \le \frac{1}{4}$.
- **2D flat convective boundary (half-cell $\Delta x^2 / 2$):** dividing by $\rho c_p \Delta x^2 / (2\Delta t)$ multiplies the stencil by $Fo_{\Delta x}$, giving coefficient $1 - 2 Fo_{\Delta x}(2 + Bi_{\Delta x}) \ge 0 \implies Fo_{\Delta x}(2 + Bi_{\Delta x}) \le \frac{1}{2}$.
- **2D exterior convective corner (quarter-cell $\Delta x^2 / 4$):** dividing by $\rho c_p \Delta x^2 / (4\Delta t)$ multiplies the stencil by $2 Fo_{\Delta x}$, giving coefficient $1 - 4 Fo_{\Delta x}(1 + Bi_{\Delta x}) \ge 0 \implies Fo_{\Delta x}(1 + Bi_{\Delta x}) \le \frac{1}{4}$.

In contrast, the **implicit Backward-Time Central-Space (BTCS)** scheme evaluates spatial neighbors at level $p+1$, giving $G_{\text{BTCS}} = \left\{1 + 4 Fo_{\Delta x}\left[\sin^2(\theta_x/2) + \sin^2(\theta_y/2)\right]\right\}^{-1} \in (0, 1]$, which is **unconditionally stable** for any $Fo_{\Delta x} > 0$ at the cost of solving a sparse banded matrix equation at every step.

## 3. Quantitative Scaling and Regime Comparison

| Node / Method Type | Cell Volume Fraction | Explicit FTCS Stability Bound | Maximum $\Delta t_{\max}$ Scaling | Accuracy / Computational Trade-Off |
| --- | --- | --- | --- | --- |
| 1D interior FTCS | $1$ ($\Delta x$) | $Fo_{\Delta x} \le \frac{1}{2}$ | $\Delta t_{\max} \propto \Delta x^2 / (2\alpha)$ | Explicit $\mathcal{O}(N)$ per step; $\mathcal{O}(\Delta t, \Delta x^2)$ |
| 1D convective boundary FTCS | $\frac{1}{2}$ ($\Delta x / 2$) | $Fo_{\Delta x}(1 + Bi_{\Delta x}) \le \frac{1}{2}$ | Tightens as $h\Delta x / k$ grows | Boundary controls global step if $Bi_{\Delta x} > 0$ |
| 2D interior FTCS | $1$ ($\Delta x^2$) | $Fo_{\Delta x} \le \frac{1}{4}$ | Halving $\Delta x$ cuts $\Delta t_{\max}$ by $4\times$ | Simple vectorized updates; severe fine-grid stiffness |
| 2D flat convective boundary | $\frac{1}{2}$ ($\Delta x^2 / 2$) | $Fo_{\Delta x}(2 + Bi_{\Delta x}) \le \frac{1}{2}$ | Stricter than $\frac{1}{4}$ for all $Bi_{\Delta x} > 0$ | Always tighter than 2D interior node |
| 2D exterior convective corner | $\frac{1}{4}$ ($\Delta x^2 / 4$) | $Fo_{\Delta x}(1 + Bi_{\Delta x}) \le \frac{1}{4}$ | Global bottleneck of any 2D explicit mesh | Quarter thermal mass reacts $4\times$ faster |
| 2D implicit BTCS / Crank–Nicolson | Full / fractional | Unconditionally stable ($|G| \le 1$) | Set by temporal accuracy, not stability | Sparse linear solve each step; CN achieves $\mathcal{O}(\Delta t^2, \Delta x^2)$ |

## 4. Worked Example: 2D Nodal Update and Explicit Stability Limit

Consider a steady 2D square grid ($\Delta x = \Delta y = 0.025\text{ m}$, $k = 15.0\text{ W}/(\text{m}\cdot\text{K})$, $\dot{q} = 0$) where an interior node has neighbors $T_{m+1,n} = 420.0\text{ K}$, $T_{m-1,n} = 340.0\text{ K}$, $T_{m,n+1} = 380.0\text{ K}$, and $T_{m,n-1} = 300.0\text{ K}$:
- Steady interior temperature: $T_{m,n} = \frac{420.0 + 340.0 + 380.0 + 300.0}{4} = 360.0\text{ K}$ (exact discrete harmonic mean).

Now suppose an exterior flat surface node has $h = 120.0\text{ W}/(\text{m}^2\cdot\text{K})$, $\Delta x = 0.025\text{ m}$, $k = 15.0\text{ W}/(\text{m}\cdot\text{K})$, and $\alpha = 5.00 \times 10^{-6}\text{ m}^2/\text{s}$:
- Mesh Biot number: $Bi_{\Delta x} = \frac{120.0 \times 0.025}{15.0} = 0.200$.
- Maximum stable explicit $Fo_{\Delta x}$ at the flat convective surface: $Fo_{\max} = \frac{1}{2(2 + 0.200)} = 0.2273 < 0.250$.
- Maximum stable time step: $\Delta t_{\max} = \frac{0.2273 \times 0.025^2}{5.00 \times 10^{-6}} = 28.41\text{ s}$.
- Note that if the same mesh also contains an exterior convective corner with $Bi_{\Delta x} = 0.200$, that single corner node lowers the global mesh bound further to $Fo_{\max,\text{corner}} = \frac{1}{4(1 + 0.200)} = 0.2083$ ($\Delta t_{\max} = 26.04\text{ s}$).

## 5. Model Breakdown and Experimental Confounders

- **Grid-convergence illusion vs. stability:** Satisfying $Fo_{\Delta x} \le Fo_{\max}$ prevents exponential blow-up, but does not verify spatial accuracy; sharp corners and singular flux discontinuities (step jumps between isothermal and insulated segments) require local mesh refinement and Richardson extrapolation checks ($\Delta x$, $\Delta x/2$, $\Delta x/4$).
- **Crank–Nicolson non-physical oscillations at high $Fo_{\Delta x}$:** Although Crank–Nicolson is unconditionally $L_2$-stable, its amplification factor $G_{\text{CN}} = \frac{1 - 2 Fo_{\Delta x}(\cdots)}{1 + 2 Fo_{\Delta x}(\cdots)}$ turns negative at large $Fo_{\Delta x}$, creating ringing near sudden boundary step changes unless damped with initial BTCS sub-steps.
- **Harmonic vs. arithmetic conductivity averaging across material interfaces:** At a step discontinuity between metal ($k_1$) and insulation ($k_2$), arithmetic averaging of $k$ across the interface face violates flux continuity; conservative finite-volume formulations must use the harmonic mean $k_e = 2 k_1 k_2 / (k_1 + k_2)$.
- **Iterative convergence stagnation in steady Gauss–Seidel/SOR:** Stopping iterative solvers when successive updates $|T^{(k+1)} - T^{(k)}|$ drop below $10^{-3}\text{ K}$ can leave large true residual errors on fine grids because low-frequency modes decay slowly ($1 - \mathcal{O}(\Delta x^2)$ per sweep); always verify global energy balance ($\sum q_{\text{in}} + \sum \dot{q} V = \sum q_{\text{out}}$) directly.
- **Curved-boundary staircasing error:** Approximating circular pipes or fillets with square grids overestimates wetted perimeter by up to $4/\pi - 1 \approx 27\%$, distorting convective boundary fluxes unless boundary-fitted finite-volume or finite-element cells are used.

All grid geometries, conductivities, and boundary parameters above are synthetic pedagogical models without commercial CFD software validation or structural safety certification claims.
