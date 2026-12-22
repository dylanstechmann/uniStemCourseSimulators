# Alternating series and error certificates

## Learning objectives

1. Separate absolute convergence, conditional convergence and divergence.
2. Use the alternating-series theorem only when its magnitude conditions hold.
3. Interpret the first omitted term as an error bound with explicit indexing and sign.

## Signs change the convergence question

For a series $\sum_{n=1}^\infty a_n$ whose terms take both signs, classify convergence into three mutually exclusive regimes:

$$
\begin{aligned}
\text{Absolutely convergent:}\quad & \sum_{n=1}^\infty |a_n| < \infty \quad \left(\text{which implies } \sum_{n=1}^\infty a_n \text{ converges}\right), \\
\text{Conditionally convergent:}\quad & \sum_{n=1}^\infty a_n \text{ converges, while } \sum_{n=1}^\infty |a_n| = +\infty, \\
\text{Divergent:}\quad & \lim_{N \to \infty} \sum_{n=1}^N a_n \text{ does not exist as a finite real number.}
\end{aligned}
$$

These definitions distinguish distinct mathematical mechanisms: absolute convergence follows from summable magnitudes, whereas conditional convergence relies on partial cancellation between positive and negative terms. Neither classification can be read off merely by spotting $(-1)^n$ in a displayed formula.

Consider three benchmark alternating series:

$$
\begin{aligned}
\sum_{n=1}^\infty \frac{(-1)^{n+1}}{n}: &\quad \text{conditionally convergent } \left(\sum \frac{1}{n} = \infty,\;\; \frac{1}{n} \downarrow 0\right), \\
\sum_{n=1}^\infty \frac{(-1)^{n+1}}{n^2}: &\quad \text{absolutely convergent } \left(\sum \frac{1}{n^2} < \infty,\;\; p = 2 > 1\right), \\
\sum_{n=1}^\infty (-1)^{n+1} c\;\;(c > 0): &\quad \text{divergent } \left(\lim_{n \to \infty} |a_n| = c \ne 0\right).
\end{aligned}
$$

Absolute convergence is also the property that guarantees every rearrangement of the infinite sum converges to the same value. A conditionally convergent series cannot in general be reordered freely without changing its limit. Finite reordering inside a finite sum is ordinary commutative arithmetic; rearranging infinitely many terms changes the limiting sequence of partial sums. That distinction is another reason to write partial sums explicitly.

## Conditions and remainder

Write an alternating series in the form $\sum_{n=1}^\infty (-1)^{n+1} b_n$ with $b_n \ge 0$. The **alternating-series theorem (Leibniz criterion)** states that if the magnitudes are monotonically decreasing ($b_{n+1} \le b_n$) and tend to zero ($\lim_{n \to \infty} b_n = 0$), then the series converges to a finite limit $S$ that is bracketed by every consecutive pair of partial sums $S_N$ and $S_{N+1}$, and the truncation error satisfies

$$
\bigl|S - S_N\bigr| \le b_{N+1},
\qquad
\operatorname{sgn}\bigl(S - S_N\bigr) = \operatorname{sgn}\!\Bigl((-1)^{N+2} b_{N+1}\Bigr).
$$

Eventual decrease ($b_{n+1} \le b_n$ for $n \ge n_0$) suffices for convergence of the infinite series, whereas applying $|S - S_N| \le b_{N+1}$ as a certificate at a particular early cutoff $N$ requires monotonicity throughout the entire remaining tail $n \ge N + 1$.

This error bound is not a confidence interval. It contains no probability model or random sampling assumption; it is a deterministic bracket on the truncation error of an exact infinite series. Measurement uncertainty, floating-point rounding and model discrepancy must be assessed separately whenever a truncated series represents a physical quantity.

Consider the natural-logarithm expansion for $0 < x \le 1$:

$$
\ln(1 + x) = \sum_{n=1}^\infty (-1)^{n+1}\frac{x^n}{n}
= x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \cdots.
$$

Its term magnitudes $b_n = \frac{x^n}{n}$ satisfy $\frac{b_{n+1}}{b_n} = x\,\frac{n}{n+1} < 1$ and $b_n \to 0$, so the alternating-series hypotheses hold for every $N \ge 1$. At $x = 0.5$, the four-term partial sum $S_4$ and first omitted term $b_5$ are

$$
\begin{aligned}
S_4 &= 0.5 - \frac{0.5^2}{2} + \frac{0.5^3}{3} - \frac{0.5^4}{4}
= \frac{1}{2} - \frac{1}{8} + \frac{1}{24} - \frac{1}{64} = \frac{77}{192} \approx 0.401042, \\
b_5 &= \frac{0.5^5}{5} = \frac{1}{160} = 0.00625.
\end{aligned}
$$

Because the fifth term $+b_5$ is positive, the exact value $\ln 1.5 \approx 0.405465$ lies in the bracket $[S_4,\, S_4 + b_5] = [0.401042,\, 0.407292]$. The actual error $\ln 1.5 - S_4 \approx 0.004423$ is positive and strictly smaller than the guaranteed bound $0.00625$.

## Choosing an order

For the same logarithm series at $x = 0.5$, suppose we require a first-omitted-term certificate of at most $0.0001$:

$$
b_{N+1} = \frac{0.5^{N+1}}{N + 1} \le 0.0001.
$$

Testing consecutive integers verifies the minimal sufficient count $N$:

$$
\begin{aligned}
N = 8: &\quad b_9 = \frac{0.5^9}{9} \approx 0.000217 > 0.0001 \quad (\text{too large}), \\
N = 9: &\quad b_{10} = \frac{0.5^{10}}{10} = 9.765625 \times 10^{-5} \le 0.0001 \quad (\text{sufficient}).
\end{aligned}
$$

Nine included terms ($n = 1, \ldots, 9$) therefore supply the first alternating certificate meeting $0.0001$. The actual error for $N = 8$ could conceivably be smaller than $0.0001$; the specification asks for the first index certified by the bound, not the unknown smallest index where the true error drops below the threshold.

At the endpoint $x = 1$, the same expansion approximates $\ln 2$ with $b_{N+1} = \frac{1}{N + 1}$. Requiring $\frac{1}{N+1} \le 0.01$ forces

$$
N + 1 \ge 100 \implies N \ge 99.
$$

This slow $O(1/N)$ convergence contrasts sharply with the rapid geometric factor $0.5^n$ at $x = 0.5$. A series may converge at a boundary point yet demand far more terms for practical accuracy there: convergence and computational efficiency are separate properties.

For $\arctan x$, integrating the geometric series $\frac{1}{1+t^2} = \sum_{n=0}^\infty (-1)^n t^{2n}$ term by term inside $|x| < 1$ yields the alternating odd-power series (which also converges at $|x| = 1$):

$$
\arctan x = \sum_{n=0}^\infty (-1)^n \frac{x^{2n+1}}{2n + 1}
= x - \frac{x^3}{3} + \frac{x^5}{5} - \frac{x^7}{7} + \cdots.
$$

At $x = 0.5$, summing the first three nonzero terms ($n = 0, 1, 2$, degree $5$) and isolating the first omitted term ($n = 3$, degree $7$) gives

$$
\begin{aligned}
T_3 &= 0.5 - \frac{0.5^3}{3} + \frac{0.5^5}{5} = \frac{223}{480} \approx 0.464583, \\
\bigl|\arctan(0.5) - T_3\bigr| &\le \frac{0.5^7}{7} \approx 0.001116.
\end{aligned}
$$

Because the omitted term $-\frac{0.5^7}{7}$ is negative, $T_3$ overestimates $\arctan(0.5) \approx 0.463648$; the actual remainder $-0.000935$ is negative and within magnitude $0.001116$. Notice that the exponent $7$ and denominator $7$ stay paired because the series contains only odd powers: counting three nonzero terms reaches degree $5$, not degree $3$.

## Worked example

Evaluate the four-term logarithm approximation to $\ln 1.5$ at $x = 0.5$ using exact fractions before rounding:

$$
\begin{aligned}
S_4 &= \frac{1}{2} - \frac{1}{8} + \frac{1}{24} - \frac{1}{64} = \frac{77}{192} \approx 0.401042, \\
S_5 &= S_4 + \frac{1}{160} = \frac{77}{192} + \frac{1}{160} = \frac{391}{960} \approx 0.407292, \\
S_4 < \ln 1.5 < S_5, &\qquad 0 < \ln 1.5 - S_4 \approx 0.004423 < 0.00625 = \frac{1}{160}.
\end{aligned}
$$

Since the signs begin positive and four terms end on a negative term, the omitted fifth term $+\frac{1}{160}$ is positive, proving that $S_4$ underestimates $\ln 1.5$. The enclosing interval has width $0.00625$, and the actual error $0.004423$ falls inside it. This reasoning delivers a sign, a deterministic magnitude guarantee and an explicit partial-sum convention; writing only "approximately $0.4$" omits all three.

## Common mistakes and checks

Do not apply the first-omitted-term bound to a positive series unless another theorem justifies it: in a positive geometric tail $\sum_{n=N+1}^\infty r^n = \frac{r^{N+1}}{1-r}$, every omitted term adds constructively, so the first omitted term $r^{N+1}$ alone understates the error by the factor $\frac{1}{1-r}$. Do not claim that every alternating series converges: constant magnitudes violate $b_n \to 0$, and non-monotone magnitudes require a separate analysis.

Retain enough intermediate digits that rounding error stays well below the requested certificate. If a truncation bound is $0.0001$, rounding the partial sum to one decimal place destroys the certificate's utility. Always distinguish the actual error (which requires knowing the exact target or a higher-precision reference) from the theoretical bound (which is available even when the exact target is unknown).

## Limits of this lesson

The logarithm and arctangent examples are synthetic numerical tasks. They do not establish measurement accuracy or an experimental uncertainty distribution. The lesson does not prove the Riemann rearrangement theorem or analyze every oscillating series. Public practice evaluates selected values and interpretations, not a written proof. Original content has substantial AI assistance and retains partial, unreviewed and formative-only status.
