# Root Finding I: Bisection Bracketing, Fixed-Point Contraction, and Acceleration

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Bisection Bracketing and Exact Iteration Guarantees

Let $f: [a_0, b_0] \to \mathbb{R}$ be continuous on a closed interval satisfying the opposite-sign bracketing condition $f(a_0)\,f(b_0) < 0$. By the Intermediate Value Theorem, at least one root $r \in (a_0, b_0)$ exists. At step $k \ge 0$, the bisection method evaluates the midpoint $m_k = a_k + \frac{1}{2}(b_k - a_k)$ (written in incremental form to prevent midpoint overflow and guarantee $m_k \in [a_k, b_k]$ in floating-point arithmetic) and replaces whichever endpoint shares the sign of $f(m_k)$.

After $k$ bracket halvings, the interval width shrinks deterministically by $2^{-k}$:

$$b_k - a_k = \frac{b_0 - a_0}{2^k}.$$

Taking the midpoint $m_k = \frac{1}{2}(a_k + b_k)$ of the $k$-th bracket yields $|r - m_k| \le \frac{b_0 - a_0}{2^{k+1}}$, while requiring the bracket width itself to satisfy $b_k - a_k \le \tau$ demands $k \ge \lceil \log_2((b_0 - a_0)/\tau) \rceil$ halvings. Bisection converges unconditionally for every continuous sign-changing bracket, gains roughly one decimal digit every $\log_2(10) \approx 3.322$ iterations, and never diverges—at the cost of slow linear rate $\frac{1}{2}$.

## 2. Fixed-Point Iteration and the Banach Contraction Theorem

Rewriting $f(x) = 0$ as $x = g(x)$ turns root finding into seeking a fixed point $r = g(r)$ via the recurrence $x_{k+1} = g(x_k)$. Suppose $g$ maps a closed interval $[a, b]$ into itself ($g([a, b]) \subseteq [a, b]$) and satisfies a Lipschitz contraction bound with constant $L \in [0, 1)$:

$$|g(x) - g(y)| \le L\,|x - y| \qquad \forall\,x, y \in [a, b].$$

Then $g$ possesses a unique fixed point $r \in [a, b]$, and iterates from any $x_0 \in [a, b]$ converge linearly with a priori and a posteriori error bounds:

$$|x_k - r| \le \frac{L^k}{1 - L}\,|x_1 - x_0|, \qquad |x_k - r| \le \frac{L}{1 - L}\,|x_k - x_{k-1}|.$$

Locally near a smooth fixed point $r$, if $g \in C^1$, the asymptotic error ratio satisfies $e_{k+1} / e_k \to g'(r)$. Consequently:
- $|g'(r)| < 1$: locally convergent (monotone if $0 < g'(r) < 1$, oscillatory if $-1 < g'(r) < 0$).
- $|g'(r)| > 1$: locally divergent even if $x_0$ starts arbitrarily close to $r$.
- $g'(r) = 0$: at least quadratic convergence when $g''(r)$ exists.

## 3. Root Conditioning and Aitken $\Delta^2$ Acceleration

A simple root ($f'(r) \neq 0$) perturbed by residual $\delta$ satisfies $f(r + \Delta r) \approx f'(r)\,\Delta r = \delta$, giving root sensitivity $|\Delta r| \approx |\delta| / |f'(r)|$. For a root of multiplicity $m$ where $f(r) = f'(r) = \dots = f^{(m-1)}(r) = 0$ and $f^{(m)}(r) \neq 0$, Taylor expansion yields:

$$|\Delta r| \approx \left(\frac{m!\,|\delta|}{|f^{(m)}(r)|}\right)^{1/m}.$$

If $m = 3$ and residual noise is $\delta \sim 10^{-15}$, the root itself is identifiable only to $(6 \times 10^{-15})^{1/3} \approx 1.8 \times 10^{-5}$—losing two-thirds of the decimal digits regardless of solver sophistication.

When a linearly convergent fixed-point sequence satisfies $x_{k+1} - r \approx \lambda(x_k - r)$ with $\lambda = g'(r) \neq 1$, eliminating the unknown $r$ across three consecutive terms $(x_k, x_{k+1}, x_{k+2})$ produces **Aitken's $\Delta^2$ extrapolation**:

$$\hat{x}_k = x_k - \frac{(\Delta x_k)^2}{\Delta^2 x_k} = x_k - \frac{(x_{k+1} - x_k)^2}{x_{k+2} - 2x_{k+1} + x_k}.$$

Iteratively restarting the fixed-point map from $\hat{x}_k$ defines **Steffensen's method**, which achieves quadratic convergence without evaluating analytic derivatives $f'(x)$.

## 4. First-Principles Derivation

### A. Exact Worst-Case Bisection Step Count Proof

Construct the nested intervals $[a_0, b_0] \supset [a_1, b_1] \supset \dots \supset [a_k, b_k]$ inductively. For $k = 0$, the width is $W_0 = b_0 - a_0 = (b_0 - a_0)/2^0$ and $f(a_0)f(b_0) < 0$. Suppose at step $j$ that $W_j = b_j - a_j = (b_0 - a_0)/2^j$ and $f(a_j)f(b_j) < 0$. Evaluating $m_j = \frac{1}{2}(a_j + b_j)$ splits $[a_j, b_j]$ into two subintervals of equal width $W_j / 2$. If $f(m_j) = 0$, the exact root is found; otherwise $f(m_j)$ has opposite sign to either $f(a_j)$ or $f(b_j)$, preserving the bracketing invariant on the chosen half with width

$$W_{j+1} = b_{j+1} - a_{j+1} = \frac{W_j}{2} = \frac{b_0 - a_0}{2^{j+1}}.$$

Because $r \in [a_k, b_k]$, the worst-case distance from any point in $[a_k, b_k]$ to $r$ is bounded by $W_k$ (and from the midpoint $m_k$ by $W_k / 2$). Requiring guaranteed bracket width $W_k \le \tau$ is algebraically equivalent to

$$\frac{b_0 - a_0}{2^k} \le \tau \iff 2^k \ge \frac{b_0 - a_0}{\tau} \iff k \ge \log_2\!\left(\frac{b_0 - a_0}{\tau}\right).$$

Since $k$ must be a non-negative integer, the exact minimum worst-case step count is

$$k_{\min} = \left\lceil \log_2\!\left(\frac{b_0 - a_0}{\tau}\right) \right\rceil.$$

Similarly, guaranteeing midpoint error $|m_k - r| \le \tau$ requires $k \ge \lceil \log_2((b_0 - a_0)/(2\tau)) \rceil = \lceil \log_2((b_0 - a_0)/\tau) \rceil - 1$ halvings. Because the convergence rate depends solely on interval halving and never on $|f'(r)|$, bisection is immune to small slopes or high curvature once a sign change is isolated.

### B. Banach Contraction Mapping Theorem and Linear Rate $|g'(r)| < 1$

Assume $g: [a, b] \to [a, b]$ satisfies $|g(x) - g(y)| \le L|x - y|$ with $0 \le L < 1$. Starting from any $x_0 \in [a, b]$, invariance ensures $x_k = g(x_{k-1}) \in [a, b]$ for all $k \ge 1$. Applying the Lipschitz inequality inductively yields

$$|x_{k+1} - x_k| = |g(x_k) - g(x_{k-1})| \le L|x_k - x_{k-1}| \le \dots \le L^k |x_1 - x_0|.$$

For any integers $m > k \ge 0$, the triangle inequality and geometric series sum bound the separation between iterates:

$$|x_m - x_k| \le \sum_{j=k}^{m-1} |x_{j+1} - x_j| \le |x_1 - x_0| \sum_{j=k}^{m-1} L^j = |x_1 - x_0|\,\frac{L^k - L^m}{1 - L} \le \frac{L^k}{1 - L}|x_1 - x_0|.$$

Because $L < 1$, $L^k \to 0$ as $k \to \infty$, proving that $\{x_k\}$ is a **Cauchy sequence** in the complete metric space $[a, b]$ and therefore converges to a limit $r \in [a, b]$. By continuity of $g$ (implied by Lipschitz continuity), $r = \lim_{k\to\infty} x_{k+1} = \lim_{k\to\infty} g(x_k) = g(r)$. To prove uniqueness, suppose $r_1 = g(r_1)$ and $r_2 = g(r_2)$; then $|r_1 - r_2| = |g(r_1) - g(r_2)| \le L|r_1 - r_2|$, which implies $(1 - L)|r_1 - r_2| \le 0$ and thus $r_1 = r_2$. Letting $m \to \infty$ in the Cauchy bound directly yields the a priori error estimate $|x_k - r| \le \frac{L^k}{1 - L}|x_1 - x_0|$, while starting the index at $k - 1$ yields the a posteriori bound $|x_k - r| \le \frac{L}{1 - L}|x_k - x_{k-1}|$.

For $g \in C^1$ near a fixed point $r$, the Mean Value Theorem gives $e_{k+1} = x_{k+1} - r = g(x_k) - g(r) = g'(\xi_k)\,e_k$ for $\xi_k$ between $x_k$ and $r$. Whenever $|g'(r)| < 1$, continuity of $g'$ guarantees a closed neighborhood $[r - \delta, r + \delta]$ on which $\max |g'(x)| = L < 1$, ensuring both self-mapping ($|g(x) - r| \le L|x - r| < \delta$) and contraction. Taking $k \to \infty$ gives $\lim_{k\to\infty} e_{k+1}/e_k = g'(r)$, establishing exact linear asymptotic convergence rate $|g'(r)|$.

### C. Aitken $\Delta^2$ Extrapolation and Steffensen Quadratic Convergence

Suppose a linearly convergent sequence obeys $e_{k+1} = \lambda e_k + O(e_k^2)$ with $\lambda = g'(r) \in (-1, 1) \setminus \{0\}$. Ignoring the higher-order remainder momentarily gives the exact geometric ratios

$$\frac{x_{k+2} - r}{x_{k+1} - r} = \frac{x_{k+1} - r}{x_k - r} = \lambda \implies (x_{k+2} - r)(x_k - r) = (x_{k+1} - r)^2.$$

Expanding both sides cancels the $r^2$ term cleanly:

$$x_{k+2} x_k - r(x_{k+2} + x_k) = x_{k+1}^2 - 2 r x_{k+1} \implies r(x_{k+2} - 2x_{k+1} + x_k) = x_{k+2} x_k - x_{k+1}^2.$$

Solving for $r$ and rewriting in forward-difference form ($\Delta x_k = x_{k+1} - x_k$, $\Delta^2 x_k = x_{k+2} - 2x_{k+1} + x_k$) avoids catastrophic cancellation between $x_{k+2} x_k$ and $x_{k+1}^2$:

$$\hat{x}_k = \frac{x_{k+2} x_k - x_{k+1}^2}{x_{k+2} - 2x_{k+1} + x_k} = x_k - \frac{(x_{k+1} - x_k)^2}{x_{k+2} - 2x_{k+1} + x_k}.$$

Defining **Steffensen's iteration** $x_{n+1} = \Phi(x_n)$ by setting $y_0 = x_n$, $y_1 = g(y_0)$, $y_2 = g(y_1)$, and $\Phi(x_n) = y_0 - \frac{(y_1 - y_0)^2}{y_2 - 2y_1 + y_0}$, let $e = x_n - r$ and expand $g(r + e) = r + \lambda e + c e^2 + O(e^3)$ with $\lambda = g'(r) \neq 1$ and $c = \frac{1}{2}g''(r)$. Then $y_1 - y_0 = (\lambda - 1)e + c e^2 + O(e^3)$ and $y_2 - r = \lambda^2 e + c\lambda(1 + \lambda) e^2 + O(e^3)$, so $y_2 - 2y_1 + y_0 = (\lambda - 1)^2 e + c(\lambda^2 + \lambda - 2)e^2 + O(e^3)$. Substituting into $\Phi(r + e) - r$ cancels the $O(e)$ term identically, leaving

$$\Phi(r + e) - r = \frac{c\lambda}{\lambda - 1}\,e^2 + O(e^3),$$

proving **quadratic convergence** using only two evaluations of $g$ per step and zero derivatives.

## 5. Quantitative Scaling & Regime Comparison

| Method / Regime | Convergence Criterion | Asymptotic Error Law | Function Calls per Decade of Accuracy |
| --- | --- | --- | --- |
| Bisection bracketing | $f \in C[a_0, b_0]$, $f(a_0)f(b_0) < 0$ | $|e_k| \le W_0 / 2^{k+1}$ (linear, rate $0.5$) | $\log_2(10) \approx 3.32$ calls (constant) |
| Fixed-point contraction | $g([a,b]) \subseteq [a,b]$, $|g'(r)| = L < 1$ | $|e_{k+1}| \approx L |e_k|$ (linear) | $1 / \log_{10}(1/L)$ calls (diverges as $L \to 1^-$) |
| Aitken $\Delta^2$ post-processing | Linear sequence with $\lambda \neq 0, 1$ | $|\hat{x}_k - r| / |x_k - r| \to 0$ (superlinear) | Same evaluations as base sequence |
| Steffensen acceleration | Smooth $g$ with $g'(r) \neq 1$ | $|e_{k+1}| \approx \left|\frac{g''(r)g'(r)}{2(g'(r)-1)}\right| e_k^2$ (quadratic) | Halves work every digit doubling ($2$ evals/step) |
| Multiple-root residual floor | Multiplicity $m \ge 2$, noise $|\delta|$ | $|\Delta r| \approx (m! |\delta| / |f^{(m)}(r)|)^{1/m}$ | Hard accuracy ceiling: only $\approx 16/m$ digits in `binary64` |

## 6. Worked Example: Bisection Count, Fixed-Point Contraction, and Aitken Extrapolation

Consider solving $f(x) = x^3 + x - 3 = 0$ on $[a_0, b_0] = [1.0, 2.0]$:

1. **Bisection bracket updates for $\tau = 1.0 \times 10^{-4}$:** With initial width $W_0 = 2.0 - 1.0 = 1.0$, requiring $(b_0 - a_0)/2^k \le 10^{-4}$ gives $2^k \ge 10^4$, so $k \ge \lceil \log_2(10^4) \rceil = \lceil 13.2877 \rceil = 14$ bracket halvings (final width $2^{-14} = 6.1035 \times 10^{-5}$).
2. **Fixed-point contraction analysis:** Compare $g_1(x) = 3 - x^3$ vs. $g_2(x) = (3 - x)^{1/3}$ near $r \approx 1.2134$:
   - $g_1'(r) = -3 r^2 \approx -4.417$ ($|g_1'(r)| > 1$), so $g_1$ diverges rapidly.
   - $g_2'(x) = -\frac{1}{3}(3 - x)^{-2/3}$; at $r \approx 1.2134$, $g_2'(r) \approx -0.2264$, so $|g_2'(r)| < 1$ and $g_2$ converges with oscillatory linear contraction factor $\approx 0.2264$.
3. **Aitken $\Delta^2$ step:** Starting from $x_0 = 1.2000$:
   - $x_1 = (3 - 1.2000)^{1/3} = 1.2164404$,
   - $x_2 = (3 - 1.2164404)^{1/3} = 1.2127229$,
   - $\Delta x_0 = +0.0164404$, $\Delta x_1 = -0.0037175$, $\Delta^2 x_0 = -0.0201579$,
   - $\hat{x}_0 = 1.2000 - \frac{(0.0164404)^2}{-0.0201579} = 1.2134085$, matching the true root $r \approx 1.2134117$ to $3.2 \times 10^{-6}$ in a single extrapolation.

## 7. Model Breakdown & Floating-Point/Solver Confounders

1. **Even-multiplicity roots invisible to sign bracketing:** Roots such as $f(x) = (x - 2)^2$ touch zero without changing sign, so bisection cannot initialize a bracket; moreover, tiny rounding noise $\pm 10^{-16}$ around $r = 2$ spawns spurious zero-crossings across a plateau of width $\sim 10^{-8}$.
2. **Premature termination when $L \approx 1$:** Checking only $|x_k - x_{k-1}| \le \tau$ fails dangerously when $L = 0.99$, because the Banach a posteriori factor $\frac{L}{1 - L} = 99$ allows the true error $|x_k - r|$ to remain nearly $100\times$ larger than the last step increment.
3. **Aitken/Steffensen denominator cancellation near convergence:** Once $|x_{k+1} - x_k| \sim \sqrt{u}|x_k|$, computing $\Delta^2 x_k = x_{k+2} - 2x_{k+1} + x_k$ loses most significant bits and can divide by zero or jump off the root unless safeguarded with a bracket and denominator tolerance.
4. **Overflowing naive midpoints and sign products:** Writing $(a_k + b_k)/2$ overflows for large endpoints, while testing $f(a_k)f(b_k) < 0$ can underflow to $0.0$ when both function values are smaller than $10^{-155}$; robust implementations compare `sign(f(a_k)) != sign(f(m_k))` directly.

All bracketing and fixed-point illustrations here are synthetic educational models carrying no DO-178C software-qualification, FDA medical-algorithm, or operational safety claims.
