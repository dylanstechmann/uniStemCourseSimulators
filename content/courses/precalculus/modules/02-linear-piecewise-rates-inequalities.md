# Linear Models, Piecewise Functions, Absolute-Value Inequalities, and Average Rates of Change

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Linear Geometry: Parallel, Perpendicular, and Break-Even Systems

A non-vertical line in $\mathbb{R}^2$ has constant slope $m = \frac{y_2 - y_1}{x_2 - x_1}$ and point-slope form $y - y_1 = m(x - x_1)$. Two distinct non-vertical lines with slopes $m_1$ and $m_2$ are parallel when $m_1 = m_2$ and perpendicular when $m_1 m_2 = -1$, provided neither line is horizontal ($m = 0$) or vertical (undefined slope). When a line is given in standard form $Ax + By = C$ ($B \neq 0$), solving for $y$ yields slope $m = -A/B$, so any perpendicular line has slope $B/A$ (for $A \neq 0$).

In quantitative break-even modeling, linear cost $C(q) = C_0 + c_v q$ and linear revenue $R(q) = p q$ intersect at the threshold quantity $q^* = \frac{C_0}{p - c_v}$ whenever unit price $p$ exceeds marginal unit cost $c_v$.

## 2. Piecewise Functions and Threshold Continuity

A piecewise-defined function applies distinct algebraic rules over disjoint intervals partitioning its domain:

$$g(x) = \begin{cases} g_1(x), & x < x_0, \\ g_2(x), & x \ge x_0. \end{cases}$$

At a boundary point $x_0$, the left-hand and right-hand expressions join without a jump discontinuity precisely when $\lim_{x \to x_0^-} g_1(x) = g_2(x_0)$. Evaluating a piecewise model requires locating which interval contains the target input $x$ first rather than substituting into every branch indiscriminately.

## 3. Absolute-Value Equations, Tolerance Intervals, and Compound Inequalities

The absolute value $|u|$ measures Euclidean distance from zero on the real line: $|u| = u$ if $u \ge 0$ and $|u| = -u$ if $u < 0$. Consequently, for any tolerance bound $c > 0$:
- $|ax + b| \le c$ is equivalent to the closed interval $-c \le ax + b \le c$.
- $|ax + b| \ge c$ is equivalent to the union of outer rays $ax + b \le -c$ or $ax + b \ge c$.

If $c < 0$, then $|ax + b| \le c$ has empty solution set $\emptyset$, whereas $|ax + b| \ge c$ holds for all $x \in \mathbb{R}$. When solving double-absolute-value inequalities or piecewise linear inequalities, partitioning the real line at the zeros of each absolute-value argument eliminates sign ambiguity systematically.

## 4. Average Rate of Change Across Nonlinear Models

Over any closed interval $[x_1, x_2]$ with $x_1 < x_2$, the average rate of change of $f$ is $\frac{f(x_2) - f(x_1)}{x_2 - x_1}$. Unlike linear functions—whose average rate of change equals $m$ on every interval—nonlinear functions display interval-dependent average rates. Tracking how average rates grow or shrink across equal-width subintervals distinguishes convex (increasing average rate) from concave (decreasing average rate) behavior prior to calculus.

## 5. Worked Example: Perpendicular Line, Piecewise Matching, and Tolerance Interval

Suppose line $L_1$ satisfies $4x - 5y = 20$, and we seek line $L_2 \perp L_1$ passing through $(8, -2)$.

1. **Perpendicular line:** Rewriting $L_1$ gives $y = \frac{4}{5}x - 4$, so $m_1 = \frac{4}{5}$ and $m_2 = -\frac{5}{4}$. Through $(8, -2)$, $L_2$ is $y = -2 - \frac{5}{4}(x - 8)$. At $x = 16$, $y = -2 - \frac{5}{4}(8) = -12$.
2. **Piecewise continuity:** Suppose $h(x) = k x + 3$ for $x < 4$ and $h(x) = x^2 - 7$ for $x \ge 4$. Matching at $x = 4$ gives $4k + 3 = 16 - 7 = 9 \implies k = 1.50$.
3. **Tolerance interval:** Solving $|3x - 5| \le 10$ gives $-10 \le 3x - 5 \le 10 \implies -5 \le 3x \le 15 \implies x \in [-5/3, 5]$, of width $20/3$.

## 6. Model Assumptions and Scope Boundaries

Linear break-even and constant-slope approximations neglect capacity ceilings, nonlinear economies of scale, and discrete batch constraints. Piecewise continuity at boundary points does not imply smoothness of slopes across the transition; derivative continuity is deferred to `calculus-1`.
