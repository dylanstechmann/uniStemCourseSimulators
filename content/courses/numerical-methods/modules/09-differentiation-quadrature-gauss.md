# Numerical Differentiation, Richardson Extrapolation, and Gauss–Legendre Quadrature

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Finite Differences, Optimal Step Selection, and Richardson Extrapolation

Approximating $f'(x)$ from Taylor expansions balances truncation error against floating-point roundoff. For the forward difference $D_+(h) = \frac{f(x + h) - f(x)}{h}$ ($O(h)$ truncation), optimal balancing occurs at $h_{\mathrm{opt}} \sim \varepsilon_{\mathrm{mach}}^{1/2} \approx 1.5 \times 10^{-8}$ in `binary64`, limiting accuracy to $O(\varepsilon_{\mathrm{mach}}^{1/2}) \approx 10^{-8}$. For the central difference $D_c(h) = \frac{f(x + h) - f(x - h)}{2h}$ with $|f'''| \le M_3$ and function evaluation error bounded by $\varepsilon_f \sim u |f(x)|$:

$$|D_c(h) - f'(x)| \le \frac{M_3}{6}\,h^2 + \frac{\varepsilon_f}{h},$$

yielding $h_{\mathrm{opt}} = \left(\frac{3\varepsilon_f}{M_3}\right)^{1/3} \sim \varepsilon_{\mathrm{mach}}^{1/3} \approx 6 \times 10^{-6}$ and best attainable error $O(\varepsilon_{\mathrm{mach}}^{2/3}) \approx 10^{-11}$.

When an estimator $D(h) = I + c_p h^p + O(h^q)$ ($q > p$) carries a known leading power $p$, **Richardson extrapolation** combines $D(h)$ and $D(h/2)$ to annihilate the $h^p$ term:

$$D_{\mathrm{R}} = \frac{2^p D(h/2) - D(h)}{2^p - 1}.$$

For central differences ($p = 2$), $D_{\mathrm{R}} = \frac{4 D_c(h/2) - D_c(h)}{3}$ upgrades accuracy from $O(h^2)$ to $O(h^4)$.

## 2. Composite Newton–Cotes Quadrature and Romberg Integration

Integrating $I = \int_a^b f(x)\,dx$ over $N$ uniform panels of width $h = (b - a)/N$:
- **Composite Trapezoid ($T_N$):**
  $$T_N = h\left[\frac{1}{2}f(a) + \sum_{k=1}^{N-1} f(x_k) + \frac{1}{2}f(b)\right], \qquad I - T_N = -\frac{b - a}{12}\,h^2\,f''(\xi).$$
- **Composite Simpson's Rule ($S_N$, even $N$):**
  $$S_N = \frac{h}{3}\left[f(a) + 4\sum_{\text{odd } k} f(x_k) + 2\sum_{\text{even } k} f(x_k) + f(b)\right], \qquad I - S_N = -\frac{b - a}{180}\,h^4\,f^{(4)}(\xi).$$

By the Euler–Maclaurin formula, smooth integrands have strictly even error powers in $T_N$, so applying one Richardson elimination to $T_N$ and $T_{2N}$ recovers $S_{2N} = \frac{4 T_{2N} - T_N}{3}$, and iterating this triangular tableau defines **Romberg integration**.

## 3. Orthogonal Polynomials and Gauss–Legendre Quadrature

Unlike Newton–Cotes rules that fix equispaced nodes (achieving degree of exactness $\le n$ for $n + 1$ nodes and suffering negative weights for $n \ge 8$), **$n$-point Gaussian quadrature** optimizes both $n$ nodes $x_i$ and $n$ weights $w_i$ ($2n$ degrees of freedom) to integrate every polynomial of degree $\le 2n - 1$ **exactly**:

$$\int_{-1}^1 f(t)\,dt \approx \sum_{i=1}^n w_i\,f(x_i),$$

where $x_i$ are the $n$ simple roots of the Legendre polynomial $P_n(t)$, every weight $w_i > 0$ (preventing subtractive cancellation), and $\sum_{i=1}^n w_i = 2$. Mapping $[-1, 1]$ to $[a, b]$ via $x = \frac{a + b}{2} + \frac{b - a}{2} t$ multiplies weights by $\frac{b - a}{2}$:
- $n = 2$: $x_{1,2} = \pm \frac{1}{\sqrt{3}}$, $w_1 = w_2 = 1$ (exact for cubics, degree $\le 3$).
- $n = 3$: $x = \{-\sqrt{3/5},\, 0,\, +\sqrt{3/5}\}$, $w = \{\frac{5}{9},\, \frac{8}{9},\, \frac{5}{9}\}$ (exact for quintics, degree $\le 5$).

## 4. First-Principles Derivation

### A. Truncation vs. Roundoff Optimal Step Size ($h_{\mathrm{opt}} \sim \varepsilon^{1/2}$ vs. $\varepsilon^{1/3}$)

Suppose every floating-point evaluation returns $\tilde{f}(x) = f(x) + \eta(x)$ with $|\eta(x)| \le \varepsilon_f$ (where $\varepsilon_f \approx u |f(x)|$ in clean arithmetic).

**Forward difference ($D_+(h)$):** Expanding $f(x + h) = f(x) + h f'(x) + \frac{1}{2} h^2 f''(\xi)$ with $|f''(\xi)| \le M_2$ gives

$$\left|\frac{\tilde{f}(x + h) - \tilde{f}(x)}{h} - f'(x)\right| \le \frac{M_2}{2}\,h + \frac{|\eta(x+h)| + |\eta(x)|}{h} \le \frac{M_2}{2}\,h + \frac{2\varepsilon_f}{h} \equiv E_+(h).$$

Differentiating $E_+(h)$ with respect to $h$ and setting $E_+'(h_{\mathrm{opt}}) = 0$ yields:

$$\frac{M_2}{2} - \frac{2\varepsilon_f}{h_{\mathrm{opt}}^2} = 0 \implies h_{\mathrm{opt}} = 2\sqrt{\frac{\varepsilon_f}{M_2}} \sim \varepsilon_{\mathrm{mach}}^{1/2}, \qquad E_+(h_{\mathrm{opt}}) = 2\sqrt{M_2 \varepsilon_f} \sim \varepsilon_{\mathrm{mach}}^{1/2}.$$

At $h_{\mathrm{opt}}$, truncation error and roundoff error contribute identically ($\sqrt{M_2 \varepsilon_f}$ each).

**Central difference ($D_c(h)$):** Subtracting the Taylor expansions $f(x \pm h) = f(x) \pm h f'(x) + \frac{h^2}{2} f''(x) \pm \frac{h^3}{6} f'''(\xi_\pm)$ cancels all even powers cleanly. With $|f'''| \le M_3$:

$$\left|\frac{\tilde{f}(x + h) - \tilde{f}(x - h)}{2h} - f'(x)\right| \le \frac{M_3}{6}\,h^2 + \frac{2\varepsilon_f}{2h} = \frac{M_3}{6}\,h^2 + \frac{\varepsilon_f}{h} \equiv E_c(h).$$

Setting $E_c'(h_{\mathrm{opt}}) = \frac{M_3}{3} h_{\mathrm{opt}} - \frac{\varepsilon_f}{h_{\mathrm{opt}}^2} = 0$ solves directly for:

$$h_{\mathrm{opt}} = \left(\frac{3\varepsilon_f}{M_3}\right)^{1/3} \sim \varepsilon_{\mathrm{mach}}^{1/3}, \qquad E_c(h_{\mathrm{opt}}) = \frac{3}{2}\left(\frac{M_3}{3}\right)^{1/3} \varepsilon_f^{2/3} \sim \varepsilon_{\mathrm{mach}}^{2/3}.$$

Thus central differences not only tolerate a $\sim 400\times$ larger step size than forward differences in `binary64`, they also gain roughly $3$ extra decimal digits at the optimal V-curve minimum (where roundoff equals twice the truncation error).

### B. Richardson Extrapolation and Romberg Elimination Proof

Let $A(h)$ be a discretization estimator with asymptotic expansion in powers of $h$:

$$A(h) = I + c_1 h^{p_1} + c_2 h^{p_2} + c_3 h^{p_3} + \dots, \qquad 0 < p_1 < p_2 < p_3 < \dots$$

Evaluating $A$ at refined step $h / r$ (typically $r = 2$) scales the leading error by $r^{-p_1}$:

$$A(h / r) = I + c_1 r^{-p_1} h^{p_1} + c_2 r^{-p_2} h^{p_2} + \dots$$

Multiplying the refined equation by $r^{p_1}$, subtracting the coarse equation, and dividing by $r^{p_1} - 1$ eliminates $c_1 h^{p_1}$ identically:

$$A^{(1)}(h) = \frac{r^{p_1} A(h/r) - A(h)}{r^{p_1} - 1} = I + c_2 \frac{r^{p_1 - p_2} - 1}{r^{p_1} - 1}\,h^{p_2} + O(h^{p_3}).$$

For the composite trapezoid rule on $f \in C^{2m+2}[a, b]$, the **Euler–Maclaurin summation formula** proves that the error expands solely in *even* powers $h^2, h^4, h^6, \dots$:

$$T(h) = I + \sum_{k=1}^{m} \frac{B_{2k}}{(2k)!}\big(f^{(2k-1)}(b) - f^{(2k-1)}(a)\big)\,h^{2k} + O(h^{2m+2}),$$

where $B_{2k}$ are Bernoulli numbers ($B_2 = \frac{1}{6}$, $B_4 = -\frac{1}{30}$). Defining the Romberg table $R_{j, 0} = T((b-a)/2^j)$ and recursively eliminating $h^{2k}$ via

$$R_{j, k} = \frac{4^k R_{j, k-1} - R_{j-1, k-1}}{4^k - 1}$$

annihilates $h^2, h^4, \dots, h^{2k}$ in turn, driving accuracy to $O(h^{2k+2})$ on smooth periodic or non-periodic integrands (note $R_{j,1} = S_{2^j}$ identically).

### C. Orthogonal-Polynomial Gaussian Quadrature Exactness ($2n - 1$) and Positive Weights

Let $\{P_0, P_1, \dots, P_n\}$ be the monic orthogonal polynomials on $[-1, 1]$ with respect to a positive weight $w(t) > 0$ ($\int_{-1}^1 w(t) P_j(t) P_k(t)\,dt = 0$ for $j \neq k$; $w(t) \equiv 1$ gives Legendre polynomials). Let $x_1 < x_2 < \dots < x_n$ be the $n$ simple real roots of $P_n(t)$ inside $(-1, 1)$, and set interpolatory Lagrange weights $w_i = \int_{-1}^1 w(t)\,\ell_i(t)\,dt$.

**Proof of exactness up to degree $2n - 1$:** Take any polynomial $p \in \mathbb{P}_{2n-1}$. By polynomial long division, write

$$p(t) = q(t)\,P_n(t) + r(t), \qquad \deg(q) \le n - 1,\quad \deg(r) \le n - 1.$$

Integrate both sides against $w(t)$: because $\deg(q) < n$, $q$ is a linear combination of $P_0, \dots, P_{n-1}$ and hence **orthogonal** to $P_n$, forcing $\int_{-1}^1 w(t) q(t) P_n(t)\,dt = 0$. Meanwhile, because $\deg(r) \le n - 1$, its Lagrange interpolant on the $n$ nodes $x_i$ reproduces $r(t)$ identically, so $\int_{-1}^1 w(t) r(t)\,dt = \sum_{i=1}^n w_i r(x_i)$. Finally, since $P_n(x_i) = 0$ at every node, $r(x_i) = p(x_i) - q(x_i) P_n(x_i) = p(x_i)$, proving

$$\int_{-1}^1 w(t)\,p(t)\,dt = \int_{-1}^1 w(t)\,r(t)\,dt = \sum_{i=1}^n w_i\,r(x_i) = \sum_{i=1}^n w_i\,p(x_i).$$

**Proof of strict positivity of weights ($w_i > 0$):** For any fixed index $k \in \{1, \dots, n\}$, the squared Lagrange polynomial $p(t) = [\ell_k(t)]^2$ has degree $2(n - 1) = 2n - 2 \le 2n - 1$, so the quadrature rule integrates it *exactly*:

$$0 < \int_{-1}^1 w(t)\,\big(\ell_k(t)\big)^2\,dt = \sum_{i=1}^n w_i\,\big(\ell_k(x_i)\big)^2 = \sum_{i=1}^n w_i\,\delta_{ik}^2 = w_k.$$

Because $w_k > 0$ for every $n$, the quadrature condition number $\sum |w_i| / \sum w_i \equiv 1$ identically, completely eliminating rounding instability! No $n$-point rule can integrate degree $2n$ exactly because $p(t) = \prod_{i=1}^n (t - x_i)^2 \ge 0$ has positive integral yet vanishes at all $n$ nodes.

## 5. Quantitative Scaling & Regime Comparison

| Differentiation / Quadrature Rule | Leading Truncation Error | Optimal Step / Degree of Exactness | Roundoff / Stability Profile |
| --- | --- | --- | --- |
| Forward difference $D_+(h)$ | $\frac{1}{2} h f''(\xi)$ | $h_{\mathrm{opt}} = 2\sqrt{\varepsilon_f / M_2} \sim 10^{-8}$ | Floor $E_{\min} \sim \varepsilon_{\mathrm{mach}}^{1/2} \approx 10^{-8}$ |
| Central difference $D_c(h)$ | $\frac{1}{6} h^2 f'''(\xi)$ | $h_{\mathrm{opt}} = (3\varepsilon_f / M_3)^{1/3} \sim 10^{-6}$ | Floor $E_{\min} \sim \varepsilon_{\mathrm{mach}}^{2/3} \approx 10^{-11}$ |
| Complex-step derivative $\operatorname{Im} f(x + ih)/h$ | $\frac{1}{6} h^2 f'''(x)$ | Zero subtractive cancellation ($h \sim 10^{-100}$) | Full `binary64` precision ($O(u)$) for analytic $f$ |
| Composite Trapezoid ($N$ panels) | $-\frac{b-a}{12} h^2 f''(\xi)$ | Degree $1$ (superconvergent for periodic $f$) | All positive weights; robust on rough functions |
| Composite Simpson ($N$ even) | $-\frac{b-a}{180} h^4 f^{(4)}(\xi)$ | Degree $3$ (equals Romberg $R_{j,1}$) | All positive weights; degrades if $f \notin C^4$ |
| $n$-point Gauss–Legendre | $\frac{(b-a)^{2n+1} (n!)^4}{(2n+1)[(2n)!]^3} f^{(2n)}(\xi)$ | Degree $2n - 1$ (maximum possible) | Strictly positive $w_i > 0$; spectral on analytic $f$ |

## 6. Worked Example: Richardson Derivative, Composite Trapezoid, and 2-Point Gauss

1. **Richardson extrapolation on $f'(x)$ ($p = 2$):** Suppose central differences give $D_c(h) = 1.6240$ and $D_c(h/2) = 1.6060$. Then:
   $$D_{\mathrm{R}} = \frac{4(1.6060) - 1.6240}{3} = \frac{4.8000}{3} = 1.6000.$$
2. **2-point Gauss–Legendre on $[0, 2]$ for $f(x) = x^3 + 2x$:** Mapping $x = 1 + t$ with $dx = dt$ (weight scaling $\frac{2 - 0}{2} = 1$) gives nodes $x_{1,2} = 1 \mp \frac{1}{\sqrt{3}}$ and $w_1 = w_2 = 1$:
   $$Q_2 = f\!\left(1 - \frac{1}{\sqrt{3}}\right) + f\!\left(1 + \frac{1}{\sqrt{3}}\right) = \left[\left(1 - \frac{1}{\sqrt{3}}\right)^3 + \left(1 + \frac{1}{\sqrt{3}}\right)^3\right] + 2(2) = 2\left(1 + 3\cdot\frac{1}{3}\right) + 4 = 8.000,$$
   matching $\int_0^2 (x^3 + 2x)\,dx = \left[\frac{x^4}{4} + x^2\right]_0^2 = 4 + 4 = 8$ identically!
3. **Composite trapezoid error bound:** For $\int_0^1 e^{-x^2}\,dx$ with $|f''(x)| = |(4x^2 - 2)e^{-x^2}| \le 2.0$ and $N = 10$ ($h = 0.10$), $|I - T_{10}| \le \frac{1}{12}(0.10)^2 (2.0) = 1.667 \times 10^{-3}$.

## 7. Model Breakdown & Floating-Point/Solver Confounders

1. **Noisy data collapsing finite differences:** When measurements carry stochastic noise $\sigma_\eta \sim 10^{-3} \gg u$, optimal differentiation shifts to macroscopic steps $h_{\mathrm{opt}} \sim (3\sigma_\eta / M_3)^{1/3} \sim 0.1$; shrinking $h$ further amplifies noise as $\sigma_\eta / h$, requiring Savitzky–Golay or regularized spline smoothing.
2. **Overshooting past $h_{\mathrm{opt}}$ in Richardson extrapolation:** Applying Richardson extrapolation inside the roundoff-dominated regime ($h < h_{\mathrm{opt}}$) *amplifies* rounding error instead of canceling truncation error because roundoff scales as $h^{-1}$ rather than $+h^p$.
3. **Endpoint derivative singularities defeating Romberg and Gauss–Legendre:** Integrals like $\int_0^1 \sqrt{x}\,dx$ have unbounded derivatives at $x = 0$, introducing fractional error powers $h^{3/2}$ that violate the even-power Euler–Maclaurin hypothesis and slow Gauss–Legendre to algebraic decay unless transformed (e.g., $x = u^2$ or tanh–sinh quadrature).
4. **High-degree Newton–Cotes negative weights:** Beyond $n = 8$, closed equispaced Newton–Cotes formulas develop large alternating-sign weights ($\sum |w_i| \to \infty$), causing catastrophic cancellation even on smooth polynomials; composite low-order rules or Gauss–Legendre/Clenshaw–Curtis rules must be used instead.

All differentiation and quadrature benchmarks here are synthetic educational illustrations carrying no DO-178C software-qualification, FDA medical-algorithm, or operational safety claims.
