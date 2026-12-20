# Polynomial Interpolation: Lagrange, Newton Divided Differences, and Chebyshev Nodes

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Existence, Uniqueness, and Lagrange vs. Newton Forms

Given $n + 1$ distinct nodes $x_0, x_1, \dots, x_n$ and values $y_i = f(x_i)$, there exists a **unique** polynomial $P_n \in \mathbb{P}_n$ satisfying $P_n(x_i) = y_i$ for all $i$. Uniqueness follows immediately from the Fundamental Theorem of Algebra: if $P_n, Q_n \in \mathbb{P}_n$ both interpolate the data, their difference $D_n = P_n - Q_n$ has degree at most $n$ yet vanishes at $n + 1$ distinct points, forcing $D_n \equiv 0$. Equivalently, the Vandermonde matrix $V_{ij} = x_i^j$ has nonzero determinant $\prod_{0 \le j < i \le n}(x_i - x_j) \neq 0$.

Constructing $P_n$ via the **Lagrange basis** uses cardinal polynomials $\ell_j(x) = \prod_{k \neq j} \frac{x - x_k}{x_j - x_k}$ ($\ell_j(x_i) = \delta_{ij}$), giving $P_n(x) = \sum_{j=0}^n y_j \ell_j(x)$—evaluated stably in $O(n)$ time via the second barycentric form $P_n(x) = \frac{\sum_j \frac{w_j}{x - x_j} y_j}{\sum_j \frac{w_j}{x - x_j}}$. Equivalently, **Newton's divided-difference form** constructs $P_n(x)$ incrementally:

$$P_n(x) = f[x_0] + f[x_0, x_1]\,(x - x_0) + \dots + f[x_0, \dots, x_n]\prod_{j=0}^{n-1}(x - x_j),$$

where $f[x_i, \dots, x_{i+k}] = \frac{f[x_{i+1}, \dots, x_{i+k}] - f[x_i, \dots, x_{i+k-1}]}{x_{i+k} - x_i}$. Appending a new node $(x_{n+1}, y_{n+1})$ adds only one diagonal to the divided-difference table without recomputing earlier coefficients.

## 2. Cauchy Remainder and the Runge Phenomenon

If $f \in C^{n+1}[a, b]$ and $x, x_0, \dots, x_n \in [a, b]$, there exists $\xi(x) \in (a, b)$ such that the interpolation error equals:

$$f(x) - P_n(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\,\omega_{n+1}(x), \qquad \omega_{n+1}(x) = \prod_{j=0}^n (x - x_j).$$

Equispaced polynomial interpolation on $[-1, 1]$ can diverge exponentially near the endpoints as $n \to \infty$—the **Runge phenomenon**, canonically exhibited by $f(x) = \frac{1}{1 + 25 x^2}$. On uniform grids, $|\omega_{n+1}(x)|$ peaks steeply near $\pm 1$, and the Lebesgue constant $\Lambda_n = \max_{x \in [-1,1]} \sum_{j=0}^n |\ell_j(x)|$ grows exponentially as $\Lambda_n^{\mathrm{eq}} \sim \frac{2^{n+1}}{e\,n\ln n}$, amplifying both analytic remainder terms and data noise exponentially.

## 3. Chebyshev Nodes and Optimal Minimax Bounds

Minimizing $\max_{x \in [-1, 1]} |\omega_{n+1}(x)|$ places the $n + 1$ interpolation nodes at the roots of the Chebyshev polynomial of the first kind $T_{n+1}(x) = \cos\big((n + 1)\arccos x\big)$:

$$x_k = \cos\!\left(\frac{(2k + 1)\pi}{2(n + 1)}\right), \qquad k = 0, 1, \dots, n$$

(mapped to $[a, b]$ via $\tilde{x}_k = \frac{a + b}{2} + \frac{b - a}{2} x_k$). Because $T_{n+1}$ has leading coefficient $2^n$, its monic normalization $\tilde{T}_{n+1}(x) = 2^{-n} T_{n+1}(x)$ achieves the sharp minimax bound $\max_{[-1, 1]} |\omega_{n+1}(x)| = 2^{-n}$, rescaling on $[a, b]$ to $2\left(\frac{b - a}{4}\right)^{n+1}$. Meanwhile, the Chebyshev Lebesgue constant grows only logarithmically, $\Lambda_n^{\mathrm{Cheb}} = \frac{2}{\pi}\ln(n + 1) + O(1)$, guaranteeing rapid convergence for all Lipschitz-continuous and analytic functions.

## 4. First-Principles Derivation

### A. Lagrange / Newton Divided-Difference Remainder Theorem

Fix any evaluation point $\bar{x} \in [a, b]$ distinct from all nodes $x_0, \dots, x_n$ (if $\bar{x} = x_j$, both sides vanish trivially). Define the auxiliary function $\phi \in C^{n+1}[a, b]$ by subtracting a scaled nodal polynomial chosen so $\phi(\bar{x}) = 0$:

$$\phi(t) = f(t) - P_n(t) - K\,\omega_{n+1}(t), \qquad K = \frac{f(\bar{x}) - P_n(\bar{x})}{\omega_{n+1}(\bar{x})}, \qquad \omega_{n+1}(t) = \prod_{j=0}^n (t - x_j).$$

Observe that $\phi(t)$ vanishes at $n + 2$ distinct points inside $[a, b]$: the $n + 1$ nodes $x_0, \dots, x_n$ plus $\bar{x}$. Applying **Rolle's theorem** successively across adjacent zeros:
- $\phi'(t)$ has at least $n + 1$ distinct zeros inside $(a, b)$;
- $\phi''(t)$ has at least $n$ distinct zeros inside $(a, b)$;
- Inductively, $\phi^{(n+1)}(t)$ has at least one zero $\xi \in (\min\{x_j, \bar{x}\}, \max\{x_j, \bar{x}\}) \subseteq (a, b)$.

Since $P_n \in \mathbb{P}_n$ has $P_n^{(n+1)} \equiv 0$ and the monic degree-$(n+1)$ polynomial $\omega_{n+1}(t) = t^{n+1} + \dots$ has $\omega_{n+1}^{(n+1)}(t) \equiv (n + 1)!$, evaluating $\phi^{(n+1)}(\xi) = 0$ gives:

$$0 = f^{(n+1)}(\xi) - K\,(n + 1)! \implies K = \frac{f^{(n+1)}(\xi)}{(n + 1)!}.$$

Substituting $K$ back yields the exact Cauchy remainder theorem:

$$f(\bar{x}) - P_n(\bar{x}) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\prod_{j=0}^n (\bar{x} - x_j).$$

Moreover, if we append $\bar{x}$ as an $(n+2)$-nd node to construct $P_{n+1}(t) = P_n(t) + f[x_0, \dots, x_n, \bar{x}]\,\omega_{n+1}(t)$ and evaluate at $t = \bar{x}$ (where $P_{n+1}(\bar{x}) = f(\bar{x})$), matching coefficients proves the divided-difference mean-value identity $f[x_0, \dots, x_n, \bar{x}] = \frac{f^{(n+1)}(\xi)}{(n + 1)!}$.

### B. Equispaced Runge Divergence Mechanism

Consider $f(x) = (1 + 25 x^2)^{-1}$ on $[-1, 1]$ with $n + 1$ equispaced nodes $x_j = -1 + \frac{2j}{n}$ ($h = 2/n$). Near the center $x \approx 0$, the factors $|x - x_j|$ pair symmetrically, giving $|\omega_{n+1}(0)| \approx \left(\frac{n}{2}\right)!^2 h^{n+1} \sim \left(\frac{1}{e}\right)^n$. Near the boundary $x = 1 - h/2$, however, the distances span $h/2, 3h/2, \dots, (2n-1)h/2$, so Stirling's approximation gives

$$|\omega_{n+1}(1 - h/2)| \approx n!\,h^{n+1} \sim \sqrt{2\pi n}\left(\frac{2}{e}\right)^n,$$

which is exponentially larger by a factor of $2^n$ than at the center! In complex potential theory, equispaced nodes have uniform density $\mu_{\mathrm{eq}}(x) = \frac{1}{2}$ on $[-1, 1]$, whose logarithmic potential $u(z) = \int_{-1}^1 \ln|z - t|\,\frac{dt}{2}$ attains $-1$ on the boundary of a cigar-shaped region excluding the poles $z = \pm i/5$ of $(1 + 25 z^2)^{-1}$; because those poles lie inside the divergence locus, $\|f - P_n\|_\infty \to \infty$ exponentially. By contrast, Chebyshev nodes cluster near $\pm 1$ with arcsine density $\mu_{\mathrm{Cheb}}(x) = \frac{1}{\pi\sqrt{1 - x^2}}$, whose equipotentials are Bernstein ellipses $E_\rho$ shrinking arbitrarily close to $[-1, 1]$—guaranteeing geometric convergence $O(\rho^{-n})$ for every function analytic on $[-1, 1]$!

### C. Chebyshev Minimax Optimality Proof ($\max_{[-1, 1]} |\prod(x - x_j)| = 2^{-n}$)

Define $T_m(x) = \cos(m\theta)$ where $x = \cos\theta$, $\theta \in [0, \pi]$. Applying the trigonometric identity $\cos((m+1)\theta) + \cos((m-1)\theta) = 2\cos\theta\cos(m\theta)$ gives the three-term recurrence $T_{m+1}(x) = 2x T_m(x) - T_{m-1}(x)$ with $T_0(x) = 1$, $T_1(x) = x$. By induction, $T_{n+1}(x)$ is a polynomial of exact degree $n + 1$ with leading coefficient $2^n$ (for $n \ge 0$). Hence $\tilde{T}_{n+1}(x) = 2^{-n} T_{n+1}(x)$ is **monic** of degree $n + 1$, has $n + 1$ distinct roots $x_k = \cos\frac{(2k+1)\pi}{2(n+1)} \in (-1, 1)$, and attains alternating extrema of magnitude $2^{-n}$ at the $n + 2$ Chebyshev points $t_j = \cos\frac{j\pi}{n+1}$ ($j = 0, \dots, n+1$):

$$\tilde{T}_{n+1}(t_j) = (-1)^j\,2^{-n}.$$

Suppose for contradiction that some other monic polynomial $q(x)$ of degree $n + 1$ achieved a strictly smaller uniform norm on $[-1, 1]$: $\max_{[-1,1]} |q(x)| < 2^{-n}$. Consider the difference $d(x) = \tilde{T}_{n+1}(x) - q(x)$. Because both $\tilde{T}_{n+1}$ and $q$ are monic of degree $n + 1$, the $x^{n+1}$ terms cancel, so $\deg(d) \le n$. Yet at every extremum $t_j$ ($j = 0, \dots, n+1$), $|q(t_j)| < 2^{-n} = |\tilde{T}_{n+1}(t_j)|$, forcing $d(t_j)$ to inherit the strictly alternating sign $(-1)^j$ across all $n + 2$ points $t_0 > t_1 > \dots > t_{n+1}$. By the Intermediate Value Theorem, $d(x)$ must possess at least $n + 1$ distinct roots in $(-1, 1)$, contradicting $\deg(d) \le n$ unless $d \equiv 0$. Therefore, every monic degree-$(n+1)$ polynomial satisfies $\max_{[-1,1]} |q(x)| \ge 2^{-n}$, with equality uniquely attained by the Chebyshev nodal polynomial! Affine rescaling $x = \frac{a+b}{2} + \frac{b-a}{2}t$ multiplies each of the $n + 1$ factors by $\frac{b - a}{2}$, yielding $\max_{[a,b]} |\omega_{n+1}(x)| = 2^{-n}\left(\frac{b-a}{2}\right)^{n+1} = 2\left(\frac{b-a}{4}\right)^{n+1}$.

## 5. Quantitative Scaling & Regime Comparison

| Node Distribution / Representation | Nodal Polynomial Bound $\max_{[-1,1]} |\omega_{n+1}|$ | Lebesgue Constant $\Lambda_n$ | Eval Cost | Stability / Convergence Regime |
| --- | --- | --- | --- | --- |
| Monomial Vandermonde ($V c = y$) | Depends on nodes | Depends on nodes | $O(n)$ Horner | $\kappa_2(V)$ grows exponentially ($\gtrsim 2^n$); numerically singular |
| Equispaced Lagrange / Newton | $\sim \sqrt{2\pi n}\,(2/e)^n$ near $\pm 1$ | $\sim \frac{2^{n+1}}{e\,n\ln n}$ | $O(n^2)$ / $O(n)$ | Runge divergence for analytic $f$ with close complex poles |
| Chebyshev roots (1st kind) | Exact minimax $2^{-n}$ | $\frac{2}{\pi}\ln(n + 1) + 0.96$ | $O(n)$ barycentric | Spectral $O(\rho^{-n})$ for analytic $f$; $\Lambda_{100} \approx 3.9$ |
| Chebyshev extrema (Clenshaw–Curtis) | $2^{-n+1}$ (nested grids) | $\frac{2}{\pi}\ln(n) + O(1)$ | $O(n \log n)$ via DCT | Nested $n \to 2n$ refinement reuses prior evaluations |
| Piecewise cubic spline (local) | Local $O(h^4)$ | $O(1)$ bounded | $O(n)$ solve + $O(1)$ eval | Immune to Runge; handles rough/non-analytic functions |

## 6. Worked Example: Divided Differences, Equispaced Remainder, and Chebyshev Bound

1. **Newton divided-difference table:** For nodes $(0, 1)$, $(1, 3)$, $(3, 13)$, $(4, 21)$:
   - First differences: $f[0, 1] = \frac{3 - 1}{1 - 0} = 2$, $f[1, 3] = \frac{13 - 3}{3 - 1} = 5$, $f[3, 4] = \frac{21 - 13}{4 - 3} = 8$.
   - Second differences: $f[0, 1, 3] = \frac{5 - 2}{3 - 0} = 1$, $f[1, 3, 4] = \frac{8 - 5}{4 - 1} = 1$.
   - Third difference: $f[0, 1, 3, 4] = \frac{1 - 1}{4 - 0} = 0$, confirming the exact interpolant is quadratic: $P_2(x) = 1 + 2x + 1\,x(x - 1) = x^2 + x + 1$.
2. **Chebyshev node minimax bound:** On $[-1, 1]$ with $n + 1 = 5$ Chebyshev roots ($n = 4$), $\max_{x \in [-1, 1]} |\omega_5(x)| = 2^{-4} = 0.0625$. For $f(x) = e^x$ on $[-1, 1]$ where $|f^{(5)}(\xi)| \le e^1 = 2.71828$, the worst-case error is bounded by $\frac{e}{5! \cdot 16} = \frac{2.71828}{1920} \approx 1.4158 \times 10^{-3}$.
3. **Rescaled interval:** On $[0, 4]$ with $n + 1 = 4$ Chebyshev roots ($n = 3$), the bound on $|\omega_4(x)|$ is $2 \left(\frac{4 - 0}{4}\right)^4 = 2.0$.

## 7. Model Breakdown & Floating-Point/Solver Confounders

1. **Exponential Vandermonde ill-conditioning:** Solving $V c = y$ in the monomial basis $\{1, x, \dots, x^n\}$ yields $\kappa_2(V) > 10^{16}$ by $n \approx 25$ even on Chebyshev nodes; always evaluate in barycentric Lagrange or Chebyshev-basis Clenshaw form.
2. **Non-smoothness destroying spectral convergence:** Global Chebyshev interpolation achieves exponential $O(\rho^{-n})$ decay only for functions analytic in a complex neighborhood of $[a, b]$; an interior corner such as $|x|$ slows convergence to algebraic $O(n^{-1})$ with persistent Gibbs-like oscillations near the kink.
3. **Node-ordering cancellation in Newton divided differences:** Even on Chebyshev nodes, ordering nodes monotonically left-to-right can overflow or underflow intermediate divided differences for $n > 50$; Leja ordering or barycentric Lagrange weights prevent numerical blow-up.
4. **Extrapolation amplification outside $[a, b]$:** Because $|\omega_{n+1}(x)|$ grows like $|x|^{n+1}$ beyond the node convex hull, high-degree polynomial extrapolation amplifies noise exponentially and must never be treated as valid outside the sampled interval.

All interpolation examples and remainder bounds here are synthetic educational illustrations carrying no DO-178C software-qualification, FDA medical-algorithm, or operational safety claims.
