# Piecewise Cubic Splines: Hermite, Natural, Clamped, and Minimum-Curvature Approximation

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Piecewise Cubic Hermite vs. $C^2$ Cubic Splines

High-degree global polynomials oscillate between nodes when data have localized features. **Piecewise cubic Hermite interpolation** matches both function values $y_i = f(x_i)$ and prescribed slopes $d_i = f'(x_i)$ on each subinterval $[x_i, x_{i+1}]$ of width $h_i = x_{i+1} - x_i$, achieving $C^1$ continuity and $O(h^4)$ error locally without coupling adjacent panels.

When only $(x_i, y_i)$ values are given ($i = 0, \dots, n$) and global $C^2$ smoothness is required, a **cubic spline** $S(x)$ consists of $n$ cubic pieces $S_i(x)$ on $[x_i, x_{i+1}]$ matching:
- Interpolation: $S_i(x_i) = y_i$ and $S_i(x_{i+1}) = y_{i+1}$ ($2n$ conditions),
- $C^1$ slope continuity: $S_{i-1}'(x_i) = S_i'(x_i)$ for $i = 1, \dots, n - 1$ ($n - 1$ conditions),
- $C^2$ curvature continuity: $S_{i-1}''(x_i) = S_i''(x_i)$ for $i = 1, \dots, n - 1$ ($n - 1$ conditions).

This leaves $4n - (4n - 2) = 2$ remaining boundary degrees of freedom.

## 2. Tridiagonal Curvature System and Boundary Conditions

Denoting nodal second derivatives (moments) by $M_i = S''(x_i)$, integrating the linear variation of $S_i''(x)$ twice and enforcing $S_{i-1}'(x_i) = S_i'(x_i)$ produces a strictly diagonally dominant tridiagonal linear system for $M_1, \dots, M_{n-1}$:

$$h_{i-1} M_{i-1} + 2(h_{i-1} + h_i) M_i + h_i M_{i+1} = 6 \left(\frac{y_{i+1} - y_i}{h_i} - \frac{y_i - y_{i-1}}{h_{i-1}}\right), \qquad i = 1, \dots, n - 1.$$

Three standard boundary closures supply the missing two equations:
1. **Natural spline:** $M_0 = 0$ and $M_n = 0$. Satisfies **Holladay's minimum-curvature theorem**: among all $C^2[a, b]$ interpolants of $(x_i, y_i)$, the natural cubic spline uniquely minimizes bending energy $\int_a^b [g''(x)]^2\,dx$. However, if $f''(a) \neq 0$, boundary accuracy drops locally to $O(h^2)$.
2. **Clamped spline:** Prescribes endpoint slopes $S'(x_0) = f'(a)$ and $S'(x_n) = f'(b)$, adding equations $2h_0 M_0 + h_0 M_1 = 6(\frac{y_1 - y_0}{h_0} - f'(a))$ and $h_{n-1}M_{n-1} + 2h_{n-1}M_n = 6(f'(b) - \frac{y_n - y_{n-1}}{h_{n-1}})$, restoring full global $O(h^4)$ accuracy.
3. **Not-a-knot spline:** Forces $S'''(x)$ continuous at $x_1$ and $x_{n-1}$, removing knots $x_1, x_{n-1}$ and preserving $O(h^4)$ accuracy without endpoint derivatives.

## 3. Uniform-Grid Error Bounds and Locality

For a clamped or not-a-knot cubic spline on a uniform grid of spacing $h$ interpolating $f \in C^4[a, b]$, the Hall–Meyer theorem establishes:

$$\|f - S\|_\infty \le \frac{5}{384}\,h^4\,\|f^{(4)}\|_\infty, \qquad \|f' - S'\|_\infty \le \frac{1}{24}\,h^3\,\|f^{(4)}\|_\infty.$$

Because the tridiagonal matrix has strict diagonal dominance ($2(h_{i-1}+h_i) = 2h_{i-1} + 2h_i > h_{i-1} + h_i$), its condition number is bounded by $3$ for uniform grids, and perturbations decay exponentially across panels (roughly by $2 - \sqrt{3} \approx 0.268$ per node).

## 4. Worked Example: Natural Cubic Spline Moment System and Error Scaling

Consider uniform nodes $x = (0, 1, 2, 3)$ ($h_0 = h_1 = h_2 = 1$) with values $y = (0, 1, 0, 0)$:

1. **Tridiagonal natural-spline system ($M_0 = M_3 = 0$):**
   - At $i = 1$: $1\cdot M_0 + 4 M_1 + 1\cdot M_2 = 6\left(\frac{0 - 1}{1} - \frac{1 - 0}{1}\right) = -12$.
   - At $i = 2$: $1\cdot M_1 + 4 M_2 + 1\cdot M_3 = 6\left(\frac{0 - 0}{1} - \frac{0 - 1}{1}\right) = +6$.
   - Solving $4M_1 + M_2 = -12$ and $M_1 + 4M_2 = 6$: $15 M_1 = -54 \implies M_1 = -3.60$, and $M_2 = 6 - 4(-3.60) = \text{wait: } M_2 = (6 - (-3.60))/4 = +2.40$.
2. **Evaluated cubic piece on $[0, 1]$:** Using $S_0(x) = \frac{M_1}{6h_0}(x - x_0)^3 + \left(\frac{y_1 - y_0}{h_0} - \frac{M_1 h_0}{6}\right)(x - x_0) + y_0$:
   $$S_0(0.5) = \frac{-3.60}{6}(0.5)^3 + \left(1 - \frac{-3.60}{6}\right)(0.5) = -0.075 + 1.60(0.5) = 0.725.$$
3. **Hall–Meyer error bound:** If $f(x) = \sin(\pi x)$ on $[0, 2]$ ($|f^{(4)}|_\infty = \pi^4 \approx 97.409$) with clamped spline spacing $h = 0.10$, $\|f - S\|_\infty \le \frac{5}{384}(0.10)^4 \pi^4 \approx 1.268 \times 10^{-4}$.

## 5. Model Assumptions and Scope Boundaries

$O(h^4)$ spline convergence assumes $f \in C^4[a, b]$ and non-vanishing panel widths ($h_i > 0$). Natural boundary conditions introduce $O(h^2)$ error near endpoints whenever $f''(a) \neq 0$ or $f''(b) \neq 0$. Spline interpolation assumes exact noiseless nodal data; noisy observations should use smoothing splines or regularized regression instead. All examples are synthetic numerical illustrations.
