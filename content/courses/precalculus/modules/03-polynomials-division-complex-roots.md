# Quadratic Optimization, Polynomial Division, Remainder/Factor Theorems, and Complex Roots

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Completing the Square, Vertex Extrema, and the Quadratic Formula

Every degree-$2$ real polynomial $q(t) = a t^2 + b t + c$ ($a \neq 0$) admits an exact canonical form obtained by **completing the square**. Factoring $a$ from the quadratic and linear terms and adding and subtracting $\left(\frac{b}{2a}\right)^2$ inside the parentheses yields

$$q(t) = a\left(t^2 + \frac{b}{a}t + \frac{b^2}{4a^2} - \frac{b^2}{4a^2}\right) + c = a\left(t + \frac{b}{2a}\right)^2 + \left(c - \frac{b^2}{4a}\right).$$

Because the squared term $\left(t + \frac{b}{2a}\right)^2 \ge 0$ vanishes uniquely at $t_v = -\frac{b}{2a}$, the vertex $\left(-\frac{b}{2a},\; c - \frac{b^2}{4a}\right)$ gives the **unique global minimum** when $a > 0$ and the **unique global maximum** when $a < 0$, without invoking calculus derivatives.

Setting $q(t) = 0$ in vertex form immediately derives the **quadratic formula**:

$$a\left(t + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a} \implies \left(t + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2} \implies t = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}.$$

The **discriminant** $\Delta = b^2 - 4ac$ completely classifies the roots over $\mathbb{R}$ and $\mathbb{C}$: two distinct real roots when $\Delta > 0$, one repeated real root of multiplicity $2$ when $\Delta = 0$, and a complex-conjugate pair $\frac{-b}{2a} \pm i\frac{\sqrt{|\Delta|}}{2a}$ when $\Delta < 0$.

## 2. First-Principles Derivations: Division, Remainder/Factor, Rational Zero, and Conjugate Theorems

### 2.1 Euclidean Division, Remainder Theorem, and Factor Theorem

For any polynomial $P(x)$ of degree $n \ge 1$ and any nonzero divisor polynomial $D(x)$, Euclidean polynomial division yields unique quotient $Q(x)$ and remainder $R(x)$ satisfying

$$P(x) = D(x)\,Q(x) + R(x), \qquad \text{where } R(x) \equiv 0 \text{ or } \deg(R) < \deg(D).$$

**Proof of the Remainder and Factor Theorems.** Specialize to the linear monic divisor $D(x) = x - r$ of degree $1$. Because $\deg(R) < 1$ or $R \equiv 0$, the remainder $R(x) = R$ is a constant independent of $x$:

$$P(x) = (x - r)\,Q(x) + R.$$

Substituting $x = r$ eliminates the product $(r - r)Q(r) = 0$, yielding $P(r) = R$ (**Remainder Theorem**). Consequently, $(x - r)$ divides $P(x)$ evenly ($R = 0$) if and only if $P(r) = 0$ (**Factor Theorem**). Note that synthetic division implements the nested Horner evaluation $P(r) = (\dots((a_n r + a_{n-1})r + a_{n-2})\dots)r + a_0$ while simultaneously recording the coefficients of $Q(x)$.

### 2.2 Proof of the Rational Zero (Root) Theorem

Let $P(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0$ have integer coefficients with $a_n \neq 0$ and $a_0 \neq 0$. Suppose a reduced fraction $x = p/q$ (integers $p, q$ with $q > 0$ and $\gcd(p, q) = 1$) satisfies $P(p/q) = 0$. Clearing denominators by multiplying through by $q^n$ gives

$$a_n p^n + a_{n-1} p^{n-1} q + \dots + a_1 p q^{n-1} + a_0 q^n = 0.$$

Isolating the constant-coefficient term and factoring $p$ from the remaining sum yields

$$-a_0 q^n = p\bigl(a_n p^{n-1} + a_{n-1} p^{n-2} q + \dots + a_1 q^{n-1}\bigr).$$

Thus $p$ divides $a_0 q^n$. Because $\gcd(p, q) = 1$, $p$ shares no prime factors with $q^n$, so Euclid's lemma forces $p \mid a_0$. Symmetrically, isolating $a_n p^n = -q(a_{n-1} p^{n-1} + \dots + a_0 q^{n-1})$ proves $q \mid a_n p^n$, and coprimality forces $q \mid a_n$. Testing candidates $p/q$ via synthetic division systematically depresses degree $n$ until solvable quadratic factors remain.

### 2.3 Proof of the Complex Conjugate Root Theorem and Vieta's Formulas

By the **Fundamental Theorem of Algebra**, every degree-$n$ polynomial factors completely over $\mathbb{C}$ into $n$ linear factors counted with multiplicity:

$$P(x) = a_n \prod_{j=1}^k (x - r_j)^{m_j}, \qquad \sum_{j=1}^k m_j = n.$$

**Proof of Conjugate Pairing for Real Polynomials.** Complex conjugation $\overline{a + bi} = a - bi$ preserves addition and multiplication: $\overline{z + w} = \bar{z} + \bar{w}$ and $\overline{zw} = \bar{z}\bar{w}$, so $\overline{z^m} = (\bar{z})^m$. If every coefficient $a_j \in \mathbb{R}$ (meaning $\overline{a_j} = a_j$) and $P(z_0) = 0$, conjugating both sides gives

$$0 = \overline{0} = \overline{\sum_{j=0}^n a_j z_0^j} = \sum_{j=0}^n \overline{a_j}\,\overline{z_0}^j = \sum_{j=0}^n a_j (\overline{z_0})^j = P(\overline{z_0}).$$

Hence non-real roots of real polynomials occur strictly in conjugate pairs $z_0 = \alpha + i\beta$ and $\overline{z_0} = \alpha - i\beta$ ($\beta \neq 0$), multiplying together into an irreducible real quadratic factor

$$(x - \alpha - i\beta)(x - \alpha + i\beta) = (x - \alpha)^2 + \beta^2 = x^2 - 2\alpha x + (\alpha^2 + \beta^2).$$

An immediate corollary is that every odd-degree real polynomial possesses at least one real root (because non-real roots consume an even count of total degree).

Expanding $P(x) = a_n (x - r_1)(x - r_2)\cdots(x - r_n)$ and matching powers of $x$ derives **Vieta's elementary symmetric identities**. For a cubic $a_3 x^3 + a_2 x^2 + a_1 x + a_0 = 0$ with complex roots $r_1, r_2, r_3$:

$$e_1 = r_1 + r_2 + r_3 = -\frac{a_2}{a_3}, \qquad e_2 = r_1 r_2 + r_2 r_3 + r_3 r_1 = \frac{a_1}{a_3}, \qquad e_3 = r_1 r_2 r_3 = -\frac{a_0}{a_3}.$$

These invariants compute symmetric root combinations without finding individual roots—for example, $r_1^2 + r_2^2 + r_3^2 = e_1^2 - 2 e_2$ and $\frac{1}{r_1} + \frac{1}{r_2} + \frac{1}{r_3} = \frac{e_2}{e_3}$ (for $a_0 \neq 0$).

## 3. Quantitative Scaling and Regime Comparison

| Polynomial / Root Regime | Algebraic Criterion | Graph Behavior Near Real Zero $r$ or $|x| \to \infty$ | Complex Factorization Structure | Typical Solving / Diagnostic Method |
| --- | --- | --- | --- | --- |
| Quadratic, $\Delta > 0$ | $b^2 - 4ac > 0$ | Crosses $x$-axis at two distinct real zeros | $a(x - r_1)(x - r_2)$ | Completing the square or stabilized quadratic formula |
| Quadratic, $\Delta = 0$ | $b^2 - 4ac = 0$ | Tangent to $x$-axis at vertex $x_v = -b/(2a)$ | $a(x - r)^2$ (even multiplicity $2$) | Vertex touch; sensitive to small constant shifts |
| Quadratic, $\Delta < 0$ | $b^2 - 4ac < 0$ | Never intersects $x$-axis; definite sign of $a$ | $a((x-\alpha)^2 + \beta^2)$, modulus $\sqrt{\alpha^2+\beta^2}$ | Conjugate pair extraction; real irreducible factor |
| Odd real zero multiplicity $m_j$ | $m_j \in \{1, 3, 5, \dots\}$ | Crosses $x$-axis; flattens horizontally if $m_j \ge 3$ | $(x - r_j)^{m_j}$ changes sign across $r_j$ | Factor Theorem + synthetic division depression |
| Even real zero multiplicity $m_j$ | $m_j \in \{2, 4, 6, \dots\}$ | Touches $x$-axis and rebounds without crossing | $(x - r_j)^{m_j} \ge 0$ preserves sign across $r_j$ | Repeated synthetic division + sign invariance |
| End behavior ($a_n x^n$, $n \ge 1$) | Parity of $n$, sign of $a_n$ | Matches $a_n x^n$: opposite ends ($n$ odd), same ends ($n$ even) | Dominates lower terms by factor $O(x)$ as $|x| \to \infty$ | Leading-term ratio $P(x)/(a_n x^n) \to 1$ |

## 4. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Catastrophic cancellation in the quadratic formula:** When $b^2 \gg |4ac|$ (for example $x^2 + 10000 x + 1 = 0$), $\sqrt{b^2 - 4ac} \approx |b|$, so computing the smaller-magnitude root via $\frac{-b + \operatorname{sgn}(b)\sqrt{\Delta}}{2a}$ subtracts two nearly equal numbers and loses most significant digits. Computing the larger-magnitude root first without cancellation, $x_1 = \frac{-b - \operatorname{sgn}(b)\sqrt{\Delta}}{2a}$, and obtaining the second root from Vieta's product (the rationalized Citardauq form)

$$x_2 = \frac{c}{a x_1} = \frac{2c}{-b - \operatorname{sgn}(b)\sqrt{b^2 - 4ac}}$$

eliminates subtraction cancellation completely.

2. **Ill-conditioning of high-multiplicity roots:** Perturbing $(x - 2)^m = 0$ to $(x - 2)^m = \epsilon$ shifts the roots by $|\epsilon|^{1/m}$. For $m = 4$ and $\epsilon = 10^{-8}$, the root error is $10^{-2}$—six orders of magnitude larger than the coefficient perturbation. Even small rounding errors break repeated roots into tight complex clusters.
3. **Missing zero placeholders in synthetic division:** Dividing $x^4 - 5x^2 + 4$ by $x - 2$ requires writing the row $[1, 0, -5, 0, 4]$ with explicit zeros for $x^3$ and $x^1$; omitting placeholders shifts every degree and corrupts both quotient and remainder.
4. **Rational Zero Theorem completeness trap:** The Rational Zero list contains *only* possible rational roots; an empty hit list does not mean $P(x)$ has no real roots—it merely means all real roots are irrational (as in $x^3 - 2 = 0$).
5. **Reversing $p$ and $q$:** In $a_n x^n + \dots + a_0$, numerators $p$ divide the constant term $a_0$ and denominators $q$ divide the leading coefficient $a_n$; swapping them misses valid fractions whenever $|a_n| > 1$.
6. **Unbounded polynomial extrapolation:** Every non-constant polynomial diverges as $|x| \to \infty$, so high-degree polynomial interpolants exhibit large edge oscillations (Runge-type divergence) when extrapolated beyond a bounded data interval.

## 5. Worked Example: Quadratic Peak, Remainder, Cubic Factorization, and Vieta Check

Consider $q(t) = -2.5 t^2 + 15 t + 9$ and the cubic $P(x) = x^3 - 5x^2 + 11x - 15$.

1. **Quadratic maximum:** Completing the square gives $q(t) = -2.5(t^2 - 6t + 9 - 9) + 9 = -2.5(t - 3)^2 + 31.5$. Because $-2.5 < 0$, the unique global maximum occurs at $t_v = 3.0$ with value $q(3.0) = 31.5$.
2. **Remainder evaluation:** By the Remainder Theorem, dividing $P(x)$ by $(x - 2)$ yields remainder $P(2) = 8 - 20 + 22 - 15 = -5$.
3. **Rational root and complex conjugates:** Rational root candidates divide $a_0 = -15$ with $q \mid 1$, giving $\pm\{1, 3, 5, 15\}$. Testing $x = 3$ gives $P(3) = 27 - 45 + 33 - 15 = 0$. Synthetic division by $(x - 3)$ leaves depressed quadratic $x^2 - 2x + 5 = 0$, whose roots are $x = 1 \pm 2i$, each with modulus $\sqrt{1^2 + 2^2} = \sqrt{5} \approx 2.2361$.
4. **Vieta invariant verification:** The sum of all three roots is $3 + (1 + 2i) + (1 - 2i) = 5 = -(-5)/1$, their pairwise product sum is $3(1+2i) + 3(1-2i) + (1+2i)(1-2i) = 6 + 5 = 11$, and their triple product is $3(5) = 15 = -(-15)/1$. Furthermore, $r_1^2 + r_2^2 + r_3^2 = 5^2 - 2(11) = 3$, matching $3^2 + (1+2i)^2 + (1-2i)^2 = 9 + (-3+4i) + (-3-4i) = 3$.

## 6. Model Assumptions and Scope Boundaries

Polynomial models grow unboundedly as $|x| \to \infty$ (for degree $\ge 1$) and therefore approximate saturating physical curves only over bounded intervals. Iterative numerical root-finding algorithms such as Newton's method or companion-matrix eigenvalue solvers for degree $\ge 5$ without rational roots belong to `calculus-1`, `linear-algebra`, and `numerical-methods`.
