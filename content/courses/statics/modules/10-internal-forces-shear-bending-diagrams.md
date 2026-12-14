# Internal Forces, Shear-Force and Bending-Moment Diagrams, and Differential Load Relations

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Method of Sections for Internal Resultants and Sign Convention

Before calculating flexural stress or beam deflection in `mechanics-of-materials`, statics determines the internal **axial force** $N(x)$, **transverse shear force** $V(x)$, and **bending moment** $M(x)$ carried across any cross section $x$. Cutting a 2D horizontal beam at $x$ and exposing the right face of the left segment defines the universal engineering sign convention:
- **Positive axial force ($N > 0$):** Pulls outward (tension).
- **Positive shear force ($V > 0$):** Points downward on the right face of a left segment (clockwise rotation tendency).
- **Positive bending moment ($M > 0$):** Acts counterclockwise on the right face of a left segment, producing **sagging** curvature (concave upward, compressing top fibers and tensioning bottom fibers).

## 2. Differential and Integral Load-Shear-Moment Equations

Isolating an infinitesimal beam slice of length $dx$ carrying a **downward** distributed load intensity $w(x)$ ($\text{kN/m}$) yields two exact differential relationships away from concentrated point loads and couples:

$$\frac{dV}{dx} = -w(x), \qquad \frac{dM}{dx} = V(x).$$

Integrating between stations $x_1$ and $x_2$ gives graphical diagram rules:
1. $\Delta V = -\int_{x_1}^{x_2} w(x)\,dx$ equals the negative area under the downward load curve.
2. $\Delta M = \int_{x_1}^{x_2} V(x)\,dx$ equals the net area under the shear diagram.
3. Moving left to right across an upward point load $+R$, $V(x)$ jumps **upward** by $+R$ (and drops by $-P$ across a downward point load $P$).
4. Moving left to right across a **clockwise** external couple $M_0$, $M(x)$ jumps **upward** by $+M_0$ (and drops by $-M_0$ across a counterclockwise couple).
5. Because $dM/dx = V(x)$, local extrema of bending moment $M(x)$ occur wherever $V(x) = 0$ or jumps sign across zero.

## 3. Worked Example: Simply Supported Beam Shear and Moment Peak

Consider a $6.00\text{ m}$ simply supported beam (pin at $A(0)$, roller at $B(6.00\text{ m})$) carrying a uniform downward load $w = 8.00\text{ kN/m}$ over the entire span:

1. **Support reactions:** By symmetry, $R_A = R_B = \frac{8.00 \times 6.00}{2} = 24.0\text{ kN}$.
2. **Shear diagram $V(x)$:** At $x = 0^+$, $V(0^+) = +24.0\text{ kN}$. Integrating $dV/dx = -8.00$ yields linear shear $V(x) = 24.0 - 8.00x\text{ kN}$, crossing zero at midspan $x = 3.00\text{ m}$ and reaching $-24.0\text{ kN}$ at $x = 6.00^-$.
3. **Bending moment diagram $M(x)$:** Starting from $M(0) = 0$, the triangular positive shear area from $0$ to $3.00\text{ m}$ yields peak sagging moment:
   $$M_{\max} = M(3.00) = \frac{1}{2}(24.0)(3.00) = 36.0\text{ kN}\cdot\text{m} = \frac{w L^2}{8},$$
   returning symmetrically to $M(6.00) = 0$ across the negative shear triangle.

## 4. Model Assumptions and Scope Boundaries

Shear and moment diagrams assume slender Euler–Bernoulli geometry with loads applied along the shear center and neglect self-weight unless included in $w(x)$. Sizing beams against allowable bending stress, shear yielding, or deflection belongs to `mechanics-of-materials` and never constitutes PE structural design or building-code approval.
