# Numerical Differentiation, Richardson Extrapolation, and Gauss–Legendre Quadrature

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Finite Differences, Optimal Step Selection, and Richardson Extrapolation

Approximating $f'(x)$ from Taylor expansions balances truncation error against floating-point roundoff. For the central difference $D_c(h) = \frac{f(x + h) - f(x - h)}{2h}$ with $|f'''| \le M_3$ and function evaluation error bounded by $\epsilon_f \sim u |f(x)|$:

$$|D_c(h) - f'(x)| \le \frac{M_3}{6}\,h^2 + \frac{\epsilon_f}{h}.$$

Differentiating with respect to $h$ gives the optimal balance step $h_{\text{opt}} = \left(\frac{3\epsilon_f}{M_3}\right)^{1/3} \sim \epsilon_{\text{mach}}^{1/3} \approx 6 \times 10^{-6}$ in `binary64`, achieving best attainable error $O(\epsilon_{\text{mach}}^{2/3}) \approx 10^{-11}$. By contrast, forward differences $D_+(h) = \frac{f(x+h)-f(x)}{h}$ balance $O(h)$ truncation with $O(\epsilon_f / h)$ roundoff at $h_{\text{opt}} \sim \epsilon_{\text{mach}}^{1/2} \approx 1.5 \times 10^{-8}$.

When $D(h) = f'(x) + c_p h^p + O(h^q)$ has known leading error order $p$, **Richardson extrapolation** combines $D(h)$ and $D(h/2)$ to eliminate the $h^p$ term:

$$D_{\text{R}} = \frac{2^p D(h/2) - D(h)}{2^p - 1}.$$

For central differences ($p = 2$), $D_{\text{R}} = \frac{4 D_c(h/2) - D_c(h)}{3}$ yields $O(h^4)$ accuracy.

## 2. Composite Newton–Cotes Quadrature Error Terms

Integrating $\int_a^b f(x)\,dx$ over $N$ uniform subintervals of width $h = (b - a)/N$:
- **Composite Trapezoid ($T_N$):**
  $$T_N = h\left[\frac{1}{2}f(a) + \sum_{k=1}^{N-1} f(x_k) + \frac{1}{2}f(b)\right], \qquad I - T_N = -\frac{b - a}{12}\,h^2\,f''(\xi).$$
- **Composite Simpson's Rule ($S_N$, even $N$):**
  $$S_N = \frac{h}{3}\left[f(a) + 4\sum_{\text{odd } k} f(x_k) + 2\sum_{\text{even } k} f(x_k) + f(b)\right], \qquad I - S_N = -\frac{b - a}{180}\,h^4\,f^{(4)}(\xi).$$

Applying one Richardson step to $T_N$ and $T_{2N}$ produces $S_{2N} = \frac{4 T_{2N} - T_N}{3}$, the foundation of **Romberg integration**.

## 3. Orthogonal Polynomials and Gauss–Legendre Quadrature

Unlike Newton–Cotes rules that fix equispaced nodes (achieving degree of exactness $\le n$), **$n$-point Gaussian quadrature** chooses both $n$ nodes $x_i$ and $n$ weights $w_i$ ($2n$ degrees of freedom) to integrate every polynomial of degree $\le 2n - 1$ **exactly**:

$$\int_{-1}^1 f(t)\,dt \approx \sum_{i=1}^n w_i\,f(x_i),$$

where $x_i$ are the roots of the Legendre polynomial $P_n(t)$, all weights $w_i > 0$ (eliminating subtractive cancellation that plagues high-order Newton–Cotes rules), and $\sum_{i=1}^n w_i = 2$. Mapping $[-1, 1]$ to $[a, b]$ via $x = \frac{a+b}{2} + \frac{b-a}{2}t$ scales the weights by $\frac{b-a}{2}$:
- $n = 2$: $x_{1,2} = \pm \frac{1}{\sqrt{3}}$, $w_1 = w_2 = 1$ (exact for cubics, degree $\le 3$).
- $n = 3$: $x = \{-\sqrt{3/5},\, 0,\, +\sqrt{3/5}\}$, $w = \{\frac{5}{9},\, \frac{8}{9},\, \frac{5}{9}\}$ (exact for quintics, degree $\le 5$).

## 4. Worked Example: Richardson Derivative, Composite Trapezoid, and 2-Point Gauss

1. **Richardson extrapolation on $f'(x)$ ($p = 2$):** Suppose central differences give $D_c(h) = 1.6240$ and $D_c(h/2) = 1.6060$. Then:
   $$D_{\text{R}} = \frac{4(1.6060) - 1.6240}{3} = \frac{4.8000}{3} = 1.6000.$$
2. **2-point Gauss–Legendre on $[0, 2]$ for $f(x) = x^3 + 2x$:** Mapping $x = 1 + t$ with $dx = dt$ ($dt$-weight scaling $\frac{2 - 0}{2} = 1$) gives nodes $x_{1,2} = 1 \mp \frac{1}{\sqrt{3}}$ and $w_1 = w_2 = 1$:
   $$Q_2 = f\left(1 - \frac{1}{\sqrt{3}}\right) + f\left(1 + \frac{1}{\sqrt{3}}\right) = \left[\left(1 - \frac{1}{\sqrt{3}}\right)^3 + \left(1 + \frac{1}{\sqrt{3}}\right)^3\right] + 2(2) = 2\left(1 + 3\cdot\frac{1}{3}\right) + 4 = 8.000,$$
   matching $\int_0^2 (x^3 + 2x)\,dx = \left[\frac{x^4}{4} + x^2\right]_0^2 = 4 + 4 = 8$ identically!
3. **Composite trapezoid error bound:** For $\int_0^1 e^{-x^2}\,dx$ with $|f''(x)| = |(4x^2 - 2)e^{-x^2}| \le 2.0$ and $N = 10$ ($h = 0.10$), $|I - T_{10}| \le \frac{1}{12}(0.10)^2 (2.0) = 1.667 \times 10^{-3}$.

## 5. Model Assumptions and Scope Boundaries

Finite-difference step formulas assume smooth noise-free evaluations; noisy experimental derivatives amplify error as $O(\sigma / h)$ and require Savitzky–Golay or regularized differentiation. Gauss–Legendre high-order accuracy assumes analyticity on $[a, b]$; endpoint singularities (e.g., $\sqrt{x}$) degrade convergence unless mapped or handled via Gauss–Jacobi weights. All examples are synthetic numerical illustrations.
