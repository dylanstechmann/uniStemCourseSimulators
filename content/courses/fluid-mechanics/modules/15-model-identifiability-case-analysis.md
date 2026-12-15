# Case Analysis: Model Discrimination and Parameter Identifiability in Synthetic Fluid Systems

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental instrumentation certification, hydraulic-code licensing, or clinical claims.

## 1. Why Single-Point Matches Fail Identifiability

Fitting a physical model to a single scalar measurement frequently leaves parameters **unidentifiable**: infinitely many distinct parameter pairs reproduce the exact same observation. Three canonical fluid-mechanics degeneracies illustrate the issue:
1. **Distributed Friction vs. Local Minor Losses:** At fixed pipe length-to-diameter ratio $L/D$ in the fully rough turbulent regime, head loss $h_L = \left(f\frac{L}{D} + \sum K_L\right)\frac{V^2}{2g}$ depends only on the single sum $K_{\text{eff}} = f(L/D) + \sum K_L$. Changing velocity $V$ at fixed $L/D$ leaves $f$ and $\sum K_L$ strictly collinear unless $Re$ shifts $f$ strongly!
2. **Laminar Viscosity vs. Entrance/Fitting Loss:** Measuring $\Delta p$ across a short capillary at a single low flow rate $Q$ cannot separate Hagen–Poiseuille viscous loss ($\Delta p \propto \mu L Q / D^4$) from quadratic entrance/exit losses ($\propto \rho Q^2 / D^4$).
3. **Drag Decomposition ($C_{D,0}$ vs. $e$):** Measuring total aircraft drag at a single lift coefficient $C_L$ satisfies $C_D = C_{D,0} + C_L^2 / (\pi e AR)$, tracing a curve of indistinguishable $(C_{D,0}, e)$ pairs.

## 2. Orthogonal Perturbations That Break Degeneracy

Breaking collinearity requires varying the independent factor that multiplies one parameter differently from the other:
- **Varying pipe length $L$ at fixed fittings and diameter** (or measuring intermediate piezometer taps along a straight run): the spatial slope $dh_L / dx = (f/D)(V^2/2g)$ isolates $f$ directly, leaving the intercept at $L \to 0$ to identify $\sum K_L$.
- **Sweeping flow rate $Q$ across orders of magnitude:** plotting $\Delta p / Q$ versus $Q$ turns Hagen–Poiseuille + minor-loss pressure drop into a line whose $Q \to 0$ intercept gives $\frac{128\mu L}{\pi D^4}$ and whose slope isolates quadratic kinetic losses.
- **Sweeping angle of attack / $C_L$:** plotting measured $C_D$ versus $C_L^2$ yields $C_{D,0}$ as the zero-lift intercept and $1/(\pi e AR)$ as the linear slope.

## 3. Worked Example: Separating Distributed Friction from Minor Losses

Suppose two candidate hydraulic models are proposed for a rough pipeline:
- **Model A:** $f_A = 0.020$, $\sum K_A = 4.00$.
- **Model B:** $f_B = 0.024$, $\sum K_B = 2.00$.

At $L/D = 500$, both yield $K_{\text{eff}} = f(500) + \sum K = 14.00$ identically! Varying flow velocity at $L/D = 500$ cannot distinguish them in the fully rough limit. However, testing a shorter straight section at $L/D = 200$ and $V = 2.83\text{ m/s}$ ($V^2/(2g) = 0.4082\text{ m}$) gives:
- **Model A:** $K_{\text{eff},A} = 0.020(200) + 4.00 = 8.00 \implies h_{L,A} = 8.00 \times 0.4082 = 3.266\text{ m}$.
- **Model B:** $K_{\text{eff},B} = 0.024(200) + 2.00 = 6.80 \implies h_{L,B} = 6.80 \times 0.4082 = 2.776\text{ m}$.

The $0.490\text{ m}$ head separation cleanly discriminates between distributed wall roughness and local fitting losses.

## 4. Model Assumptions and Scope Boundaries

Identifiability analysis applies to idealized algebraic equations with noise-free synthetic parameters. Real-world experimental discrimination also requires accounting for measurement uncertainty, sensor bias, flow-development entrance lengths, and valve-loss Reynolds dependence. Nothing in this synthetic case confers laboratory accreditation, PE engineering certification, pipeline safety clearance, or clinical hemodynamic guidance.
