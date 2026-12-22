# Hessians, constraints and boundary optima

## Learning objectives

1. Solve stationary equations and classify a smooth two-variable point using its Hessian.
2. Apply regular equality-constraint conditions and interpret a multiplier's convention.
3. Compare feasible interior and boundary candidates instead of assuming every stationary point is optimal.

## Stationary equations together

For a differentiable function on an open region, an interior local extremum must satisfy all component stationarity equations simultaneously: $\nabla f(x, y) = (f_x, f_y) = (0, 0)$. A zero derivative in one coordinate still allows descent or ascent along another coordinate.

Consider the synthetic quadratic objective $f(x, y) = x^2 + 2xy + 3y^2 - 4x - 8y$. Setting both partial derivatives to zero yields a coupled linear system:

$$
\begin{aligned}
f_x(x, y) &= 2x + 2y - 4 = 0, \\
f_y(x, y) &= 2x + 6y - 8 = 0.
\end{aligned}
$$

Subtracting the first equation from the second gives $4y - 4 = 0$, so $y = 1$, and back-substituting gives $x = 1$. At this unique stationary point $(1, 1)$, the objective value is $f(1, 1) = 1 + 2 + 3 - 4 - 8 = -6$.

Its Hessian matrix $H_f$ and determinant $D = \det H_f = f_{xx} f_{yy} - f_{xy}^2$ are

$$
H_f = \begin{bmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{bmatrix}
= \begin{bmatrix} 2 & 2 \\ 2 & 6 \end{bmatrix}, \qquad
D = \det H_f = (2)(6) - 2^2 = 8 > 0, \qquad f_{xx} = 2 > 0.
$$

Because $D > 0$ and $f_{xx} > 0$, $H_f$ is positive definite and $(1, 1)$ is a strict local minimum. Because this quadratic has the same constant positive-definite Hessian everywhere on $\mathbb{R}^2$ (equivalently, completing the square gives $f(x, y) = (x + y - 2)^2 + 2(y - 1)^2 - 6 \ge -6$), $(1, 1)$ is also the unique global minimum on the entire plane. That global conclusion uses the global convex structure, not just a local test at one point.

In general, at a stationary point of a $C^2$ two-variable function, the second-derivative (Sylvester) test classifies local curvature by $D = f_{xx} f_{yy} - f_{xy}^2$:

$$
\begin{cases}
D > 0 \text{ and } f_{xx} > 0 &\implies \text{strict local minimum}, \\
D > 0 \text{ and } f_{xx} < 0 &\implies \text{strict local maximum}, \\
D < 0 &\implies \text{saddle point}, \\
D = 0 &\implies \text{test is inconclusive}.
\end{cases}
$$

An inconclusive test ($D = 0$) means higher-order terms or a direct sign argument are needed, not that the stationary point is absent or flat in every direction.

## A degenerate Hessian can hide different shapes

Compare $p(x, y) = x^4 + y^4$ and $q(x, y) = x^4 - y^4$ at the origin $(0, 0)$. Both satisfy $\nabla p(0, 0) = \nabla q(0, 0) = (0, 0)$ and share the identically zero Hessian:

$$
H_p(0, 0) = H_q(0, 0) = \begin{bmatrix} 0 & 0 \\ 0 & 0 \end{bmatrix}, \qquad D = 0.
$$

Yet their local geometries differ completely:
- $p(x, y) = x^4 + y^4 > 0 = p(0, 0)$ for every $(x, y) \ne (0, 0)$, so $(0, 0)$ is a strict local (and global) minimum.
- $q(x, 0) = x^4 > 0$ along the $x$-axis whereas $q(0, y) = -y^4 < 0$ along the $y$-axis, so $(0, 0)$ is a saddle point.

A zero determinant cannot decide between them.

The Hessian also depends on the chosen parameterization and units. A physical cost may combine quantities with different dimensions; derivatives and multipliers then carry corresponding units. Rescaling coordinates changes the numerical entries of $H_f$ via congruence $S^\top H_f S$, preserving definiteness and the underlying feasible design problem when objective and constraints transform consistently.

## Equality constraints

To optimize a $C^1$ objective $f(x, y)$ subject to a smooth equality constraint $g(x, y) = b$, if $(x_0, y_0)$ is a local constrained extremum where the regularity condition $\nabla g(x_0, y_0) \ne \mathbf{0}$ holds, then there exists $\lambda \in \mathbb{R}$ satisfying the Lagrange multiplier system

$$
\nabla f(x_0, y_0) = \lambda\,\nabla g(x_0, y_0), \qquad g(x_0, y_0) = b.
$$

The regularity condition matters: at a singular constraint point where $\nabla g = \mathbf{0}$, the Lagrange equations need not identify all extrema. Even under regularity, the equations yield necessary *candidates*; feasibility and direct value comparison are still required.

Consider optimizing $f(x, y) = xy$ on the unit circle $g(x, y) = x^2 + y^2 = 1$ (where $\nabla g = (2x, 2y) \ne \mathbf{0}$ everywhere on the circle):

$$
\begin{aligned}
y &= 2\lambda x, \\
x &= 2\lambda y, \\
x^2 + y^2 &= 1.
\end{aligned}
$$

Multiplying the first equation by $y$ and the second by $x$ gives $y^2 = 2\lambda xy = x^2$, so $y = \pm x$. Substituting into $x^2 + y^2 = 1$ yields $2x^2 = 1$, hence $x = \pm 1/\sqrt{2}$:

$$
\begin{aligned}
\text{Maxima } (\lambda = \tfrac{1}{2}): &\quad (x, y) = \left(\frac{1}{\sqrt{2}},\, \frac{1}{\sqrt{2}}\right) \text{ and } \left(-\frac{1}{\sqrt{2}},\, -\frac{1}{\sqrt{2}}\right), & f_{\max} &= \frac{1}{2}, \\
\text{Minima } (\lambda = -\tfrac{1}{2}): &\quad (x, y) = \left(\frac{1}{\sqrt{2}},\, -\frac{1}{\sqrt{2}}\right) \text{ and } \left(-\frac{1}{\sqrt{2}},\, \frac{1}{\sqrt{2}}\right), & f_{\min} &= -\frac{1}{2}.
\end{aligned}
$$

Because the unit circle is compact, the extreme value theorem guarantees that comparing all four candidates identifies the global maximum $1/2$ and global minimum $-1/2$. Reporting only the first-quadrant maximizer $(1/\sqrt{2}, 1/\sqrt{2})$ misses the second valid global maximizer $(-1/\sqrt{2}, -1/\sqrt{2})$ unless the feasible region explicitly enforces $x, y > 0$.

Now vary the constraint level to $g(x, y) = x^2 + y^2 = b$ for $b > 0$. The optimal maximum value is $f^*(b) = b/2$, so under the convention $\nabla f = \lambda \nabla g$, the multiplier equals the rate of change of the optimal value with respect to $b$:

$$
\lambda = \frac{d f^*}{db} = \frac{1}{2}.
$$

Rewriting the exact same geometric circle as $\tilde{g}(x, y) = 2(x^2 + y^2) = 2b = \tilde{b}$ rescales $\nabla \tilde{g} = 2\nabla g$ and halves the numerical multiplier to $\tilde{\lambda} = 1/4$. A multiplier's value must always be interpreted together with the exact constraint scaling and sign convention; it is not a scaling-invariant physical constant.

## Boundaries change the candidates

Now minimize the earlier quadratic objective $f(x, y) = x^2 + 2xy + 3y^2 - 4x - 8y$ over the closed rectangle $R = \{0 \le x \le 0.5,\; 0 \le y \le 2\}$. Its unconstrained minimum $(1, 1)$ lies outside $R$ and is therefore **infeasible**. By the extreme value theorem, the global minimum on the compact set $R$ must lie on the boundary $\partial R$.

Restricting $f$ to each of the four edges reduces the problem to four one-variable optimizations on closed intervals (automatically checking all four corners):

$$
\begin{aligned}
\text{Right edge } (x = 0.5,\; 0 \le y \le 2): \quad
&f(0.5, y) = 3y^2 - 7y - \frac{7}{4}, \quad \frac{df}{dy} = 6y - 7 = 0 \implies y = \frac{7}{6} \in [0, 2], \\
&\quad f\!\left(0.5,\, \frac{7}{6}\right) = -\frac{35}{6} \approx -5.833333; \\[6pt]
\text{Left edge } (x = 0,\; 0 \le y \le 2): \quad
&f(0, y) = 3y^2 - 8y, \quad \frac{df}{dy} = 6y - 8 = 0 \implies y = \frac{4}{3} \in [0, 2], \\
&\quad f\!\left(0,\, \frac{4}{3}\right) = -\frac{16}{3} \approx -5.333333; \\[6pt]
\text{Bottom edge } (y = 0,\; 0 \le x \le 0.5): \quad
&f(x, 0) = x^2 - 4x \text{ decreases on } [0, 0.5] \implies x = 0.5, \\
&\quad f(0.5, 0) = -1.75; \\[6pt]
\text{Top edge } (y = 2,\; 0 \le x \le 0.5): \quad
&f(x, 2) = x^2 - 4 \text{ increases on } [0, 0.5] \implies x = 0, \\
&\quad f(0, 2) = -4.
\end{aligned}
$$

Comparing every edge candidate and corner value ($-35/6 < -16/3 < -4 < -1.75 < 0$) selects the unique feasible global minimum $(0.5, 7/6)$ with $f(0.5, 7/6) = -35/6 \approx -5.833333$. At this boundary minimum, the unconstrained gradient $\nabla f(0.5, 7/6) = (-2/3, 0)$ is nonzero and points outward across the active right edge $x = 0.5$.

## Worked example

First solve the unconstrained stationary system $2x + 2y - 4 = 0$ and $2x + 6y - 8 = 0$ to obtain $(1, 1)$, verify positive definiteness using $D = 8 > 0$ and $f_{xx} = 2 > 0$, and record the unconstrained global minimum $f(1, 1) = -6$. Next impose the closed rectangle $0 \le x \le 0.5$, $0 \le y \le 2$. Discard the infeasible point $(1, 1)$, solve all four edge subproblems with corner checks, and compare $-35/6$, $-16/3$, $-1.75$ and $-4$. The minimum is $-35/6$ at $(0.5, 7/6)$. Because shrinking the feasible set can never decrease the minimum of the same objective, the constrained minimum $-35/6 \approx -5.833333$ must be at least $-6$; this sanity check catches arithmetic errors that claim a feasible value below $-6$.

## Common mistakes and checks

Do not treat the Lagrange multiplier equations $\nabla f = \lambda \nabla g$ as a sufficient guarantee of a global optimum. Do not ignore boundary edges, corners or infeasible interior candidates. Always verify regularity ($\nabla g \ne \mathbf{0}$) and check whether coordinates are restricted to be nonnegative or unrestricted in sign. A boundary optimum need not satisfy $\nabla f = \mathbf{0}$. Always state the exact constraint scaling and sign convention before interpreting a multiplier numerically.

## Limits of this lesson

Objectives, designs and resource constraints are synthetic mathematical constructions. This is not a complete inequality-optimization (Karush–Kuhn–Tucker) or numerical optimization course, and it establishes no real manufacturing optimum. Practice checks selected candidates and classifications rather than full proofs or solver reliability. Original instruction was developed with substantial AI assistance. The package remains partial, unreviewed and formative-only.
