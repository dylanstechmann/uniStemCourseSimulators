# Linear Models, Piecewise Functions, Absolute-Value Inequalities, and Average Rates of Change

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Linear Geometry: Slope Invariance, Orthogonality, and Break-Even Systems

A non-vertical line $L$ in $\mathbb{R}^2$ is characterized by a constant ratio of vertical displacement to horizontal displacement between any two distinct points $(x_1, y_1)$ and $(x_2, y_2)$ on $L$:

$$m = \frac{y_2 - y_1}{x_2 - x_1}, \qquad y - y_1 = m(x - x_1).$$

When a line is stated in standard linear form $Ax + By + C = 0$ (or $Ax + By = C_0$) with $B \neq 0$, isolating $y = -\frac{A}{B}x - \frac{C}{B}$ reveals slope $m = -A/B$ and direction vector $\mathbf{d} = \langle B, -A \rangle$, while the coefficient vector $\mathbf{n} = \langle A, B \rangle$ stands perpendicular to every displacement along $L$.

In linear break-even analysis, total cost $C(q) = C_0 + c_v q$ (fixed setup cost $C_0 > 0$ plus variable unit cost $c_v \ge 0$) and linear revenue $R(q) = p q$ (unit selling price $p$) define net profit $\Pi(q) = R(q) - C(q) = (p - c_v)q - C_0$. Whenever unit contribution margin $p - c_v > 0$, setting $\Pi(q^*) = 0$ isolates the unique break-even volume

$$q^* = \frac{C_0}{p - c_v}.$$

If $p \le c_v$, net profit decreases or stays flat at $-C_0$, so no positive break-even quantity exists.

## 2. First-Principles Derivations: Orthogonality, Point-Line Distance, and Convexity

### 2.1 Perpendicular Slopes via Right-Triangle Congruence

Consider two non-vertical, non-horizontal lines $L_1$ and $L_2$ with slopes $m_1$ and $m_2$ intersecting at $(x_0, y_0)$. Translating both lines so the intersection sits at the origin leaves all angles unchanged, yielding rays through $P_1 = (1, m_1)$ on $L_1$ and $P_2 = (1, m_2)$ on $L_2$. By the converse of the Pythagorean theorem, $\angle P_1 O P_2 = \pi/2$ if and only if $\|OP_1\|^2 + \|OP_2\|^2 = \|P_1 P_2\|^2$:

$$(1^2 + m_1^2) + (1^2 + m_2^2) = (1 - 1)^2 + (m_2 - m_1)^2 \iff 2 + m_1^2 + m_2^2 = m_2^2 - 2 m_1 m_2 + m_1^2 \iff m_1 m_2 = -1.$$

Equivalently, $\langle 1, m_1 \rangle \cdot \langle 1, m_2 \rangle = 1 + m_1 m_2 = 0$. For a standard-form line $Ax + By + C = 0$ ($A, B \neq 0$), slope $m_1 = -A/B$ forces any perpendicular line to carry slope $m_2 = B/A$.

### 2.2 Shortest Point-to-Line Distance Formula

Let $L$ be the line $Ax + By + C = 0$ with $A^2 + B^2 > 0$, and let $P_0 = (x_0, y_0)$ be any point in $\mathbb{R}^2$. We derive the exact shortest Euclidean distance $d(P_0, L)$ directly from the perpendicular foot $Q = (x_*, y_*) \in L$.

Because the vector from $Q$ to $P_0$ is parallel to the normal vector $\langle A, B \rangle$ of $L$, there exists a unique scalar parameter $t \in \mathbb{R}$ such that

$$x_* = x_0 - tA, \qquad y_* = y_0 - tB.$$

Enforcing that $Q$ lies on $L$ requires $A x_* + B y_* + C = 0$:

$$A(x_0 - tA) + B(y_0 - tB) + C = 0 \implies t(A^2 + B^2) = Ax_0 + By_0 + C \implies t = \frac{Ax_0 + By_0 + C}{A^2 + B^2}.$$

The Euclidean distance between $P_0$ and its perpendicular foot $Q$ is therefore

$$d(P_0, L) = \sqrt{(x_0 - x_*)^2 + (y_0 - y_*)^2} = \sqrt{(tA)^2 + (tB)^2} = |t|\sqrt{A^2 + B^2} = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}.$$

For any other point $R \in L$ distinct from $Q$, triangle $P_0 Q R$ has a right angle at $Q$, so $\|P_0 R\|^2 = d^2 + \|QR\|^2 > d^2$, proving that $Q$ uniquely minimizes Euclidean distance to $L$. Furthermore, two parallel lines $Ax + By + C_1 = 0$ and $Ax + By + C_2 = 0$ are separated by exact perpendicular spacing $|C_2 - C_1| / \sqrt{A^2 + B^2}$.

### 2.3 Piecewise Threshold Continuity ($C^0$ Matching vs. Slope Kinks)

A piecewise function assigns distinct algebraic expressions to disjoint domain intervals:

$$g(x) = \begin{cases} g_1(x), & x < x_0, \\ g_2(x), & x \ge x_0. \end{cases}$$

For $g$ to connect continuously at the transition boundary $x_0$ without a jump discontinuity, the left-hand approaching value must match the right-hand branch evaluation:

$$\lim_{x \to x_0^-} g_1(x) = g_2(x_0).$$

Matching function values eliminates vertical jumps ($C^0$ continuity) but generally leaves a **corner (slope jump)** whenever the left and right limiting slopes differ. For example, joining $g_1(x) = kx + 3$ ($x < 4$) to $g_2(x) = x^2 - 7$ ($x \ge 4$) fixes $k = 1.50$ so both branches meet at $(4, 9)$, yet the left slope is constantly $1.50$ while the right secant slopes near $x = 4$ approach $8$.

### 2.4 Absolute-Value Metric Intervals and Average-Rate Convexity

The absolute value $|u| = \sqrt{u^2}$ equals $u$ when $u \ge 0$ and $-u$ when $u < 0$, defining the 1D Euclidean metric $d(x, c) = |x - c|$. From this definition, for any positive tolerance $c > 0$ and $a > 0$:

$$|ax + b| \le c \iff -c \le ax + b \le c \iff x \in \left[\frac{-b - c}{a},\; \frac{-b + c}{a}\right],$$

producing a closed interval centered at $-b/a$ of half-width $c/a$ and total width $2c/a$. Conversely, the outer-ray inequality $|ax + b| \ge c$ ($c > 0$) holds if and only if $ax + b \le -c$ or $ax + b \ge c$, yielding $\left(-\infty, \frac{-b - c}{a}\right] \cup \left[\frac{-b + c}{a}, \infty\right)$. For compound equations or inequalities containing multiple absolute values such as $|x - r_1| + |x - r_2| \le c$ ($r_1 < r_2$), partitioning $\mathbb{R}$ into $(-\infty, r_1)$, $[r_1, r_2]$, and $(r_2, \infty)$ fixes the sign of every absolute-value term cleanly on each subinterval.

Over any closed interval $[x_1, x_2]$ ($x_1 < x_2$), the **average rate of change (AROC)** is

$$\operatorname{AROC}_{[x_1, x_2]}(f) = \frac{f(x_2) - f(x_1)}{x_2 - x_1}.$$

Comparing AROC across consecutive intervals $[x_0, x_1]$ and $[x_1, x_2]$ yields an algebraic convexity test prior to calculus. For a quadratic $f(x) = a x^2 + b x + c$,

$$\operatorname{AROC}_{[x_1, x_2]}(f) - \operatorname{AROC}_{[x_0, x_1]}(f) = \bigl(a(x_1 + x_2) + b\bigr) - \bigl(a(x_0 + x_1) + b\bigr) = a(x_2 - x_0).$$

Thus $\operatorname{AROC}$ strictly increases from interval to interval when $a > 0$ (upward-curving / convex), remains identically constant when $a = 0$ (linear), and strictly decreases when $a < 0$ (downward-curving / concave).

## 3. Quantitative Scaling and Regime Comparison

| Model / Inequality Regime | Defining Algebraic Form | Solution Geometry / Rate Behavior | Critical Parameter Threshold | Sensitivity Under Perturbation |
| --- | --- | --- | --- | --- |
| Linear model | $y = mx + b$ | Constant $\operatorname{AROC} = m$ on all intervals | Parallel ($m_1 = m_2$), orthogonal ($m_1 m_2 = -1$) | Output scales linearly: $\Delta y = m\,\Delta x$ |
| Break-even system | $C_0 + c_v q = p q$ | Unique crossing $q^* = C_0 / (p - c_v)$ | Contribution margin $p - c_v > 0$ | Hyperbolic blowup of $q^*$ as $p \to c_v^+$ |
| Piecewise continuous | $g_1(x)$ ($x < x_0$), $g_2(x)$ ($x \ge x_0$) | Connected graph at $(x_0, g_2(x_0))$ | Value match $\lim_{x\to x_0^-} g_1(x) = g_2(x_0)$ | Slope jump persists unless slopes also match |
| Inner tolerance band | $|ax + b| \le c$ ($a > 0, c > 0$) | Closed interval of width $2c/a$ | Collapses to single point ($c = 0$) or $\emptyset$ ($c < 0$) | Interval width scales as $c/a$ |
| Outer-ray exclusion | $|ax + b| \ge c$ ($a > 0, c > 0$) | Two unbounded rays outside open gap | Covers all $\mathbb{R}$ when $c \le 0$ | Excluded gap shrinks as $c/a \to 0^+$ |
| Convex / concave AROC | $\frac{f(x_2)-f(x_1)}{x_2-x_1}$ across adjacent intervals | Monotone growth ($a > 0$) or decay ($a < 0$) | $\Delta(\operatorname{AROC}) = a(x_2 - x_0)$ for quadratics | Depends on both interval location and width |

## 4. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Horizontal and vertical slope degeneracy:** The product rule $m_1 m_2 = -1$ does not apply when one line is horizontal ($m_1 = 0$) and the other is vertical ($m_2$ undefined), even though $y = y_0$ and $x = x_0$ are perpendicular. Writing lines in standard form $Ax + By + C = 0$ handles all orientations uniformly because perpendicularity becomes $A_1 A_2 + B_1 B_2 = 0$.
2. **Negative tolerance bounds in absolute-value inequalities:** Mechanically rewriting $|3x + 5| \le -2$ as $2 \le 3x + 5 \le -2$ or flipping signs blindly produces nonsense intervals. Because $|u| \ge 0$ for every real $u$, $|u| \le c$ with $c < 0$ is immediately $\emptyset$, and $|u| \ge c$ with $c \le 0$ is immediately $(-\infty, \infty)$.
3. **Sign-reversal omission when $a < 0$:** Dividing $-c \le -3x + 5 \le c$ by $-3$ without reversing both inequality symbols inverts the interval endpoints. Factoring $|-3x + 5| = |3x - 5|$ first eliminates negative-divisor sign errors.
4. **Branch-mismatch errors in piecewise evaluation:** Substituting boundary input $x_0$ into the strict-inequality branch ($x < x_0$) instead of the closed branch ($x \ge x_0$) returns the wrong value whenever a jump discontinuity exists.
5. **Break-even singularity as margin vanishes:** When unit price $p$ exceeds variable cost $c_v$ by a tiny margin $\epsilon = p - c_v$, a slight cost drift $\delta c_v$ amplifies the required break-even volume $q^* = C_0 / \epsilon$ by roughly $C_0\,\delta c_v / \epsilon^2$, signaling extreme sensitivity to parameter rounding.
6. **Conflating average rate with instantaneous rate:** A function can return $\operatorname{AROC}_{[a,b]} = 0$ (for example $f(x) = x^2$ on $[-3, 3]$) while rising and falling sharply inside the interval; zero average change never implies constancy.

## 5. Worked Example: Perpendicular Line, Piecewise Matching, Distance, and Tolerance Interval

Suppose line $L_1$ satisfies $4x - 5y = 20$, and we construct $L_2 \perp L_1$ passing through $(8, -2)$.

1. **Perpendicular line:** Rewriting $L_1$ gives $y = \frac{4}{5}x - 4$, so $m_1 = \frac{4}{5}$ and $m_2 = -\frac{5}{4}$. Through $(8, -2)$, $L_2$ obeys $y = -2 - \frac{5}{4}(x - 8)$. Evaluating at $x = 16$ gives $y = -2 - \frac{5}{4}(8) = -12$.
2. **Perpendicular distance check:** Writing $L_1$ as $4x - 5y - 20 = 0$, the shortest distance from $(8, -2)$ to $L_1$ is $d = \frac{|4(8) - 5(-2) - 20|}{\sqrt{4^2 + (-5)^2}} = \frac{|32 + 10 - 20|}{\sqrt{41}} = \frac{22}{\sqrt{41}} \approx 3.4358$.
3. **Piecewise continuity:** Suppose $h(x) = kx + 3$ for $x < 4$ and $h(x) = x^2 - 7$ for $x \ge 4$. Enforcing $\lim_{x \to 4^-} h(x) = h(4)$ yields $4k + 3 = 16 - 7 = 9 \implies 4k = 6 \implies k = 1.50$.
4. **Tolerance interval:** Solving $|3x - 5| \le 10$ gives $-10 \le 3x - 5 \le 10 \implies -5 \le 3x \le 15 \implies x \in [-5/3, 5]$, centered at $5/3$ with half-width $10/3$ and total width $20/3$.

## 6. Model Assumptions and Scope Boundaries

Linear break-even and constant-slope approximations neglect capacity ceilings, nonlinear economies of scale, and discrete batch constraints. Piecewise continuity at boundary points ensures value agreement ($C^0$) without guaranteeing slope smoothness; derivative continuity, differentiability at corners, and statistical least-squares linear regression are deferred to `calculus-1` and `statistics`.
