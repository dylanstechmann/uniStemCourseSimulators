# Arithmetic and Geometric Sequences, Infinite Series, the Binomial Theorem, and Mathematical Induction

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Arithmetic and Geometric Sequences and Partial Sums

A sequence $\{a_n\}_{n=1}^\infty$ is an ordered function on positive integers. An **arithmetic sequence** has constant difference $d = a_{n+1} - a_n$, yielding general term $a_n = a_1 + (n - 1)d$ and finite sum

$$S_n = \sum_{k=1}^n a_k = \frac{n}{2}(a_1 + a_n) = \frac{n}{2}\bigl(2a_1 + (n - 1)d\bigr).$$

A **geometric sequence** has constant ratio $r = a_{n+1}/a_n$ ($a_1 \neq 0, r \neq 0$), yielding $a_n = a_1 r^{n-1}$ and finite partial sum ($r \neq 1$):

$$S_n = \sum_{k=1}^n a_1 r^{k-1} = a_1\,\frac{1 - r^n}{1 - r}.$$

When $|r| < 1$, $r^n \to 0$ as $n \to \infty$, so the **infinite geometric series** converges to $S_\infty = \frac{a_1}{1 - r}$. If $|r| \ge 1$ (with $a_1 \neq 0$), the partial sums diverge and no finite sum exists.

## 2. Counting, Binomial Coefficients, and the Binomial Theorem

The binomial coefficient $\binom{n}{k} = \frac{n!}{k!(n - k)!}$ counts $k$-element subsets of an $n$-element set. For any non-negative integer $n$, the **Binomial Theorem** expands $(a + b)^n$ explicitly:

$$(a + b)^n = \sum_{k=0}^n \binom{n}{k} a^{n-k} b^k.$$

To isolate a single power of $x$ inside $(c_1 x^p + c_2 x^q)^n$, solve the exponent condition $p(n - k) + q k = m$ for integer $k \in \{0, \dots, n\}$ rather than expanding all $n + 1$ terms.

## 3. Principle of Mathematical Induction

To prove a statement $P(n)$ for every integer $n \ge n_0$:
1. **Base step:** Verify $P(n_0)$ directly by arithmetic or algebraic substitution.
2. **Inductive hypothesis:** Assume $P(m)$ holds for an arbitrary integer $m \ge n_0$.
3. **Inductive step:** Prove $P(m + 1)$ follows logically from $P(m)$ without assuming $P(m + 1)$ beforehand.

Induction establishes infinitely many discrete identities—such as $\sum_{i=1}^n i^2 = \frac{n(n+1)(2n+1)}{6}$ or divisibility assertions—with finite algebraic proof.

## 4. Worked Example: Infinite Geometric Sum, Binomial Coefficient, and Arithmetic Sum

Evaluate the infinite geometric series with $a_1 = 36, r = -1/3$, the coefficient of $x^8$ in $(3x^2 - 2)^6$, and the first 15 terms of $a_n = 5 + 3(n - 1)$.

1. **Infinite geometric sum:** Because $|-1/3| < 1$, the series converges to $S_\infty = \frac{36}{1 - (-1/3)} = \frac{36}{4/3} = 27$.
2. **Binomial term extraction:** The general term is $\binom{6}{k}(3x^2)^{6-k}(-2)^k$. Requiring $2(6 - k) = 8$ forces $k = 2$, giving $\binom{6}{2}(3)^4(-2)^2 x^8 = 15 \times 81 \times 4\,x^8 = 4860\,x^8$.
3. **Arithmetic partial sum:** $a_{15} = 5 + 14(3) = 47$, so $S_{15} = \frac{15}{2}(5 + 47) = 15 \times 26 = 390$.

## 5. Model Assumptions and Scope Boundaries

Infinite geometric series convergence holds strictly for $|r| < 1$; general infinite series convergence tests (ratio, root, integral, alternating, and Taylor power series) are developed in `calculus-2`.
