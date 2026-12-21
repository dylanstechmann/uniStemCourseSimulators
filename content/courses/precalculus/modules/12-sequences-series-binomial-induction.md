# Arithmetic and Geometric Sequences, Infinite Series, the Binomial Theorem, and Mathematical Induction

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. First-Principles Derivations: Arithmetic, Geometric, and Telescoping Series

A real sequence $\{a_n\}_{n=1}^\infty$ is a function from positive integers $\mathbb{Z}^+$ to $\mathbb{R}$, and its $n$-th **partial sum** is $S_n = \sum_{k=1}^n a_k$. Closed-form summation formulas arise directly from symmetry, rescaling, and cancellation identities.

### 1.1 Arithmetic Sums via Gauss Pairing

An **arithmetic sequence** has constant step $d = a_{k+1} - a_k$, giving general term $a_k = a_1 + (k - 1)d$. Writing $S_n$ forward and backward and adding term-by-term pairs every summand to the identical constant $a_1 + a_n$:

$$2 S_n = \sum_{k=1}^n \bigl[a_k + a_{n+1-k}\bigr] = \sum_{k=1}^n (a_1 + a_n) = n(a_1 + a_n) \implies S_n = \frac{n}{2}(a_1 + a_n) = \frac{n}{2}\bigl(2a_1 + (n - 1)d\bigr).$$

### 1.2 Finite and Infinite Geometric Series plus Tail-Error Bound

A **geometric sequence** has constant ratio $r = a_{k+1}/a_k$ ($a_1 \neq 0, r \neq 0$), yielding $a_k = a_1 r^{k-1}$. Multiplying $S_n = a_1 + a_1 r + \dots + a_1 r^{n-1}$ by $r$ shifts every exponent up by $1$; subtracting $r S_n$ from $S_n$ cancels all $n - 1$ interior terms:

$$(1 - r) S_n = S_n - r S_n = a_1 - a_1 r^n \implies S_n = a_1\,\frac{1 - r^n}{1 - r} \qquad (r \neq 1).$$

When $|r| < 1$, writing $|r| = \frac{1}{1 + \eta}$ with $\eta = \frac{1 - |r|}{|r|} > 0$ and applying Bernoulli's inequality $(1 + \eta)^n \ge 1 + n\eta$ proves $|r|^n \le \frac{1}{1 + n\eta} \to 0$ as $n \to \infty$. Therefore the partial sums converge to the exact **infinite geometric sum** with an explicit **truncation-error bound**:

$$S_\infty = \lim_{n \to \infty} S_n = \frac{a_1}{1 - r} \quad (|r| < 1), \qquad |S_\infty - S_n| = \left|\frac{a_1 r^n}{1 - r}\right| = |S_\infty|\,|r|^n.$$

Whenever $|r| \ge 1$ and $a_1 \neq 0$, $|a_k| = |a_1|\,|r|^{k-1} \not\to 0$, so the sequence of partial sums fails to converge and the formula $a_1/(1 - r)$ is invalid.

### 1.3 Telescoping Sums and Polynomial Power Identities

Any series whose general term factors into a first difference $a_k = g(k) - g(k + 1)$ collapses all interior terms pairwise (**telescoping sum**):

$$\sum_{k=1}^n \bigl[g(k) - g(k + 1)\bigr] = \bigl(g(1) - g(2)\bigr) + \bigl(g(2) - g(3)\bigr) + \dots + \bigl(g(n) - g(n + 1)\bigr) = g(1) - g(n + 1).$$

Combining Module 11's partial fractions with telescoping yields exact rational sums immediately. For example, $\frac{1}{k(k + 1)} = \frac{1}{k} - \frac{1}{k + 1}$ gives $\sum_{k=1}^n \frac{1}{k(k + 1)} = 1 - \frac{1}{n + 1} \to 1$, and $\frac{2}{(2k - 1)(2k + 1)} = \frac{1}{2k - 1} - \frac{1}{2k + 1}$ gives $\sum_{k=1}^n \frac{2}{(2k - 1)(2k + 1)} = 1 - \frac{1}{2n + 1}$. Telescoping also derives power sums algebraically: summing $(k + 1)^3 - k^3 = 3k^2 + 3k + 1$ from $k = 1$ to $n$ collapses the left side to $(n + 1)^3 - 1$ and solves cleanly for $\sum_{k=1}^n k^2 = \frac{n(n + 1)(2n + 1)}{6}$.

## 2. First-Principles Derivation: Mathematical Induction and the Binomial Theorem

The **Principle of Mathematical Induction** proves a family of statements $P(n)$ for every integer $n \ge n_0$ in three rigorous steps: (1) verify the **base case** $P(n_0)$; (2) state the **inductive hypothesis** assuming $P(m)$ holds for an arbitrary fixed integer $m \ge n_0$; and (3) deduce $P(m + 1)$ logically from $P(m)$.

### 2.1 Inductive Proof of the Binomial Theorem via Pascal's Identity

Define the binomial coefficient $\binom{n}{k} = \frac{n!}{k!(n - k)!}$ for $0 \le k \le n$ (and $0$ outside this range). Combining fractions over common denominator $k!(m + 1 - k)!$ proves **Pascal's identity** for $1 \le k \le m$:

$$\binom{m}{k - 1} + \binom{m}{k} = \frac{m!\,k + m!(m + 1 - k)}{k!(m + 1 - k)!} = \frac{(m + 1)!}{k!(m + 1 - k)!} = \binom{m + 1}{k}.$$

**Theorem (Binomial Theorem).** *For all real (or complex) $a, b$ and every integer $n \ge 0$,*

$$(a + b)^n = \sum_{k=0}^n \binom{n}{k} a^{n - k} b^k.$$

*Proof by induction on $n$.* For $n = 0$, both sides equal $1$. Assume the formula holds for integer $m \ge 0$. Multiplying by $(a + b)$ distributes into two sums:

$$(a + b)^{m + 1} = (a + b)\sum_{k=0}^m \binom{m}{k} a^{m - k} b^k = \sum_{k=0}^m \binom{m}{k} a^{m + 1 - k} b^k + \sum_{j=0}^m \binom{m}{j} a^{m - j} b^{j + 1}.$$

Re-indexing the second sum with $k = j + 1$ (so $j = k - 1$ runs over $k = 1, \dots, m + 1$), isolating the $k = 0$ term $a^{m + 1}$ and the $k = m + 1$ term $b^{m + 1}$, and merging $1 \le k \le m$ via Pascal's identity gives

$$(a + b)^{m + 1} = a^{m + 1} + \sum_{k=1}^m \left[\binom{m}{k} + \binom{m}{k - 1}\right] a^{m + 1 - k} b^k + b^{m + 1} = \sum_{k=0}^{m + 1} \binom{m + 1}{k} a^{m + 1 - k} b^k,$$

completing the induction. $\blacksquare$ Setting $a = b = 1$ proves the total subset count $\sum_{k=0}^n \binom{n}{k} = 2^n$, while setting $a = 1, b = -1$ proves the alternating cancellation identity $\sum_{k=0}^n (-1)^k \binom{n}{k} = 0$ ($n \ge 1$). To extract a targeted power $x^m$ from $(c_1 x^p + c_2 x^q)^n$, solve the exponent condition $p(n - k) + qk = m$ directly for integer $k \in \{0, \dots, n\}$.

## 3. Quantitative Precalculus Bridge to Limits: Tolerance Bounds, Squeeze Inequalities, and Secant Limits

Discrete sequence convergence ($S_n \to S_\infty$) and continuous function limits ($\lim_{x \to a} f(x) = L$) share the exact same quantitative **tolerance-bound architecture**:

- **Sequence tolerance ($\varepsilon$–$N$ idea):** $S_n \to S_\infty$ means that for any target accuracy $\varepsilon > 0$, there exists an index threshold $N$ such that $|S_n - S_\infty| < \varepsilon$ for all $n \ge N$. For geometric series ($|r| < 1$), $|S_\infty|\,|r|^n < \varepsilon$ solves explicitly for $N > \frac{\ln(\varepsilon / |S_\infty|)}{\ln|r|}$.
- **Function tolerance ($\varepsilon$–$\delta$ definition preview):** $\lim_{x \to a} f(x) = L$ means that for every output tolerance $\varepsilon > 0$, there exists an input tolerance $\delta > 0$ such that $0 < |x - a| < \delta \implies |f(x) - L| < \varepsilon$. For linear $f(x) = mx + b$ ($m \neq 0$), $|f(x) - f(a)| = |m|\,|x - a| < \varepsilon$ is satisfied cleanly by $\delta = \varepsilon / |m|$.
- **Squeeze (Sandwich) bounds:** If $g(x) \le f(x) \le h(x)$ near $a$ (or $g_n \le a_n \le h_n$ for large $n$) and both bounding functions approach the same limit $L$, then $f(x)$ (or $a_n$) is forced into $L$—as seen in Module 6's unit-circle bound $\cos\theta < \frac{\sin\theta}{\theta} < 1 \implies \lim_{\theta \to 0}\frac{\sin\theta}{\theta} = 1$.
- **Secant-to-tangent difference-quotient limit:** Returning to Module 1's simplified difference quotients for $h \neq 0$ and letting $h \to 0$ turns secant slopes directly into limiting tangent slopes—for instance, $\lim_{h \to 0}\bigl(a(2x + h) + b\bigr) = 2ax + b$ for quadratics and $\lim_{h \to 0}\frac{p}{\sqrt{p(x+h)+q} + \sqrt{px+q}} = \frac{p}{2\sqrt{px+q}}$ for radicals—forming the direct launchpad into Module 14 and `calculus-1`.

## 4. Quantitative Scaling and Regime Comparison

| Series / Discrete Family | Closed-Form Partial Sum $S_n$ | Convergence Condition | Infinite Limit $S_\infty$ | Truncation Error $|S_\infty - S_n|$ or Growth Order |
| --- | --- | --- | --- | --- |
| Arithmetic ($d \neq 0$) | $\frac{n}{2}(2a_1 + (n - 1)d)$ | Diverges for all $(a_1, d) \neq (0, 0)$ | None ($\pm\infty$) | Quadratic growth $O(n^2)$ |
| Geometric, $|r| < 1$ | $a_1 \frac{1 - r^n}{1 - r}$ | Converges absolutely iff $|r| < 1$ | $\frac{a_1}{1 - r}$ | Exponential decay $|S_\infty|\,|r|^n$ |
| Geometric, $r = \pm 1$ | $n a_1$ ($r = 1$) or alternating $a_1, 0$ ($r = -1$) | Diverges for all $a_1 \neq 0$ | None | Linear growth ($r = 1$) or bounded oscillation ($r = -1$) |
| Geometric, $|r| > 1$ | $a_1 \frac{r^n - 1}{r - 1}$ | Diverges rapidly | None | Exponential blowup $O(|r|^n)$ |
| Telescoping $\sum (g(k) - g(k+1))$ | $g(1) - g(n + 1)$ | Converges iff $\lim_{n\to\infty} g(n + 1) = L$ exists | $g(1) - L$ | Algebraic decay $|g(n + 1) - L|$ (e.g. $O(1/n)$) |
| Binomial sum $\sum_{k=0}^n \binom{n}{k}$ | $2^n$ (finite $n + 1$ terms) | Finite sum for every integer $n \ge 0$ | N/A | Exponential growth $2^n$; peak term near $k \approx n/2$ |

## 5. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Applying $S_\infty = a_1/(1 - r)$ when $|r| \ge 1$:** Plugging $a_1 = 1, r = 2$ into $1 + 2 + 4 + 8 + \dots$ yields the absurd finite value $\frac{1}{1 - 2} = -1$ for a sum of positive integers diverging to $+\infty$. Always verify $|r| < 1$ first.
2. **Off-by-one summation indexing ($k = 0$ vs. $k = 1$):** The series $\sum_{k=1}^\infty a r^k$ starts at first term $a_1 = a r$ (giving $\frac{ar}{1 - r}$), whereas $\sum_{k=0}^\infty a r^k$ starts at $a_1 = a$ (giving $\frac{a}{1 - r}$). Always evaluate the lowest index explicitly to read $a_1$.
3. **Slow geometric convergence near $|r| \to 1^-$:** For $r = 0.99$, achieving $1\%$ relative truncation error requires $0.99^n < 0.01 \implies n > \frac{\ln(0.01)}{\ln(0.99)} \approx 459$ terms; truncating after $10$ terms captures less than $10\%$ of $S_\infty$.
4. **Factorial overflow in binomial coefficients:** Computing $\binom{180}{3} = \frac{180!}{3!\,177!}$ via direct `180!` overflows IEEE 754 double precision ($> 10^{308}$), whereas multiplicative cancellation $\frac{180 \times 179 \times 178}{6} = 955860$ stays exact and small.
5. **Broken induction proofs:** Omitting the base case allows "proving" false statements such as $n = n + 1$ (where assuming $m = m + 1$ logically implies $m + 1 = m + 2$!). Equally invalid is substituting $P(m + 1)$ into both sides and working backward without reversible steps.

## 6. Worked Example: Geometric Sum, Telescoping Series, Binomial Extraction, and Arithmetic Sum

Evaluate the infinite geometric series $a_1 = 36, r = -1/3$, the telescoping sum $\sum_{k=1}^{10} \frac{1}{k(k + 1)}$, the coefficient of $x^8$ in $(3x^2 - 2)^6$, and the first $15$ terms of $a_n = 5 + 3(n - 1)$.

1. **Infinite geometric sum:** Because $|-1/3| < 1$, convergence holds and $S_\infty = \frac{36}{1 - (-1/3)} = \frac{36}{4/3} = 27$. After $n = 6$ terms, the tail error is strictly $27 \times (1/3)^6 = 27 / 729 = 1/27 \approx 0.0370$.
2. **Telescoping partial sum:** Splitting $\frac{1}{k(k + 1)} = \frac{1}{k} - \frac{1}{k + 1}$ cancels interior terms to leave $S_{10} = 1 - \frac{1}{11} = \frac{10}{11} \approx 0.9091$, within $\frac{1}{11}$ of $S_\infty = 1$.
3. **Binomial term extraction:** The general term of $(3x^2 - 2)^6$ is $\binom{6}{k}(3x^2)^{6 - k}(-2)^k$. Solving $2(6 - k) = 8$ selects $k = 2$, yielding $\binom{6}{2} 3^4 (-2)^2 x^8 = 15 \times 81 \times 4\,x^8 = 4860\,x^8$.
4. **Arithmetic partial sum:** $a_{15} = 5 + 14(3) = 47$, giving $S_{15} = \frac{15}{2}(5 + 47) = 15 \times 26 = 390$.

## 7. Model Assumptions and Scope Boundaries

Infinite geometric convergence holds strictly for $|r| < 1$, and telescoping convergence requires a finite limit for the surviving boundary term $g(n + 1)$. General infinite-series convergence tests (ratio, root, integral, comparison, alternating), formal $\varepsilon$–$\delta$ real-analysis proofs, derivatives, and Taylor power series are developed rigorously in `calculus-1` and `calculus-2`.
