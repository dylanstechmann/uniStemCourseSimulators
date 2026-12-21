# Rational Functions, Vertical/Horizontal/Slant Asymptotes, Holes, and Sign-Chart Inequalities

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Domain Reduction: Removable Holes vs. Vertical Asymptotes

A rational function is a ratio of two polynomials $R(x) = \frac{N(x)}{D(x)}$ ($D(x) \not\equiv 0$) defined on the natural domain $\{x \in \mathbb{R} : D(x) \neq 0\}$. Factoring both numerator and denominator completely over $\mathbb{R}$ exposes every potential singularity at each real zero $x = a$ of $D(x)$. Write

$$R(x) = \frac{(x - a)^m\,\tilde{N}(x)}{(x - a)^k\,\tilde{D}(x)}, \qquad \tilde{N}(a) \neq 0,\quad \tilde{D}(a) \neq 0,$$

where $k \ge 1$ is the denominator multiplicity of $a$ and $m \ge 0$ is its numerator multiplicity. Two mutually exclusive local regimes arise:

1. **Removable discontinuity (hole), $m \ge k$:** Canceling $(x - a)^k$ leaves the reduced form $R_{\text{red}}(x) = (x - a)^{m-k}\frac{\tilde{N}(x)}{\tilde{D}(x)}$, which approaches the finite value $L = R_{\text{red}}(a)$ as $x \to a$ (specifically $L = 0$ if $m > k$, and $L = \tilde{N}(a)/\tilde{D}(a) \neq 0$ if $m = k$). The original function $R(x)$ remains undefined at $x = a$, producing an open puncture at $(a, L)$.
2. **Vertical asymptote (pole of order $p = k - m \ge 1$), $m < k$:** Canceling $(x - a)^m$ leaves

$$R(x) = \frac{1}{(x - a)^p}\cdot\frac{\tilde{N}(x)}{\tilde{D}(x)}, \qquad p = k - m \ge 1.$$

Near $x = a$, the smooth factor $C(x) = \tilde{N}(x)/\tilde{D}(x)$ approaches the nonzero constant $C = \tilde{N}(a)/\tilde{D}(a)$, so $|R(x)| \approx |C|\,|x - a|^{-p} \to \infty$. The parity of pole order $p$ determines local sign behavior:
- If $p$ is **odd**, $(x - a)^p$ changes sign across $x = a$, so $R(x)$ diverges to opposite infinities ($+\infty$ on one side, $-\infty$ on the other).
- If $p$ is **even**, $(x - a)^p > 0$ on both sides of $a$, so $R(x)$ diverges to the **same** infinity ($\operatorname{sgn}(C)\cdot\infty$) from both left and right.

## 2. First-Principles Derivations: End Behavior, Slant Asymptotes, and Sign-Chart Inequalities

### 2.1 Asymptotic Degree Classification via Dominant-Power Division

Write $N(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_0$ and $D(x) = b_m x^m + b_{m-1} x^{m-1} + \dots + b_0$ with $a_n \neq 0$, $b_m \neq 0$. Dividing numerator and denominator by the dominant denominator power $x^m$ ($x \neq 0$) isolates all decaying tail terms:

$$R(x) = \frac{a_n x^{n-m} + a_{n-1} x^{n-m-1} + \dots + a_0 x^{-m}}{b_m + b_{m-1} x^{-1} + \dots + b_0 x^{-m}}.$$

As $|x| \to \infty$, every negative power $x^{-j} \to 0$ ($j \ge 1$), forcing the denominator to converge to $b_m \neq 0$ while the numerator behaves strictly according to the degree gap $n - m$:

- **Strictly proper ($n < m$):** Every numerator term carries a negative power of $x$, so $R(x) \to 0$, establishing the horizontal asymptote $y = 0$.
- **Balanced degree ($n = m$):** The leading ratio survives while all subleading powers vanish:

$$\lim_{x \to \pm\infty} R(x) = \frac{a_n}{b_m},$$

establishing the horizontal asymptote $y = \frac{a_n}{b_m}$.

### 2.2 Slant (Oblique) Asymptotes and Finite Crossing Condition

When $n = m + 1$, Euclidean polynomial division writes $N(x) = (px + q)D(x) + r(x)$ with $\deg(r) < m$ (or $r \equiv 0$), where $p = a_n / b_m \neq 0$. Dividing both sides by $D(x)$ yields

$$R(x) = (px + q) + \frac{r(x)}{D(x)}.$$

Because $\deg(r) < \deg(D)$, the remainder fraction vanishes as $|x| \to \infty$:

$$\lim_{x \to \pm\infty} \bigl[R(x) - (px + q)\bigr] = \lim_{x \to \pm\infty} \frac{r(x)}{D(x)} = 0.$$

Thus the graph of $R(x)$ approaches the **slant (oblique) asymptote** $y = px + q$ in both directions. More generally, if $n = m + d$ ($d \ge 2$), $R(x)$ approaches the degree-$d$ polynomial asymptote $y = Q(x)$ (for instance, a parabolic asymptote when $n = m + 2$).

Crucially, unlike vertical asymptotes—which a rational graph can never cross because $x = a \notin \operatorname{dom}(R)$—a rational curve **can** intersect its horizontal or slant asymptote at finite $x$. Solving $R(x) = Q(x)$ reduces immediately to

$$Q(x) + \frac{r(x)}{D(x)} = Q(x) \iff r(x) = 0 \quad \text{and} \quad D(x) \neq 0.$$

Every real root of the remainder polynomial $r(x)$ that is not a zero of $D(x)$ marks an exact finite asymptote crossing.

### 2.3 Sign-Chart Theorem for Rational Inequalities

Consider a general rational inequality $\frac{P(x)}{Q(x)} \le 0$ (or $<, \ge, >$). Multiplying both sides by $Q(x)$ is invalid whenever $Q(x)$ changes sign across $\mathbb{R}$, because negative values of $Q(x)$ reverse the inequality direction. Instead, observe two equivalent exact principles:

1. **Zero-comparison consolidation:** Move every term to the left side and combine over one common denominator $Q(x)$, yielding a single factored fraction $\frac{P(x)}{Q(x)} \bowtie 0$.
2. **Sign invariance between critical points:** Multiplying $\frac{P(x)}{Q(x)}$ by the strictly positive square $Q(x)^2 > 0$ (for $Q(x) \neq 0$) proves that $\frac{P(x)}{Q(x)}$ has the exact same sign as the polynomial product $P(x)Q(x)$ at every point where $Q(x) \neq 0$:

$$\operatorname{sgn}\!\left(\frac{P(x)}{Q(x)}\right) = \operatorname{sgn}\bigl(P(x)\,Q(x)\bigr) \qquad \bigl(Q(x) \neq 0\bigr).$$

Since a continuous polynomial cannot change sign without passing through zero, the sign of $\frac{P(x)}{Q(x)}$ stays strictly constant on every open interval between consecutive real roots of $P(x)Q(x)$ (**critical points**). Across any critical point $c$ of total multiplicity $M$ in $P(x)Q(x)$, the sign flips if $M$ is odd and persists unchanged if $M$ is even. Boundary inclusion follows one clean rule: zeros of $P(x)$ (where $Q(x) \neq 0$) are included for $\le$ and $\ge$ and excluded for $<$ and $>$; zeros of $Q(x)$ are **always excluded** regardless of inequality symbol.

### 2.4 Preview of Simple-Pole Partial Fractions

Whenever $R(x) = \frac{N(x)}{(x - r_1)(x - r_2)}$ is strictly proper with distinct real poles $r_1 \neq r_2$, separating the poles isolates the local asymptotic strength at each vertical asymptote:

$$\frac{N(x)}{(x - r_1)(x - r_2)} = \frac{A_1}{x - r_1} + \frac{A_2}{x - r_2}, \qquad A_1 = \frac{N(r_1)}{r_1 - r_2},\quad A_2 = \frac{N(r_2)}{r_2 - r_1}.$$

Near $x = r_1$, the first term dominates as $A_1 / (x - r_1)$ while the second remains bounded at $A_2/(r_1 - r_2)$. General partial-fraction decompositions for repeated and irreducible quadratic factors are developed systematically in Module 11.

## 3. Quantitative Scaling and Regime Comparison

| Rational Feature / Regime | Degree or Factor Condition | Asymptotic or Local Behavior | Can Graph Cross Feature? | Sign-Chart / Domain Rule |
| --- | --- | --- | --- | --- |
| Removable hole at $x = a$ | $m \ge k \ge 1$ | Finite limit $R_{\text{red}}(a)$; punctured point | Never defined at $x = a$ | Exclude $x = a$ from domain and solution set |
| Odd-order pole at $x = a$ | $k - m = p$ odd | $R(x) \sim C/(x-a)^p$; opposite $\pm\infty$ sides | Never ($x = a \notin \operatorname{dom}(R)$) | Strictly excluded; sign flips across $x = a$ |
| Even-order pole at $x = a$ | $k - m = p$ even | $R(x) \sim C/(x-a)^p$; matching $\pm\infty$ sides | Never ($x = a \notin \operatorname{dom}(R)$) | Strictly excluded; sign does **not** flip across $x = a$ |
| Zero horizontal asymptote | $\deg N < \deg D$ | $R(x) \to 0$ as $|x| \to \infty$ | Yes, at real zeros of $N$ ($D \neq 0$) | Decays as $O(|x|^{-(m-n)})$ |
| Nonzero horizontal asymptote | $\deg N = \deg D$ | $R(x) \to a_n / b_m$ as $|x| \to \infty$ | Yes, where $r(x) = N(x) - \frac{a_n}{b_m}D(x) = 0$ | Error decays as $O(|x|^{-1})$ or faster |
| Slant (oblique) asymptote | $\deg N = \deg D + 1$ | $R(x) = px + q + r(x)/D(x) \to px + q$ | Yes, at real zeros of remainder $r(x)$ | Linear end trend with $O(|x|^{-1})$ residual |
| Curvilinear asymptote | $\deg N = \deg D + d$ ($d \ge 2$) | Approaches polynomial quotient $Q(x)$ of degree $d$ | Yes, at real zeros of $r(x)$ | No linear asymptote; unbounded power growth |

## 4. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Multiplying rational inequalities by denominators:** Solving $\frac{x + 2}{x - 3} \le 1$ by writing $x + 2 \le x - 3$ yields the contradiction $2 \le -3$ and misses the entire solution interval $(-\infty, 3)$ where $x - 3 < 0$ reverses the inequality. Consolidating first gives $\frac{(x + 2) - (x - 3)}{x - 3} = \frac{5}{x - 3} \le 0 \implies x < 3$ cleanly.
2. **Erasing domain holes during simplification:** Reducing $\frac{x^2 - 9}{x - 3}$ to $x + 3$ without carrying the side condition $x \neq 3$ falsely includes $x = 3$ in domains and inequalities.
3. **Assuming signs always alternate across critical points:** In $\frac{(x - 1)(x + 4)}{(x - 2)^2} \ge 0$, the double pole at $x = 2$ keeps $(x - 2)^2 > 0$ on both sides, so the expression stays positive on $(1, 2) \cup (2, \infty)$ instead of alternating negative past $x = 2$.
4. **Assuming horizontal or slant asymptotes act as barriers:** A horizontal asymptote governs only the limit $|x| \to \infty$; rational transfer functions routinely cross their own asymptote once or multiple times at finite $x$ wherever $r(x) = 0$.
5. **Near-pole numerical overflow and plotting artifacts:** Uniformly sampled numerical plots connecting adjacent grid points across an odd vertical asymptote draw spurious vertical line segments; evaluating near $x = a + \delta$ with tiny $|\delta|$ triggers floating-point overflow proportional to $|\delta|^{-p}$.
6. **Forgetting nonzero right-hand sides in inequalities:** Testing zeros of $N$ and $D$ for $\frac{N(x)}{D(x)} \le 2$ without first subtracting $2$ solves the wrong inequality $\frac{N(x)}{D(x)} \le 0$.

## 5. Worked Example: Hole, Asymptotes, Slant Crossing, and Sign Chart

Analyze $R(x) = \frac{2x^2 - 2x - 12}{x^2 - 9}$ and $S(x) = \frac{3x^2 - 4x + 2}{x - 2}$.

1. **Hole and asymptotes of $R(x)$:** Factoring numerator and denominator yields

$$R(x) = \frac{2(x - 3)(x + 2)}{(x - 3)(x + 3)} = \frac{2(x + 2)}{x + 3} \qquad (x \neq 3).$$

Because $(x - 3)$ cancels completely ($m = k = 1$), $R(x)$ has a removable hole at $\left(3,\, \frac{2(5)}{6}\right) = \left(3,\, \frac{5}{3}\right)$. The surviving simple denominator factor $(x + 3)$ creates an odd-order vertical asymptote at $x = -3$, and equal degrees ($n = m = 2$) fix the horizontal asymptote at $y = \frac{2}{1} = 2$. Notice $R_{\text{red}}(x) = 2 - \frac{2}{x + 3}$, whose constant remainder $-2 \neq 0$ shows $R$ never crosses $y = 2$.

2. **Slant asymptote of $S(x)$:** Performing Euclidean division on $(3x^2 - 4x + 2) \div (x - 2)$ yields quotient $3x + 2$ and constant remainder $6$, so

$$S(x) = 3x + 2 + \frac{6}{x - 2}.$$

Thus the slant asymptote is $y = 3x + 2$, which evaluates to $3(10) + 2 = 32$ at $x = 10$ (while $S(10) = 32.75$, differing by $6/8 = 0.75$).

3. **Sign chart for $R_{\text{red}}(x) \le 0$:** Critical points are $x = -3$ (excluded pole) and $x = -2$ (included zero). Testing sample values $x = -4$ ($+4 > 0$), $x = -2.5$ ($-2 < 0$), and $x = 0$ ($+4/3 > 0$) proves $R_{\text{red}}(x) \le 0$ on $(-3, -2]$.

## 6. Model Assumptions and Scope Boundaries

Rational asymptotic behavior describes exact algebraic end-state ratios over unbounded real domains; formal $\varepsilon$–$M$ limit proofs at infinity, L'Hôpital indeterminate evaluations, and rational integration techniques belong to `calculus-1` and `calculus-2`.
