# Coupled Algebraic, Exponential, Trigonometric, and Conic Multi-Constraint Trade-Offs

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Multi-Domain Precalculus System Coupling

Quantitative models in engineering and applied science rarely test one equation in isolation. Instead, a single parameter vector simultaneously drives parabolic clearance, exponential settling, directional vector alignment, conic workspace shape, and infinite series convergence. Evaluating coupled models requires checking every constraint concurrently rather than optimizing one equation while breaking another.

Consider five coupled precalculus relations:
1. **Quadratic apex height:** $h_{\max} = c + \frac{b^2}{4a}$ for $h(t) = -a t^2 + b t + c$ ($a > 0$).
2. **Exponential decay envelope at $t_{\text{chk}}$:** $E = A_0 e^{-k t_{\text{chk}}}$ ($k > 0$).
3. **2D Vector scalar projection:** $p_v = \frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|} = \frac{u_x v_x + u_y v_y}{\sqrt{v_x^2 + v_y^2}}$.
4. **Conic ellipse eccentricity:** $\varepsilon = \frac{\sqrt{a_{\text{ell}}^2 - b_{\text{ell}}^2}}{a_{\text{ell}}}$ ($a_{\text{ell}} \ge b_{\text{ell}} > 0$).
5. **Infinite geometric series sum:** $S_\infty = \frac{s_1}{1 - r}$ ($|r| < 1$).

## 2. Coupled vs. Decoupled Sensitivity Levers

Inspecting which shared parameters appear in which equations identifies decoupled fixes versus tightly coupled trade-offs:
- Changing $s_1$ or geometric ratio $r$ adjusts $S_\infty$ without altering $h_{\max}$, $E$, $p_v$, or $\varepsilon$ (**decoupled lever**).
- Changing ellipse semi-minor axis $b_{\text{ell}}$ changes $\varepsilon$ cleanly without affecting quadratic apex or vector projection.
- By contrast, increasing initial time/rate $t_{\text{chk}}$ lowers exponential amplitude $E$ exponentially, whereas increasing quadratic coefficient $a$ reduces $h_{\max}$ unless $b$ or $c$ compensates.

Evaluating directional changes prevents "whack-a-mole" parameter tuning where fixing one threshold breaches another.

## 3. Worked Example: Five-Channel Constraint Evaluation

Evaluate a synthetic configuration with $a = 2.0, b = 16.0, c = 8.0$; $A_0 = 15.0, k = 0.250, t_{\text{chk}} = 10.0$; $\mathbf{u} = \langle 12, 9 \rangle\text{ m}, \mathbf{v} = \langle 3, 4 \rangle$; $a_{\text{ell}} = 10, b_{\text{ell}} = 8$; and $s_1 = 21, r = 0.70$.

1. **Quadratic apex:** $h_{\max} = 8.0 + \frac{16.0^2}{4(2.0)} = 8.0 + 32.0 = 40.0\text{ m}$ (satisfies $\ge 25.0\text{ m}$).
2. **Exponential decay:** $E = 15.0\,e^{-2.50} = 1.2313$ (satisfies $\le 1.50$).
3. **Vector projection:** $p_v = \frac{12(3) + 9(4)}{5} = \frac{72}{5} = 14.4\text{ m}$ (satisfies $\ge 12.0\text{ m}$).
4. **Conic eccentricity:** $\varepsilon = \frac{\sqrt{100 - 64}}{10} = 0.600$ (satisfies $\le 0.800$).
5. **Infinite geometric sum:** $S_\infty = \frac{21}{1 - 0.70} = 70.0$ (satisfies $\le 100.0$).

## 4. Model Assumptions and Scope Boundaries

All coupled thresholds are synthetic teaching bounds on algebraic formulas. Real physical trajectories and control loops involve differential dynamics, multivariable constraints, and uncertainty models covered in `calculus-1`, `differential-equations`, and `feedback-control`.
