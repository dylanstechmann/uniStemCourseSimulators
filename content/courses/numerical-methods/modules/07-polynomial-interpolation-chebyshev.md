# Polynomial Interpolation: Lagrange, Newton Divided Differences, and Chebyshev Nodes

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Existence, Uniqueness, and Lagrange vs. Newton Forms

Given $n + 1$ distinct nodes $x_0, x_1, \dots, x_n$ and values $y_i = f(x_i)$, there exists a **unique** polynomial $P_n \in \mathbb{P}_n$ satisfying $P_n(x_i) = y_i$ for all $i$, because the Vandermonde matrix $V_{ij} = x_i^j$ has determinant $\prod_{0 \le j < i \le n} (x_i - x_j) \neq 0$.

Constructing $P_n$ via the **Lagrange basis** uses cardinal polynomials $\ell_j(x) = \prod_{k \neq j} \frac{x - x_k}{x_j - x_k}$ (where $\ell_j(x_i) = \delta_{ij}$), giving $P_n(x) = \sum_{j=0}^n y_j \ell_j(x)$—or in $O(n)$ barycentric form for fast stable evaluation. Equivalently, **Newton's divided-difference representation** builds $P_n(x)$ incrementally:

$$P_n(x) = f[x_0] + f[x_0, x_1]\,(x - x_0) + \dots + f[x_0, \dots, x_n]\prod_{j=0}^{n-1}(x - x_j),$$

where $f[x_i, \dots, x_{i+k}] = \frac{f[x_{i+1}, \dots, x_{i+k}] - f[x_i, \dots, x_{i+k-1}]}{x_{i+k} - x_i}$. Adding a new node $(x_{n+1}, y_{n+1})$ updates only one diagonal of the divided-difference table without recomputing prior terms.

## 2. Cauchy Remainder and the Runge Phenomenon

If $f \in C^{n+1}[a, b]$ and $x, x_0, \dots, x_n \in [a, b]$, Rolle's theorem implies that for some $\xi(x) \in (a, b)$, the interpolation error equals:

$$f(x) - P_n(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\,\omega_{n+1}(x), \qquad \omega_{n+1}(x) = \prod_{i=0}^n (x - x_i).$$

Equispaced interpolation on $[-1, 1]$ can diverge wildly near the endpoints as $n \to \infty$—the **Runge phenomenon**, famously illustrated by $f(x) = \frac{1}{1 + 25 x^2}$. On equispaced grids, the nodal polynomial $|\omega_{n+1}(x)|$ grows exponentially near $\pm 1$, and the Lebesgue constant $\Lambda_n = \max_{x \in [-1,1]} \sum_{j=0}^n |\ell_j(x)|$ grows asymptotically as $\Lambda_n^{\text{eq}} \sim \frac{2^{n+1}}{e\,n\ln n}$, amplifying even rounding errors exponentially.

## 3. Chebyshev Nodes and Optimal Minimax Bounds

To minimize $\max_{x \in [-1, 1]} |\omega_{n+1}(x)|$, Chebyshev's equioscillation theorem places nodes at the roots of the Chebyshev polynomial $T_{n+1}(x) = \cos((n+1)\arccos x)$:

$$x_k = \cos\left(\frac{(2k + 1)\pi}{2(n + 1)}\right), \qquad k = 0, 1, \dots, n$$

(or mapped to $[a, b]$ via $\tilde{x}_k = \frac{a+b}{2} + \frac{b-a}{2}x_k$). Because $T_{n+1}$ has leading coefficient $2^n$ (for $n \ge 0$), its monic counterpart $\tilde{T}_{n+1}(x) = 2^{-n} T_{n+1}(x)$ satisfies the strict minimax bound:

$$\max_{x \in [-1, 1]} \left|\prod_{k=0}^n (x - x_k)\right| = \frac{1}{2^n},$$

and on $[a, b]$ of length $b - a$, $\max_{x \in [a, b]} |\omega_{n+1}(x)| = 2 \left(\frac{b - a}{4}\right)^{n+1}$. Moreover, the Chebyshev Lebesgue constant grows only logarithmically, $\Lambda_n^{\text{Cheb}} = \frac{2}{\pi}\ln(n + 1) + O(1)$, avoiding Runge instability for smooth functions.

## 4. Worked Example: Divided Differences, Equispaced Remainder, and Chebyshev Bound

1. **Newton divided-difference table:** For nodes $(0, 1)$, $(1, 3)$, $(3, 13)$, $(4, 21)$:
   - First differences: $f[0, 1] = \frac{3 - 1}{1 - 0} = 2$, $f[1, 3] = \frac{13 - 3}{3 - 1} = 5$, $f[3, 4] = \frac{21 - 13}{4 - 3} = 8$.
   - Second differences: $f[0, 1, 3] = \frac{5 - 2}{3 - 0} = 1$, $f[1, 3, 4] = \frac{8 - 5}{4 - 1} = 1$.
   - Third difference: $f[0, 1, 3, 4] = \frac{1 - 1}{4 - 0} = 0$, confirming the exact interpolant is quadratic: $P_2(x) = 1 + 2x + 1\,x(x - 1) = x^2 + x + 1$.
2. **Chebyshev node minimax bound:** On $[-1, 1]$ with $n + 1 = 5$ Chebyshev roots ($n = 4$), $\max_{x \in [-1, 1]} |\omega_5(x)| = 2^{-4} = 0.0625$. For $f(x) = e^x$ on $[-1, 1]$ where $|f^{(5)}(\xi)| \le e^1 = 2.71828$, the worst-case error is bounded by $\frac{e}{5! \cdot 16} = \frac{2.71828}{1920} \approx 1.4158 \times 10^{-3}$.
3. **Rescaled interval:** On $[0, 4]$ with $n + 1 = 4$ Chebyshev roots ($n = 3$), the bound on $|\omega_4(x)|$ is $2 \left(\frac{4 - 0}{4}\right)^4 = 2.0$.

## 5. Model Assumptions and Scope Boundaries

Global polynomial error bounds assume $f \in C^{n+1}[a, b]$; functions with interior derivative discontinuities (e.g., $|x|$) lose spectral Chebyshev convergence and drop to algebraic rates. Vandermonde matrices are severely ill-conditioned in monomial basis for moderate $n$; evaluation should use Newton or barycentric Lagrange forms. All examples are synthetic mathematical benchmarks.
