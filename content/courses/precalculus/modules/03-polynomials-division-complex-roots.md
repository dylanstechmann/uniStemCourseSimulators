# Quadratic Optimization, Polynomial Division, Remainder/Factor Theorems, and Complex Roots

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Completing the Square and Quadratic Extrema

Any quadratic function $q(t) = a t^2 + b t + c$ ($a \neq 0$) can be rewritten in vertex form by completing the square:

$$q(t) = a\left(t + \frac{b}{2a}\right)^2 + \left(c - \frac{b^2}{4a}\right).$$

Because $\left(t + \frac{b}{2a}\right)^2 \ge 0$ for all $t \in \mathbb{R}$, $q(t)$ attains its unique global maximum (when $a < 0$) or global minimum (when $a > 0$) at $t_v = -\frac{b}{2a}$ with extremal value $q(t_v) = c - \frac{b^2}{4a}$. The discriminant $\Delta = b^2 - 4ac$ determines whether $q(t) = 0$ has two distinct real roots ($\Delta > 0$), one repeated real root ($\Delta = 0$), or a complex-conjugate pair ($\Delta < 0$).

## 2. Polynomial Division, Remainder Theorem, and Rational Zeros

Given a polynomial $P(x)$ of degree $n \ge 1$ and a nonzero divisor $D(x)$, Euclidean polynomial division produces unique quotient $Q(x)$ and remainder $R(x)$ satisfying $P(x) = D(x)Q(x) + R(x)$ with $\deg(R) < \deg(D)$ or $R \equiv 0$. When dividing by a linear monic factor $(x - r)$, the remainder is a constant $R = P(r)$ (**Remainder Theorem**), and $(x - r)$ divides $P(x)$ evenly if and only if $P(r) = 0$ (**Factor Theorem**).

For polynomials with integer coefficients $P(x) = a_n x^n + \dots + a_0$ ($a_n, a_0 \neq 0$), the **Rational Zero Theorem** guarantees that every reduced rational root $p/q$ ($\gcd(p, q) = 1$) satisfies $p \mid a_0$ and $q \mid a_n$. Testing candidate rational roots via synthetic division systematically depresses degree $n$ polynomials until quadratic factors remain.

## 3. Fundamental Theorem of Algebra, Multiplicity, and Conjugate Pairs

Over $\mathbb{C}$, every degree-$n$ polynomial factors into $n$ linear factors counted with multiplicity: $P(x) = a_n \prod_{j=1}^k (x - r_j)^{m_j}$ with $\sum m_j = n$. When all coefficients of $P(x)$ are real, non-real roots necessarily appear in complex-conjugate pairs $a \pm bi$ ($b \neq 0$), each contributing an irreducible real quadratic factor $(x - a)^2 + b^2$. Consequently, every odd-degree real polynomial possesses at least one real root. Near a real zero $r_j$ of multiplicity $m_j$, the graph crosses the $x$-axis if $m_j$ is odd and touches the axis without crossing if $m_j$ is even. End behavior as $x \to \pm\infty$ is governed solely by the leading term $a_n x^n$.

## 4. Worked Example: Quadratic Peak, Remainder, and Cubic Factorization

Consider $q(t) = -2.5 t^2 + 15 t + 9$ and the cubic $P(x) = x^3 - 5x^2 + 11x - 15$.

1. **Quadratic maximum:** Here $a = -2.5, b = 15, c = 9$. The vertex occurs at $t_v = -\frac{15}{2(-2.5)} = 3.0$, giving maximum height $q(3) = -2.5(9) + 45 + 9 = 31.5$.
2. **Remainder evaluation:** Dividing $P(x)$ by $(x - 2)$ yields remainder $P(2) = 8 - 20 + 22 - 15 = -5$.
3. **Rational root and complex conjugates:** Testing $x = 3$ gives $P(3) = 27 - 45 + 33 - 15 = 0$. Dividing by $(x - 3)$ leaves $x^2 - 2x + 5 = 0$, whose roots are $x = 1 \pm 2i$, each with modulus $\sqrt{1^2 + 2^2} = \sqrt{5}$. By Vieta's formulas, the sum of all three roots is $3 + (1+2i) + (1-2i) = 5$ and their product is $3(5) = 15$.

## 5. Model Assumptions and Scope Boundaries

Polynomial models grow unboundedly as $|x| \to \infty$ (for degree $\ge 1$) and therefore approximate saturating physical curves only over bounded intervals. Numerical root-finding algorithms such as Newton's method for degree $\ge 5$ without rational roots belong to `calculus-1` and `numerical-methods`.
