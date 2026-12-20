# Piecewise Cubic Splines: Hermite, Natural, Clamped, and Minimum-Curvature Approximation

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Piecewise Cubic Hermite vs. $C^2$ Cubic Splines

High-degree global polynomials oscillate between nodes when data have localized features. **Piecewise cubic Hermite interpolation** matches both function values $y_i = f(x_i)$ and prescribed slopes $d_i = f'(x_i)$ on each subinterval $[x_i, x_{i+1}]$ of width $h_i = x_{i+1} - x_i$, achieving $C^1$ continuity and $O(h^4)$ local error without coupling adjacent panels.

When only nodal values $(x_i, y_i)$ ($i = 0, \dots, n$) are known and global $C^2$ smoothness is required, a **cubic spline** $S(x)$ consists of $n$ cubic polynomials $S_i(x)$ on $[x_i, x_{i+1}]$ matching:
- Interpolation: $S_i(x_i) = y_i$ and $S_i(x_{i+1}) = y_{i+1}$ ($2n$ conditions),
- $C^1$ slope continuity: $S_{i-1}'(x_i) = S_i'(x_i)$ for $i = 1, \dots, n - 1$ ($n - 1$ conditions),
- $C^2$ curvature continuity: $S_{i-1}''(x_i) = S_i''(x_i)$ for $i = 1, \dots, n - 1$ ($n - 1$ conditions).

This leaves $4n - (4n - 2) = 2$ remaining boundary degrees of freedom.

## 2. Tridiagonal Curvature System and Boundary Conditions

Denoting nodal second derivatives (bending moments) by $M_i = S''(x_i)$, integrating the piecewise linear curvature $S_i''(x)$ twice and enforcing $S_{i-1}'(x_i) = S_i'(x_i)$ yields a strictly diagonally dominant tridiagonal linear system for the interior moments $M_1, \dots, M_{n-1}$:

$$h_{i-1} M_{i-1} + 2(h_{i-1} + h_i) M_i + h_i M_{i+1} = 6 \left(\frac{y_{i+1} - y_i}{h_i} - \frac{y_i - y_{i-1}}{h_{i-1}}\right), \qquad i = 1, \dots, n - 1.$$

Three standard boundary closures supply the two missing equations:
1. **Natural spline:** $M_0 = 0$ and $M_n = 0$. Satisfies **Holladay's minimum-curvature theorem**: among all $C^2[a, b]$ interpolants of $(x_i, y_i)$, the natural cubic spline uniquely minimizes total bending energy $\int_a^b [g''(x)]^2\,dx$. However, whenever $f''(a) \neq 0$ or $f''(b) \neq 0$, endpoint accuracy drops locally to $O(h^2)$.
2. **Clamped spline:** Prescribes endpoint slopes $S'(x_0) = f'(a)$ and $S'(x_n) = f'(b)$, adding equations $2h_0 M_0 + h_0 M_1 = 6\!\left(\frac{y_1 - y_0}{h_0} - f'(a)\right)$ and $h_{n-1} M_{n-1} + 2h_{n-1} M_n = 6\!\left(f'(b) - \frac{y_n - y_{n-1}}{h_{n-1}}\right)$, restoring global $O(h^4)$ accuracy.
3. **Not-a-knot spline:** Forces $S'''(x)$ continuous across $x_1$ and $x_{n-1}$, retaining $O(h^4)$ accuracy without endpoint derivative data.

## 3. Uniform-Grid Error Bounds and Locality

For a clamped or not-a-knot cubic spline on a uniform grid of spacing $h$ interpolating $f \in C^4[a, b]$, the Hall–Meyer theorem establishes sharp error constants:

$$\|f - S\|_\infty \le \frac{5}{384}\,h^4\,\|f^{(4)}\|_\infty, \qquad \|f' - S'\|_\infty \le \frac{1}{24}\,h^3\,\|f^{(4)}\|_\infty.$$

Because the tridiagonal system is strictly diagonally dominant, its $\infty$-norm condition number on uniform grids is bounded by $3$, and nodal perturbations decay exponentially across panels by roughly $2 - \sqrt{3} \approx 0.268$ per node.

## 4. First-Principles Derivation

### A. Derivation of the Natural and Clamped $C^2$ Tridiagonal Moment System

On subinterval $[x_i, x_{i+1}]$ of length $h_i = x_{i+1} - x_i$, $S_i(x)$ is cubic, so $S_i''(x)$ is linear and uniquely determined by its endpoint values $M_i = S''(x_i)$ and $M_{i+1} = S''(x_{i+1})$:

$$S_i''(x) = M_i\,\frac{x_{i+1} - x}{h_i} + M_{i+1}\,\frac{x - x_i}{h_i}.$$

Integrating twice with respect to $x$ introduces two integration constants $A_i, B_i$:

$$S_i(x) = \frac{M_i}{6 h_i}(x_{i+1} - x)^3 + \frac{M_{i+1}}{6 h_i}(x - x_i)^3 + A_i(x_{i+1} - x) + B_i(x - x_i).$$

Enforcing $S_i(x_i) = y_i$ and $S_i(x_{i+1}) = y_{i+1}$ solves directly for $A_i = \frac{y_i}{h_i} - \frac{M_i h_i}{6}$ and $B_i = \frac{y_{i+1}}{h_i} - \frac{M_{i+1} h_i}{6}$. Differentiating once yields the exact slope formula on $[x_i, x_{i+1}]$:

$$S_i'(x) = -\frac{M_i}{2 h_i}(x_{i+1} - x)^2 + \frac{M_{i+1}}{2 h_i}(x - x_i)^2 + \frac{y_{i+1} - y_i}{h_i} - \frac{h_i}{6}(M_{i+1} - M_i).$$

Evaluating right-hand and left-hand slopes at each interior knot $x_i$ ($i = 1, \dots, n - 1$):

$$S_i'(x_i^+) = -\frac{h_i}{3} M_i - \frac{h_i}{6} M_{i+1} + \frac{y_{i+1} - y_i}{h_i}, \qquad S_{i-1}'(x_i^-) = \frac{h_{i-1}}{6} M_{i-1} + \frac{h_{i-1}}{3} M_i + \frac{y_i - y_{i-1}}{h_{i-1}}.$$

Equating $S_{i-1}'(x_i^-) = S_i'(x_i^+)$ and multiplying through by $6$ produces the $C^2$ tridiagonal interior recurrence:

$$h_{i-1} M_{i-1} + 2(h_{i-1} + h_i) M_i + h_i M_{i+1} = 6\left(\frac{y_{i+1} - y_i}{h_i} - \frac{y_i - y_{i-1}}{h_{i-1}}\right).$$

For **natural** boundaries, setting $M_0 = M_n = 0$ eliminates the boundary unknowns immediately, leaving an $(n-1) \times (n-1)$ tridiagonal system. For **clamped** boundaries, enforcing $S_0'(x_0^+) = f'(x_0)$ and $S_{n-1}'(x_n^-) = f'(x_n)$ directly in the slope equations above and multiplying by $6$ yields the two boundary rows:

$$2 h_0 M_0 + h_0 M_1 = 6\left(\frac{y_1 - y_0}{h_0} - f'(x_0)\right), \qquad h_{n-1} M_{n-1} + 2 h_{n-1} M_n = 6\left(f'(x_n) - \frac{y_n - y_{n-1}}{h_{n-1}}\right),$$

producing an $(n + 1) \times (n + 1)$ tridiagonal system.

### B. Strict Diagonal Dominance and Guaranteed Unique $O(n)$ Thomas Solve

Inspect every row $i$ of either the natural or clamped tridiagonal coefficient matrix $T$. Because every panel width satisfies $h_i > 0$:
- Interior rows have diagonal entry $b_i = 2(h_{i-1} + h_i)$ and off-diagonal absolute sum $|a_i| + |c_i| = h_{i-1} + h_i$, giving dominance ratio $b_i / (|a_i| + |c_i|) = 2 > 1$.
- Clamped boundary rows have $b_0 = 2 h_0 > h_0 = |c_0|$ and $b_n = 2 h_{n-1} > h_{n-1} = |a_n|$, again maintaining exact ratio $2 > 1$.

By the **Gershgorin Circle Theorem**, every eigenvalue $\lambda$ of $T$ lies in at least one disk $|\lambda - b_i| \le |a_i| + |c_i| = \frac{1}{2} b_i$, so $\operatorname{Re}(\lambda) \ge \frac{1}{2} b_i > 0$. Consequently $0$ is never an eigenvalue: $T$ is strictly nonsingular and admits a unique moment vector $M$ for *every* set of distinct knots. Furthermore, executing unpivoted Thomas elimination inductively produces modified pivots $\tilde{b}_i = b_i - \frac{a_i c_{i-1}}{\tilde{b}_{i-1}}$; if $\tilde{b}_{i-1} > |c_{i-1}|$, then $|\frac{a_i c_{i-1}}{\tilde{b}_{i-1}}| < |a_i|$, so $\tilde{b}_i > b_i - |a_i| > |c_i| > 0$. Every pivot remains strictly positive and every multiplier satisfies $|\ell_i| = |a_i / \tilde{b}_{i-1}| < 1$, proving unconditional stability of the $O(n)$ Thomas algorithm without pivoting! On a uniform grid ($b_i = 4h$, $a_i = c_i = h$), $\lambda_{\max}(T) \le 6h$ and $\lambda_{\min}(T) \ge 2h$, proving $\kappa_2(T) \le 3$ independently of $n$.

### C. Holladay's Minimum-Curvature Variational Optimality Proof

Let $S(x)$ be the natural cubic spline ($S''(a) = S''(b) = 0$) interpolating $(x_i, y_i)$, and let $g \in C^2[a, b]$ be *any* other twice-continuously differentiable interpolant ($g(x_i) = y_i$ for all $i = 0, \dots, n$). Define the difference $e(x) = g(x) - S(x)$, which satisfies $e(x_i) = 0$ at every knot. Writing $g'' = S'' + e''$ and expanding the bending energy integral gives:

$$\int_a^b \big(g''(x)\big)^2\,dx = \int_a^b \big(S''(x)\big)^2\,dx + 2\int_a^b S''(x)\,e''(x)\,dx + \int_a^b \big(e''(x)\big)^2\,dx.$$

Evaluate the cross term by splitting across subintervals $[x_i, x_{i+1}]$ and integrating by parts twice:

$$\int_a^b S''(x)\,e''(x)\,dx = \Big[S''(x)\,e'(x)\Big]_a^b - \sum_{i=0}^{n-1} \int_{x_i}^{x_{i+1}} S'''(x)\,e'(x)\,dx.$$

The global boundary term vanishes identically because $S''(a) = S''(b) = 0$ (and vanishes equally for clamped splines because $e'(a) = e'(b) = 0$!). On each subinterval $[x_i, x_{i+1}]$, $S_i$ is cubic, so its third derivative $S_i'''(x) = c_i$ is **constant**. Factoring $c_i$ outside each integral gives

$$\sum_{i=0}^{n-1} c_i \int_{x_i}^{x_{i+1}} e'(x)\,dx = \sum_{i=0}^{n-1} c_i\big(e(x_{i+1}) - e(x_i)\big) = 0,$$

because $e(x_i) = 0$ at every knot! Hence the cross term vanishes identically, leaving the exact Pythagorean variational identity:

$$\int_a^b \big(g''(x)\big)^2\,dx = \int_a^b \big(S''(x)\big)^2\,dx + \int_a^b \big(g''(x) - S''(x)\big)^2\,dx \ge \int_a^b \big(S''(x)\big)^2\,dx,$$

with strict inequality unless $g'' \equiv S''$ (and since $g - S$ vanishes at $\ge 2$ knots, $g \equiv S$). Moreover, since $S_i''(x)$ interpolates $M_i$ to $M_{i+1}$ linearly across $h_i$, direct integration yields the exact closed-form bending energy of any cubic spline:

$$\int_a^b \big(S''(x)\big)^2\,dx = \sum_{i=0}^{n-1} \frac{h_i}{3}\left(M_i^2 + M_i M_{i+1} + M_{i+1}^2\right).$$

## 5. Quantitative Scaling & Regime Comparison

| Piecewise / Global Scheme | Continuity | Uniform-Grid Error ($f \in C^4$) | System Solve Cost | Locality / Minimum-Curvature Property |
| --- | --- | --- | --- | --- |
| Piecewise linear interpolant | $C^0$ | $O(h^2)$ | $O(1)$ per panel | Strictly local; discontinuous slopes |
| Piecewise cubic Hermite (PCHIP) | $C^1$ | $O(h^4)$ (with exact slopes) | $O(n)$ local | Preserves monotonicity; discontinuous $S''$ |
| Natural cubic spline ($M_0 = M_n = 0$) | $C^2$ | $O(h^4)$ interior; $O(h^2)$ endpoints | $O(n)$ Thomas ($\kappa \le 3$) | Minimizes $\int (g'')^2\,dx$ over all $C^2$ interpolants |
| Clamped cubic spline ($S'(a), S'(b)$) | $C^2$ | $\le \frac{5}{384} h^4 \|f^{(4)}\|_\infty$ | $O(n)$ Thomas ($\kappa \le 3$) | Minimizes $\int (g'')^2\,dx$ among matched-slope $C^2$ |
| Not-a-knot cubic spline | $C^2$ | $O(h^4)$ globally | $O(n)$ banded | Exact for global cubics without slope inputs |

## 6. Worked Example: Natural Cubic Spline Moment System and Error Scaling

Consider uniform nodes $x = (0, 1, 2, 3)$ ($h_0 = h_1 = h_2 = 1$) with values $y = (0, 1, 0, 0)$:

1. **Tridiagonal natural-spline system ($M_0 = M_3 = 0$):**
   - At $i = 1$: $1\cdot M_0 + 4 M_1 + 1\cdot M_2 = 6\!\left(\frac{0 - 1}{1} - \frac{1 - 0}{1}\right) = -12$.
   - At $i = 2$: $1\cdot M_1 + 4 M_2 + 1\cdot M_3 = 6\!\left(\frac{0 - 0}{1} - \frac{0 - 1}{1}\right) = +6$.
   - Solving $4M_1 + M_2 = -12$ and $M_1 + 4M_2 = 6$: $15 M_1 = -54 \implies M_1 = -3.60$, and $M_2 = (6 - M_1)/4 = +2.40$.
2. **Evaluated cubic piece on $[0, 1]$:** Using $S_0(x) = \frac{M_1}{6 h_0}(x - x_0)^3 + \left(\frac{y_1 - y_0}{h_0} - \frac{M_1 h_0}{6}\right)(x - x_0) + y_0$:
   $$S_0(0.5) = \frac{-3.60}{6}(0.5)^3 + \left(1 - \frac{-3.60}{6}\right)(0.5) = -0.075 + 1.60(0.5) = 0.725.$$
3. **Hall–Meyer error bound:** If $f(x) = \sin(\pi x)$ on $[0, 2]$ ($\|f^{(4)}\|_\infty = \pi^4 \approx 97.409$) with clamped spline spacing $h = 0.10$, $\|f - S\|_\infty \le \frac{5}{384}(0.10)^4 \pi^4 \approx 1.268 \times 10^{-4}$.

## 7. Model Breakdown & Floating-Point/Solver Confounders

1. **Natural-spline boundary-layer pollution:** When $f''(a) \neq 0$, enforcing $M_0 = 0$ creates a local $O(h^2)$ curvature mismatch that decays as $(2 - \sqrt{3})^k$ into the interior, degrading global $\infty$-norm convergence order from $4$ to $2$ unless clamped or not-a-knot closures are used.
2. **Non-monotone overshoot across step jumps:** Global $C^2$ continuity forces cubic splines to ring across sharp transitions (violating positivity or monotonicity of physical concentrations); shape-preserving PCHIP or Akima $C^1$ splines avoid ringing at the expense of $C^2$ smoothness.
3. **Extreme knot-spacing ratios degrading conditioning:** While uniform grids bound $\kappa_2(T) \le 3$, severely graded meshes with $h_{\max}/h_{\min} \gg 10^4$ can inflate moment sensitivity and create cancellation in the right-hand divided differences $(y_{i+1} - y_i)/h_i$.
4. **Overfitting noisy observations:** Exact spline interpolation forces $S(x_i) = y_i$ through measurement noise, magnifying curvature noise as $O(\sigma / h^2)$; penalized smoothing splines minimizing $\sum (y_i - S(x_i))^2 + \lambda \int (S'')^2\,dx$ separate signal from noise.

All spline constructions and bounds here are synthetic educational illustrations carrying no DO-178C software-qualification, FDA medical-algorithm, or operational safety claims.
