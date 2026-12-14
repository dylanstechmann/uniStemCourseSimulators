# Root Finding II: Newton-Raphson, Secant Method, and Asymptotic Convergence Orders

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Derivation and Quadratic Convergence of Newton-Raphson

Given a smooth scalar function $f \in C^2$ with a simple root $r$ ($f(r) = 0$, $f'(r) \neq 0$), linearizing $f(x)$ around the current iterate $x_k$ via its tangent line $T_k(x) = f(x_k) + f'(x_k)(x - x_k)$ and setting $T_k(x_{k+1}) = 0$ defines the **Newton-Raphson update**:

$$x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}.$$

Expanding $0 = f(r)$ around $x_k$ with error $e_k = x_k - r$ yields $0 = f(x_k) - f'(x_k)\,e_k + \frac{1}{2} f''(\xi_k)\,e_k^2$. Dividing by $f'(x_k)$ and subtracting $r$ gives the asymptotic quadratic error law:

$$e_{k+1} = x_{k+1} - r = \frac{f''(\xi_k)}{2\,f'(x_k)}\,e_k^2 \;\longrightarrow\; C_{\text{N}}\,e_k^2, \qquad C_{\text{N}} = \frac{f''(r)}{2\,f'(r)}.$$

Each Newton iteration near a simple root approximately doubles the number of correct significant digits once $|C_{\text{N}}\,e_k| < 1$. However, Newton's method is only locally convergent: starting near an inflection point, local extremum ($f'(x_k) \approx 0$), or non-monotone plateau can send $x_{k+1}$ outside the basin of attraction or into periodic cycles.

## 2. Secant Method and Superlinear Convergence Order $\varphi$

When analytic derivatives $f'(x)$ are unavailable or expensive, replacing $f'(x_k)$ with the backward finite-difference slope across $(x_{k-1}, x_k)$ yields the **secant method**:

$$x_{k+1} = x_k - f(x_k)\,\frac{x_k - x_{k-1}}{f(x_k) - f(x_{k-1})}.$$

Unlike Newton's method, the secant update requires only one new function evaluation per step. Its asymptotic error satisfies:

$$e_{k+1} \approx \frac{f''(r)}{2\,f'(r)}\,e_k\,e_{k-1}.$$

Assuming $|e_{k+1}| \sim A\,|e_k|^q$ gives $q^2 - q - 1 = 0$, whose positive root is the golden ratio:

$$q = \varphi = \frac{1 + \sqrt{5}}{2} \approx 1.6180339887.$$

Comparing efficiency per function evaluation via Ostrowski's efficiency index $q^{1/w}$ ($w$ evaluations per step): Newton uses $w = 2$ ($f$ and $f'$) giving $2^{1/2} \approx 1.414$, whereas secant uses $w = 1$ giving $1.618^1 \approx 1.618$, often outperforming Newton in total function calls when $f'$ costs as much as $f$.

## 3. Multiple Roots, Modified Newton, and Safeguarded Hybrids

If $r$ has multiplicity $m \ge 2$, then $f'(r) = 0$ and standard Newton degrades to **linear** convergence with asymptotic factor:

$$\lim_{k \to \infty} \frac{e_{k+1}}{e_k} = 1 - \frac{1}{m} = \frac{m - 1}{m}.$$

For example, $m = 2$ slows standard Newton to halving the error per step ($0.5$). Two remedies restore quadratic convergence:
- **Known multiplicity $m$:** Scale the step as $x_{k+1} = x_k - m\,\frac{f(x_k)}{f'(x_k)}$.
- **Unknown multiplicity (Schroder/Halley transformation):** Apply standard Newton to $u(x) = f(x) / f'(x)$, which transforms every root of $f$ of any multiplicity $m \ge 1$ into a *simple* root of $u$:
  $$x_{k+1} = x_k - \frac{u(x_k)}{u'(x_k)} = x_k - \frac{f(x_k)\,f'(x_k)}{[f'(x_k)]^2 - f(x_k)\,f''(x_k)}.$$

In production numerical libraries, safeguarded hybrid solvers (such as Brent's method or bracketed Newton) retain an active sign-changing bracket $[a_k, b_k]$, attempt a fast secant/inverse-quadratic/Newton step inside $(a_k, b_k)$, and fall back to bisection whenever a step leaves the bracket or fails to shrink the interval sufficiently.

## 4. Worked Example: Newton Error Law, Secant Step, and Multiplicity Slowdown

Consider $f(x) = x^2 - 5 = 0$ (simple root $r = \sqrt{5} \approx 2.23606798$):

1. **Newton step and asymptotic constant:** Starting at $x_0 = 2.0$:
   $$x_1 = 2.0 - \frac{4 - 5}{4} = 2.25, \qquad x_2 = 2.25 - \frac{5.0625 - 5}{4.5} = 2.2361111.$$
   Here $f'(r) = 2\sqrt{5}$ and $f''(r) = 2$, so $C_{\text{N}} = \frac{2}{4\sqrt{5}} = \frac{1}{2\sqrt{5}} \approx 0.223607$. From $e_1 = 2.25 - \sqrt{5} = +0.013932$, the asymptotic prediction gives $e_2 \approx 0.223607 \times (0.013932)^2 = 4.340 \times 10^{-5}$, closely matching the actual error $2.2361111 - 2.2360680 = 4.31 \times 10^{-5}$.
2. **Secant step:** With $x_0 = 2.0$ ($f(2.0) = -1.0$) and $x_1 = 2.5$ ($f(2.5) = 1.25$):
   $$x_2 = 2.5 - 1.25\,\frac{2.5 - 2.0}{1.25 - (-1.0)} = 2.5 - \frac{0.625}{2.25} = 2.222222.$$
3. **Multiple-root degradation:** For $h(x) = (x - 3)^4$, $m = 4$, so unmodified Newton yields asymptotic contraction ratio $\frac{4 - 1}{4} = 0.75$ per step, whereas modified Newton $x_{k+1} = x_k - 4\,h(x_k)/h'(x_k)$ reaches $r = 3$ in a single step.

## 5. Model Assumptions and Scope Boundaries

Local convergence proofs require $f \in C^2$ in a neighborhood of $r$ and $f'(r) \neq 0$ (for quadratic order). Floating-point roundoff prevents driving $|f(x_k)|$ strictly to zero once $|f(x_k)| \sim |x_k f'(x_k)| u$; stopping criteria should combine bracket width $|b_k - a_k| \le \tau_x + \tau_r |x_k|$ and residual checks. All exercises are synthetic numerical illustrations with no operational or safety claims.
