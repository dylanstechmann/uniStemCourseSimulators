# Root Finding II: Newton-Raphson, Secant Method, and Asymptotic Convergence Orders

**Course:** Numerical Methods for Scientific Computing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Tangent Linearization and Newton-Raphson Iteration

Given a smooth scalar function $f \in C^2$ with a simple root $r$ ($f(r) = 0$, $f'(r) \neq 0$), linearizing $f(x)$ around the current iterate $x_k$ via its tangent line $T_k(x) = f(x_k) + f'(x_k)(x - x_k)$ and setting $T_k(x_{k+1}) = 0$ defines the **Newton-Raphson update**:

$$x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}.$$

Near any simple root, each Newton iteration approximately doubles the number of correct significant digits once $|C_{\mathrm{N}}\,e_k| < 1$, where $C_{\mathrm{N}} = \frac{f''(r)}{2\,f'(r)}$ is the asymptotic error constant. However, Newton's method is only locally convergent: starting near an inflection point, local extremum ($f'(x_k) \approx 0$), or non-monotone plateau can send $x_{k+1}$ outside the basin of attraction or into periodic cycles.

## 2. Secant Method and Ostrowski Efficiency

When analytic derivatives $f'(x)$ are unavailable or expensive, replacing $f'(x_k)$ with the backward finite-difference slope across $(x_{k-1}, x_k)$ yields the **secant method**:

$$x_{k+1} = x_k - f(x_k)\,\frac{x_k - x_{k-1}}{f(x_k) - f(x_{k-1})}.$$

Unlike Newton's method, the secant update requires only one new function evaluation per step ($w = 1$). Its superlinear convergence order equals the golden ratio $p = \varphi = \frac{1 + \sqrt{5}}{2} \approx 1.618034$. Comparing computational efficiency via **Ostrowski's efficiency index** $p^{1/w}$ ($w$ equivalent function evaluations per iteration): Newton uses $w = 2$ ($f$ and $f'$) giving $2^{1/2} \approx 1.414$, whereas secant uses $w = 1$ giving $1.618^1 \approx 1.618$, frequently outperforming Newton in total function calls whenever evaluating $f'$ costs at least as much as evaluating $f$.

## 3. Multiple Roots, Modified Newton, and Safeguarded Hybrids

If $r$ has multiplicity $m \ge 2$, then $f'(r) = 0$ and standard Newton degrades to **linear** convergence with asymptotic factor $(m - 1)/m$. For example, $m = 2$ slows standard Newton to halving the error per step ($0.5$). Two remedies restore quadratic convergence:
- **Known multiplicity $m$:** Scale the step as $x_{k+1} = x_k - m\,\frac{f(x_k)}{f'(x_k)}$.
- **Unknown multiplicity (Schröder transformation):** Apply standard Newton to $u(x) = f(x) / f'(x)$, which transforms every root of $f$ of any multiplicity $m \ge 1$ into a *simple* root of $u$:
  $$x_{k+1} = x_k - \frac{u(x_k)}{u'(x_k)} = x_k - \frac{f(x_k)\,f'(x_k)}{\big(f'(x_k)\big)^2 - f(x_k)\,f''(x_k)}.$$

In production scientific libraries, safeguarded hybrid solvers (such as Brent's method or bracketed Newton) retain an active sign-changing bracket $[a_k, b_k]$, attempt a fast secant, inverse-quadratic, or Newton step inside $(a_k, b_k)$, and fall back to bisection whenever a trial step exits the bracket or fails to shrink the interval sufficiently.

## 4. First-Principles Derivation

### A. Taylor-Series Proof of Newton-Raphson Quadratic Convergence

Let $f \in C^2$ on a closed neighborhood $I = [r - \delta, r + \delta]$ around a simple root $r$ with $f'(x) \neq 0$ on $I$. Define the error $e_k = x_k - r$ so $r = x_k - e_k$. Expanding $0 = f(r) = f(x_k - e_k)$ about $x_k$ with Lagrange remainder gives

$$0 = f(r) = f(x_k) - f'(x_k)\,e_k + \frac{1}{2} f''(\xi_k)\,e_k^2,$$

for some $\xi_k$ strictly between $r$ and $x_k$. Dividing through by $f'(x_k) \neq 0$ yields

$$\frac{f(x_k)}{f'(x_k)} - e_k = -\frac{f''(\xi_k)}{2\,f'(x_k)}\,e_k^2.$$

Substituting the Newton recurrence $e_{k+1} = x_{k+1} - r = e_k - \frac{f(x_k)}{f'(x_k)}$ reverses the sign and produces the exact error identity:

$$e_{k+1} = \frac{f''(\xi_k)}{2\,f'(x_k)}\,e_k^2.$$

Let $M = \frac{\max_{x \in I} |f''(x)|}{2\,\min_{x \in I} |f'(x)|}$. Choosing $\delta > 0$ small enough that $M\delta < 1$, any starting point $x_0 \in I$ satisfies $|e_1| \le M e_0^2 \le (M\delta)|e_0| < \delta$, so $x_1 \in I$ and induction yields $|e_k| \le M^{-1}(M|e_0|)^{2^k} \to 0$. As $x_k \to r$, $\xi_k \to r$ as well, proving the asymptotic quadratic convergence law:

$$\lim_{k \to \infty} \frac{e_{k+1}}{e_k^2} = \frac{f''(r)}{2\,f'(r)} \equiv C_{\mathrm{N}}.$$

Notice also the geometric interpretation as a fixed-point map $g(x) = x - f(x)/f'(x)$: differentiating gives $g'(x) = f(x) f''(x) / [f'(x)]^2$, so $g'(r) = 0$ and $g''(r) = f''(r)/f'(r) = 2 C_{\mathrm{N}}$.

### B. Multiple-Root Degradation to Linear Rate $(m - 1)/m$ and Restoration

Suppose $r$ is a root of integer multiplicity $m \ge 2$, meaning $f(x) = (x - r)^m q(x)$ with $q \in C^2$ and $q(r) \neq 0$. Differentiating via the product rule yields

$$f'(x) = m(x - r)^{m - 1} q(x) + (x - r)^m q'(x) = (x - r)^{m - 1}\big(m\,q(x) + (x - r) q'(x)\big).$$

Forming the Newton ratio cancels $(x - r)^{m-1}$ cleanly:

$$\frac{f(x)}{f'(x)} = \frac{(x - r)\,q(x)}{m\,q(x) + (x - r)\,q'(x)} = \frac{e}{m}\left(1 + \frac{q'(r)}{m\,q(r)}\,e + O(e^2)\right)^{-1} = \frac{e}{m} - \frac{q'(r)}{m^2 q(r)}\,e^2 + O(e^3),$$

where $e = x - r$. Subtracting this step from $e_k$ yields the exact multiple-root Newton error expansion:

$$e_{k+1} = e_k - \frac{f(x_k)}{f'(x_k)} = \left(1 - \frac{1}{m}\right) e_k + \frac{q'(r)}{m^2 q(r)}\,e_k^2 + O(e_k^3).$$

Taking $k \to \infty$ proves that unmodified Newton collapses from quadratic ($p = 2$) to **linear** convergence ($p = 1$) with asymptotic contraction factor

$$\lim_{k \to \infty} \frac{e_{k+1}}{e_k} = \frac{m - 1}{m}.$$

Multiplying the Newton step by $m$ gives $e_{k+1} = e_k - m\frac{f(x_k)}{f'(x_k)} = \frac{q'(r)}{m\,q(r)}\,e_k^2 + O(e_k^3)$, annihilating the linear term and restoring exact quadratic convergence! Equivalently, $u(x) = f(x)/f'(x) = (x - r)\,\frac{q(x)}{m q(x) + (x - r)q'(x)}$ has $u(r) = 0$ and $u'(r) = 1/m \neq 0$, proving that Schröder's map reduces every multiple root to a simple root without requiring prior knowledge of $m$.

### C. Secant-Method Golden-Ratio Order $p = (1 + \sqrt{5})/2$

For a simple root $r$ with $f \in C^2$, write the secant update in error coordinates $e_k = x_k - r$:

$$e_{k+1} = e_k - f(x_k)\,\frac{e_k - e_{k-1}}{f(x_k) - f(x_{k-1})} = \frac{e_{k-1} f(x_k) - e_k f(x_{k-1})}{f(x_k) - f(x_{k-1})}.$$

Factoring out $e_k e_{k-1}$ and expanding $f(r + e) = f'(r)\,e + \frac{1}{2} f''(r)\,e^2 + O(e^3)$ gives

$$\frac{f(x_k)}{e_k} - \frac{f(x_{k-1})}{e_{k-1}} = \frac{1}{2} f''(r)(e_k - e_{k-1}) + O(e_k^2 + e_{k-1}^2),$$

while the denominator satisfies $\frac{f(x_k) - f(x_{k-1})}{e_k - e_{k-1}} = f'(r) + O(|e_k| + |e_{k-1}|)$. Dividing the two expressions yields the asymptotic two-step error recurrence:

$$e_{k+1} \approx \frac{f''(r)}{2\,f'(r)}\,e_k\,e_{k-1} = C_{\mathrm{N}}\,e_k\,e_{k-1}.$$

To extract the order of convergence $p$, insert the asymptotic ansatz $|e_{k+1}| \sim A\,|e_k|^p$ (so $|e_k| \sim A\,|e_{k-1}|^p$ and $|e_{k-1}| \sim A^{-1/p} |e_k|^{1/p}$) into $|e_{k+1}| \sim |C_{\mathrm{N}}|\,|e_k|\,|e_{k-1}|$:

$$A\,|e_k|^p \sim |C_{\mathrm{N}}|\,A^{-1/p}\,|e_k|^{1 + 1/p}.$$

Matching powers of $|e_k|$ forces the characteristic polynomial of the Fibonacci recurrence:

$$p = 1 + \frac{1}{p} \iff p^2 - p - 1 = 0 \implies p = \frac{1 + \sqrt{5}}{2} \approx 1.618034,$$

selecting the unique positive root $\varphi$, with asymptotic constant $A = |C_{\mathrm{N}}|^{1/\varphi} = |C_{\mathrm{N}}|^{\varphi - 1}$.

## 5. Quantitative Scaling & Regime Comparison

| Solver Algorithm | Convergence Order $p$ | Asymptotic Error Law | Evals/Step $w$ | Ostrowski Index $p^{1/w}$ | Global Guarantee |
| --- | --- | --- | --- | --- | --- |
| Bisection | $1$ (linear) | $|e_{k+1}| \le 0.5\,W_k$ | $1$ ($f$) | $1.000$ | Unconditional on sign bracket |
| Unmodified Newton (multiple $m \ge 2$) | $1$ (linear) | $e_{k+1} \approx \frac{m-1}{m} e_k$ | $2$ ($f, f'$) | $1.000$ | Local only; slows severely for large $m$ |
| Secant method (simple root) | $\varphi \approx 1.618$ | $|e_{k+1}| \approx |C_{\mathrm{N}}|\,|e_k e_{k-1}|$ | $1$ ($f$) | $1.618$ | Local only; derivative-free |
| Newton-Raphson (simple root) | $2$ (quadratic) | $e_{k+1} \approx C_{\mathrm{N}}\,e_k^2$ | $2$ ($f, f'$) | $1.414$ | Local only; needs $f'(r) \neq 0$ |
| Modified / Schröder Newton | $2$ (quadratic) | $e_{k+1} = O(e_k^2)$ | $2\text{–}3$ ($f, f', f''$) | $1.414\text{ / }1.260$ | Restores quadratic speed at multiple roots |
| Brent / bracketed Newton hybrid | $1.618\text{–}2.0$ | Superlinear/quadratic inside bracket | $1\text{–}2$ | $\approx 1.4\text{–}1.8$ | Unconditional fallback to bisection |

## 6. Worked Example: Newton Error Law, Secant Step, and Multiplicity Slowdown

Consider $f(x) = x^2 - 5 = 0$ (simple root $r = \sqrt{5} \approx 2.236068$):

1. **Newton step and asymptotic constant:** Starting at $x_0 = 2.0$:
   $$x_1 = 2.0 - \frac{4 - 5}{4} = 2.25, \qquad x_2 = 2.25 - \frac{5.0625 - 5}{4.5} = 2.236111.$$
   Here $f'(r) = 2\sqrt{5}$ and $f''(r) = 2$, so $C_{\mathrm{N}} = \frac{2}{4\sqrt{5}} = \frac{1}{2\sqrt{5}} \approx 0.223607$. From $e_1 = 2.25 - \sqrt{5} = +0.013932$, the asymptotic prediction gives $e_2 \approx 0.223607 \times (0.013932)^2 = 4.340 \times 10^{-5}$, closely matching the actual error $2.236111 - 2.236068 = 4.31 \times 10^{-5}$.
2. **Secant step:** With $x_0 = 2.0$ ($f(2.0) = -1.0$) and $x_1 = 2.5$ ($f(2.5) = 1.25$):
   $$x_2 = 2.5 - 1.25\,\frac{2.5 - 2.0}{1.25 - (-1.0)} = 2.5 - \frac{0.625}{2.25} = 2.222222.$$
3. **Multiple-root degradation:** For $h(x) = (x - 3)^4$, $m = 4$, so unmodified Newton yields asymptotic contraction ratio $\frac{4 - 1}{4} = 0.75$ per step, whereas modified Newton $x_{k+1} = x_k - 4\,h(x_k)/h'(x_k)$ reaches $r = 3$ in a single step.

## 7. Model Breakdown & Floating-Point/Solver Confounders

1. **Near-zero derivative overshoots and cyclic attractors:** If $x_k$ lands near a stationary point ($f'(x_k) \approx 0$), pure Newton fires an enormous step that escapes the basin of attraction; on functions like $f(x) = x^3 - 2x + 2$, starting at $x_0 = 0$ traps Newton in an infinite $0 \leftrightarrow 1$ 2-cycle.
2. **Secant slope cancellation near convergence:** As $x_k \to x_{k-1}$, both $f(x_k) - f(x_{k-1})$ and $x_k - x_{k-1}$ suffer severe subtractive cancellation, corrupting the secant slope before machine precision is reached unless the solver halts on bracket width $|x_k - x_{k-1}| \le \tau_x + \tau_r |x_k|$.
3. **Roundoff noise masking $f(x)$ near multiple roots:** Even with Schröder's transformation $u = f/f'$, evaluating $f(x_k)$ and $f'(x_k)$ near a triple root in `binary64` loses digits so rapidly that $|f(x_k)|$ fluctuates randomly around $O(u)$ across an interval of width $\sim u^{1/m}$, preventing further refinement.
4. **Finite-difference Jacobian mismatch:** Replacing analytic $f'(x)$ with an uncalibrated fixed-step finite difference $(f(x+h) - f(x))/h$ reverts Newton to linear convergence once $|e_k| \lesssim h$.

All root-finding examples here are synthetic numerical illustrations carrying no DO-178C software-qualification, FDA medical-algorithm, or operational safety claims.
