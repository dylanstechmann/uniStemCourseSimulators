# Root Finding I: Bisection Bracketing, Fixed-Point Contraction, and Acceleration

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Bisection Bracketing and Exact Iteration Guarantees

Let $f: [a_0, b_0] \to \mathbb{R}$ be continuous on a closed interval satisfying the opposite-sign bracketing condition $f(a_0)\,f(b_0) < 0$. By the Intermediate Value Theorem, at least one root $r \in (a_0, b_0)$ exists. At step $k \ge 0$, the bisection method evaluates the midpoint $m_k = \frac{1}{2}(a_k + b_k)$ (implemented stably as $a_k + \frac{1}{2}(b_k - a_k)$ to prevent midpoint overflow) and replaces whichever endpoint shares the sign of $f(m_k)$.

After $n$ midpoint evaluations, the bracket width shrinks deterministically by $2^{-n}$:

$$b_n - a_n = \frac{b_0 - a_0}{2^n}.$$

Taking the midpoint $m_n = \frac{1}{2}(a_n + b_n)$ as the iterate after $n$ halvings (or $c_k$ as the $k$-th midpoint with $k=1$ corresponding to $[a_0, b_0]$), the worst-case absolute error obeys:

$$|r - m_n| \le \frac{b_0 - a_0}{2^{n+1}}$$

if $m_n$ is the midpoint of $[a_n, b_n]$ after $n$ interval updates, or $|r - m_k| \le \frac{b_0 - a_0}{2^k}$ for the $k$-th midpoint $m_1 = \frac{a_0+b_0}{2}, m_2, \dots$. Achieving a strict tolerance $\varepsilon$ from initial width $W_0 = b_0 - a_0$ requires at least $n \ge \lceil \log_2(W_0 / \varepsilon) \rceil$ bracket reductions. Bisection converges unconditionally for every continuous sign-changing bracket, gains roughly one decimal digit every $\log_2(10) \approx 3.322$ steps, and never diverges—at the cost of slow linear rate $\frac{1}{2}$.

## 2. Fixed-Point Iteration and the Banach Contraction Theorem

Rewriting $f(x) = 0$ as $x = g(x)$ turns root finding into seeking a fixed point $r = g(r)$ via the recurrence $x_{k+1} = g(x_k)$. Suppose $g$ maps a closed interval $[a, b]$ into itself ($g([a, b]) \subseteq [a, b]$) and satisfies a Lipschitz contraction bound with constant $L < 1$:

$$|g(x) - g(y)| \le L\,|x - y| \qquad \forall\,x, y \in [a, b].$$

Then $g$ possesses a unique fixed point $r \in [a, b]$, and iterates from any $x_0 \in [a, b]$ converge linearly with a priori and a posteriori error bounds:

$$|x_k - r| \le \frac{L^k}{1 - L}\,|x_1 - x_0|, \qquad |x_k - r| \le \frac{L}{1 - L}\,|x_k - x_{k-1}|.$$

Locally near a smooth fixed point $r$, if $g \in C^1$, the asymptotic error ratio satisfies $e_{k+1} / e_k \to g'(r)$. Consequently:
- $|g'(r)| < 1$: locally convergent (monotone if $0 < g'(r) < 1$, oscillatory if $-1 < g'(r) < 0$).
- $|g'(r)| > 1$: locally divergent even if $x_0$ starts close to $r$.
- $g'(r) = 0$: at least quadratic convergence when $g''(r)$ exists.

## 3. Root Conditioning and Aitken $\Delta^2$ Acceleration

A simple root ($f'(r) \neq 0$) perturbed by residual $\delta$ satisfies $f(r + \Delta r) \approx f'(r)\,\Delta r = \delta$, giving root sensitivity $|\Delta r| \approx |\delta| / |f'(r)|$. For a root of multiplicity $m$ where $f(r) = f'(r) = \dots = f^{(m-1)}(r) = 0$ and $f^{(m)}(r) \neq 0$, Taylor expansion yields:

$$|\Delta r| \approx \left(\frac{m!\,|\delta|}{|f^{(m)}(r)|}\right)^{1/m}.$$

If $m = 3$ and residual noise is $\delta \sim 10^{-15}$, the root itself is identifiable only to $(6 \times 10^{-15})^{1/3} \approx 1.8 \times 10^{-5}$—losing two-thirds of the decimal digits!

When a linearly convergent fixed-point sequence satisfies $x_{k+1} - r \approx \lambda(x_k - r)$ with $\lambda = g'(r) \neq 1$, eliminating the unknown $r$ across three consecutive terms $(x_k, x_{k+1}, x_{k+2})$ produces **Aitken's $\Delta^2$ extrapolation**:

$$\hat{x}_k = x_k - \frac{(\Delta x_k)^2}{\Delta^2 x_k} = x_k - \frac{(x_{k+1} - x_k)^2}{x_{k+2} - 2x_{k+1} + x_k}.$$

Iteratively restarting the fixed-point map from $\hat{x}_k$ defines **Steffensen's method**, which achieves quadratic convergence without evaluating analytic derivatives $f'(x)$.

## 4. Worked Example: Bisection Count, Fixed-Point Contraction, and Aitken Extrapolation

Consider solving $f(x) = x^3 + x - 3 = 0$ on $[a_0, b_0] = [1.0, 2.0]$:

1. **Bisection bracket updates for $\varepsilon = 1.0 \times 10^{-4}$:** With initial width $W_0 = 2.0 - 1.0 = 1.0$, requiring $(b_0 - a_0)/2^n \le 10^{-4}$ gives $2^n \ge 10^4$, so $n \ge \lceil \log_2(10^4) \rceil = \lceil 13.2877 \rceil = 14$ bracket halvings (final width $2^{-14} = 6.1035 \times 10^{-5}$).
2. **Fixed-point contraction analysis:** Compare $g_1(x) = 3 - x^3$ vs. $g_2(x) = (3 - x)^{1/3}$ near $r \approx 1.2134$:
   - $g_1'(r) = -3 r^2 \approx -4.417$ ($|g_1'(r)| > 1$), so $g_1$ diverges rapidly.
   - $g_2'(x) = -\frac{1}{3}(3 - x)^{-2/3}$; at $r \approx 1.2134$, $g_2'(r) \approx -0.2264$, so $|g_2'(r)| < 1$ and $g_2$ converges with oscillatory linear contraction factor $\approx 0.2264$.
3. **Aitken $\Delta^2$ step:** Starting from $x_0 = 1.2000$:
   - $x_1 = (3 - 1.2000)^{1/3} = 1.2164404$,
   - $x_2 = (3 - 1.2164404)^{1/3} = 1.2127229$.
   - $\Delta x_0 = +0.0164404$, $\Delta x_1 = -0.0037175$, $\Delta^2 x_0 = -0.0201579$.
   - $\hat{x}_0 = 1.2000 - \frac{(0.0164404)^2}{-0.0201579} = 1.2134085$, matching the true root $r \approx 1.2134117$ to $3.2 \times 10^{-6}$ in a single extrapolation.

## 5. Model Assumptions and Scope Boundaries

Bisection assumes scalar continuity and an opposite-sign bracket; even-multiplicity roots that merely touch zero without crossing cannot be bracketed by sign changes alone. Contraction theorems require verifying invariance $g([a, b]) \subseteq [a, b]$ in addition to $|g'(x)| \le L < 1$. Aitken extrapolation must guard against tiny denominators $\Delta^2 x_k \approx 0$ caused by roundoff stagnation. All examples are pedagogical mathematical exercises without hardware or regulatory scope.
