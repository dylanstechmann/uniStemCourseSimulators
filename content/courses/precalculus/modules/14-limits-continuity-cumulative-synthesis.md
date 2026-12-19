# Cumulative Quantitative Synthesis: Secant Difference Quotients, Algebraic Limits, and Continuity Foundations

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Finite Limits via Algebraic Cancellation and Rationalization

A function $f(x)$ approaches finite limit $L$ as $x \to a$ ($\lim_{x \to a} f(x) = L$) when $f(x)$ stays arbitrarily close to $L$ for all $x \neq a$ sufficiently close to $a$. Direct substitution succeeds whenever $f$ is continuous at $a$. When direct substitution produces the indeterminate $0/0$ ratio, algebraic simplification—before evaluating $x = a$—resolves the limit cleanly:
- **Rational factoring:** $\lim_{x \to a} \frac{(x - a)P(x)}{(x - a)Q(x)} = \frac{P(a)}{Q(a)}$ whenever $Q(a) \neq 0$.
- **Radical conjugation:** Multiply numerator and denominator by $\sqrt{u(x)} + \sqrt{u(a)}$ so $(\sqrt{u(x)} - \sqrt{u(a)})(\sqrt{u(x)} + \sqrt{u(a)}) = u(x) - u(a)$, canceling $(x - a)$ algebraically.
- **One-sided limits:** $\lim_{x \to a} f(x) = L$ exists if and only if $\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = L$.

## 2. Limits at Infinity, Continuity, and the Intermediate Value Theorem

For rational expressions $\frac{N(x)}{D(x)}$, dividing every term by the highest power of $x$ in $D(x)$ evaluates $\lim_{x \to \pm\infty}$ directly from leading coefficients. A function $f$ is **continuous at $a$** if three conditions hold: $f(a)$ is defined, $\lim_{x \to a} f(x)$ exists, and $\lim_{x \to a} f(x) = f(a)$. Discontinuities classify cleanly as **removable** (limit exists, value differs or is undefined), **jump** (finite left and right limits differ), or **infinite** (unbounded divergence).

If $f$ is continuous on closed interval $[a, b]$ and $k$ lies strictly between $f(a)$ and $f(b)$, the **Intermediate Value Theorem (IVT)** guarantees at least one $c \in (a, b)$ satisfying $f(c) = k$—establishing root existence whenever $f(a)$ and $f(b)$ carry opposite signs.

## 3. Worked Example: Radical Limit, Limit at Infinity, and Continuity Matching

Evaluate $\lim_{x \to 5} \frac{\sqrt{x + 4} - 3}{x - 5}$, $\lim_{x \to \infty} \frac{8x^3 - 3x + 1}{4x^3 + 5x^2 - 2}$, and continuity of $g(x) = \frac{x^2 - 16}{x - 4}$ ($x < 4$), $g(x) = 2x - c$ ($x \ge 4$).

1. **Radical conjugation:** Multiply by $\frac{\sqrt{x + 4} + 3}{\sqrt{x + 4} + 3}$ to obtain $\frac{(x + 4) - 9}{(x - 5)(\sqrt{x + 4} + 3)} = \frac{1}{\sqrt{x + 4} + 3}$ for $x \neq 5$. Evaluating at $x = 5$ gives $\frac{1}{3 + 3} = \frac{1}{6}$.
2. **Limit at infinity:** Dividing numerator and denominator by $x^3$ yields $\frac{8 - 0 + 0}{4 + 0 - 0} = 2.0$.
3. **Piecewise continuity:** Left limit at $x = 4$ is $\lim_{x \to 4^-}(x + 4) = 8$. Setting $g(4) = 8 - c = 8$ gives $c = 0$.

## 4. Model Assumptions and Scope Boundaries

Algebraic limit laws here handle precalculus indeterminate forms ($0/0$ rational/radical and $\infty/\infty$ polynomial ratios) and IVT existence checks. Formal $\varepsilon$–$\delta$ proofs, derivative limits, L'Hôpital's rule, and Taylor approximations are deferred to `calculus-1` and `calculus-2`.
