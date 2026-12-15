# Cumulative Quantitative Synthesis: End-to-End Multi-Regime Fluid Conservation Audit

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no industrial system qualification or regulatory claims.

## 1. Chaining Multi-Regime Conservation Laws

Practical fluid systems rarely inhabit a single idealized regime. A reservoir feeds a viscous conduit (internal Moody friction and minor losses), exits as a high-speed jet (integral momentum thrust), impinges on an external surface (boundary-layer growth and drag), spills into an open spillway (Froude specific energy and hydraulic jump), or accelerates a gas stream toward choking ($M = 1$). Tracing conserved quantities—mass, linear momentum, angular momentum, and mechanical/total energy—keeps sub-models physically consistent across every interface.

For example, when a large open tank of surface elevation $H_{\text{res}}$ above a free atmospheric outlet drains through a uniform pipe of diameter $D$, length $L$, Darcy friction factor $f$, and minor loss sum $\sum K_L$, the steady energy equation gives:
$$H_{\text{res}} = \left(1 + f\frac{L}{D} + \sum K_L\right)\frac{V^2}{2g} \implies V = \sqrt{\frac{2 g H_{\text{res}}}{1 + f\frac{L}{D} + \sum K_L}}.$$
Here the leading $1$ represents kinetic exit head $V^2/(2g)$ leaving the control volume, while $f(L/D) + \sum K_L$ accounts for irreversible viscous dissipation. Once $V$ is known, mass conservation yields $Q = (\pi D^2/4)V$, integral momentum gives nozzle anchoring thrust $F = \rho Q V$, and checking $Re_D = V D / \nu$ confirms whether the assumed $f$ matches the Colebrook/Moody curve.

## 2. Asymptotic Sanity Limits Across Fluid Regimes

Checking limiting regimes catches algebraic errors immediately:
- **Frictionless Torricelli limit ($f \to 0, \sum K_L \to 0$):** pipe exit velocity collapses to $V \to \sqrt{2 g H_{\text{res}}}$.
- **Long-pipe viscous limit ($f L / D \gg 1 + \sum K_L$):** exit kinetic head becomes negligible and $V \propto \sqrt{D H_{\text{res}} / (f L)}$.
- **Incompressible gas limit ($M \to 0$):** expanding $(1 + \frac{\gamma-1}{2}M^2)^{\gamma/(\gamma-1)} \approx 1 + \frac{\gamma}{2}M^2$ recovers Bernoulli stagnation pressure $p_0 - p \approx \frac{1}{2}\rho V^2$ because $\gamma p M^2 = \rho c^2 M^2 = \rho V^2$.
- **Weak hydraulic jump ($Fr_1 \to 1^+$):** Belanger's ratio $y_2 / y_1 \to 1$ and jump head loss $h_L \propto (y_2 - y_1)^3$ vanishes at third order!

## 3. Uncertainty Propagation in Chained Fluid Equations

Because Darcy head loss scales quadratically with velocity ($h_f \propto V^2$) and inversely with the fifth power of diameter at fixed volumetric flow rate ($h_f \propto Q^2 / D^5$), a $\pm 2\%$ uncertainty in internal pipe diameter $D$ (due to scaling, fouling, or manufacturing tolerance) propagates into a $\pm 10\%$ uncertainty in friction head loss! Similarly, near the drag-crisis or laminar-turbulent transition bands, small surface-roughness or freestream-turbulence shifts trigger discrete step changes in $f$ or $C_D$ that dominate smooth parameter uncertainty.

## 4. Worked Example: Synthetic Reservoir–Pipe–Jet Audit

A large water reservoir ($\rho = 998\text{ kg/m}^3$, $\nu = 1.00 \times 10^{-6}\text{ m}^2/\text{s}$) stands $H_{\text{res}} = 20.0\text{ m}$ above a horizontal $D = 0.100\text{ m}$, $L = 50.0\text{ m}$ discharge pipe ($f = 0.020$, $\sum K_L = 3.00$) discharging freely to atmosphere:
1. **Steady discharge velocity and flow rate:**
   $$V = \sqrt{\frac{2 \times 9.81 \times 20.0}{1 + 0.020(500) + 3.00}} = \sqrt{\frac{392.4}{14.00}} = 5.294\text{ m/s}, \qquad Q = 7.854 \times 10^{-3} \times 5.294 = 0.04158\text{ m}^3/\text{s}.$$
2. **Reynolds check:** $Re_D = 5.294 \times 0.100 / 10^{-6} = 5.294 \times 10^5$ (turbulent).
3. **Free-jet thrust on a flat normal plate:** $F = \rho Q V = 998 \times 0.04158 \times 5.294 = 219.7\text{ N}$.

## 5. Model Assumptions and Scope Boundaries

Chaining lumped 1D models assumes steady fully developed profiles between fittings, negligible fluid–structure interaction, and non-cavitating single-phase flow. All parameters are synthetic teaching numbers and confer no engineering design approval.
