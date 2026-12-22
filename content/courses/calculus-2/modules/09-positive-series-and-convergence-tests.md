# Positive series and convergence tests

## Learning objectives

1. Distinguish a sequence limit from convergence of its infinite series.
2. Choose geometric, power, comparison, integral or ratio tests with their hypotheses.
3. Bound a positive-series tail and select a sufficient truncation length.

## Terms and partial sums answer different questions

A sequence $\{a_n\}_{n=1}^\infty$ is an ordered list of numbers. Its infinite series is defined through the sequence of finite partial sums $S_N = \sum_{n=1}^N a_n$, and converges to $S$ if and only if $\lim_{N \to \infty} S_N = S$ exists as a finite real number:

$$
S = \sum_{n=1}^\infty a_n = \lim_{N \to \infty} S_N,
\qquad
S_N = \sum_{n=1}^N a_n.
$$

Because each term satisfies $a_N = S_N - S_{N-1}$, convergence $S_N \to S$ forces $\lim_{N \to \infty} a_N = S - S = 0$. Therefore, if $\lim_{n \to \infty} a_n \ne 0$ (or does not exist), the series diverges immediately (the **$n$th-term divergence test**). The converse fails: terms tending to zero are necessary, but not sufficient.

The harmonic terms $a_n = 1/n$ tend to zero, yet the harmonic series diverges. Partition the partial sum $S_{2^m}$ into dyadic blocks from $n = 2^{k-1} + 1$ through $n = 2^k$: each block contains $2^{k-1}$ terms, every term in that block is at least $1/2^k$, and hence each block contributes at least $2^{k-1} \cdot \frac{1}{2^k} = \frac{1}{2}$:

$$
\begin{aligned}
S_{2^m} = \sum_{n=1}^{2^m} \frac{1}{n}
&= 1 + \frac{1}{2} + \sum_{k=2}^m \left(\sum_{n=2^{k-1}+1}^{2^k} \frac{1}{n}\right) \\
&\ge 1 + \frac{1}{2} + \sum_{k=2}^m \left(2^{k-1}\cdot\frac{1}{2^k}\right)
= 1 + \frac{m}{2} \longrightarrow +\infty.
\end{aligned}
$$

Infinitely many blocks of size at least $1/2$ cannot sum to a finite number. This grouping supplies a structural proof of divergence rather than merely invoking a test label.

For nonnegative terms ($a_n \ge 0$), partial sums are monotonically nondecreasing: $S_1 \le S_2 \le S_3 \le \cdots$. By the monotone convergence theorem, a nonnegative series converges if and only if its partial sums are bounded above. That monotonicity explains why comparison inequalities work cleanly for positive series: if $0 \le a_n \le b_n$ for all $n \ge N_0$, then $\sum b_n < \infty \implies \sum a_n < \infty$, and $\sum a_n = \infty \implies \sum b_n = \infty$. Negative or alternating terms require extra care because monotonicity no longer applies directly to their partial sums.

## Geometric series and exact tails

For the geometric series $\sum_{n=0}^\infty r^n$ with $r \ne 1$, the partial sum through index $N$ ($N + 1$ terms) and its infinite limit for $|r| < 1$ are

$$
S_N = \sum_{n=0}^N r^n = \frac{1 - r^{N+1}}{1 - r},
\qquad
S = \sum_{n=0}^\infty r^n = \frac{1}{1 - r} \quad (|r| < 1),
\qquad
R_N = S - S_N = \frac{r^{N+1}}{1 - r}.
$$

For $r = 0.4$ and $N = 3$ (indices $0, 1, 2, 3$, four included terms):

$$
\begin{aligned}
S_3 &= 1 + 0.4 + 0.16 + 0.064 = 1.624, \\
S &= \frac{1}{1 - 0.4} = \frac{5}{3} \approx 1.666667, \\
R_3 &= \frac{0.4^4}{1 - 0.4} = \frac{0.0256}{0.6} \approx 0.042667.
\end{aligned}
$$

Indexing is part of the answer. A sum starting at $n = 1$ omits the constant term $r^0 = 1$, and "four terms" for a zero-indexed series means indices $n = 0$ through $3$, not $0$ through $4$. At $r = 1$, every term equals $1$ and $S_N = N + 1 \to \infty$; at $r = -1$, terms alternate between $1$ and $-1$ without approaching zero, so the partial sums oscillate between $1$ and $0$ and the series still diverges. Having both signs is not sufficient for convergence.

For the synthetic geometric accumulation with $r = 0.4$, requiring the tail after index $N$ to satisfy $R_N \le 0.001$ yields the inequality

$$
\frac{0.4^{N+1}}{0.6} \le 0.001
\iff 0.4^{N+1} \le 0.0006.
$$

Testing consecutive indices brackets the minimal threshold directly:

$$
\begin{aligned}
N = 7: &\quad R_7 = \frac{0.4^8}{0.6} \approx 0.001092 > 0.001 \quad (\text{too large}), \\
N = 8: &\quad R_8 = \frac{0.4^9}{0.6} \approx 0.000437 \le 0.001 \quad (\text{sufficient}).
\end{aligned}
$$

Thus keeping indices $n = 0$ through $N = 8$ — nine terms in all — is the smallest truncation guaranteeing this exact tail bound. Checking both the selected index $N$ and its predecessor $N - 1$ verifies minimality.

## Power series of numbers and comparison

The numerical $p$-series $\sum_{n=1}^\infty \frac{1}{n^p}$ converges if and only if $p > 1$. When $f(x)$ is positive, continuous and decreasing on $[N, \infty)$ with $a_n = f(n)$, comparing the tail sum with lower and upper Riemann rectangles yields the **integral test remainder sandwich**:

$$
\int_{N+1}^\infty f(x)\,dx \le \sum_{n=N+1}^\infty a_n \le \int_N^\infty f(x)\,dx.
$$

At $p = 2$, taking $f(x) = x^{-2}$ bounds the remaining tail after $N$ terms without needing the exact infinite sum $\pi^2/6$:

$$
\frac{1}{N + 1} = \int_{N+1}^\infty x^{-2}\,dx
\le \sum_{n=N+1}^\infty \frac{1}{n^2}
\le \int_N^\infty x^{-2}\,dx = \frac{1}{N}.
$$

For $N = 100$, the guaranteed upper bound is $\frac{1}{100} = 0.01$. If the specification states "at most $0.01$," $N = 100$ is sufficient; if it required strictly less than $0.01$, this upper bound alone would indicate choosing $N > 100$. Always distinguish strict versus non-strict tolerances and an upper bound versus the exact tail.

For $a_n = \frac{1}{n^2 + n}$, direct comparison $0 < \frac{1}{n^2 + n} < \frac{1}{n^2}$ proves convergence immediately. Partial fractions yields a stronger exact formula through telescoping cancellation:

$$
\begin{aligned}
a_n &= \frac{1}{n(n+1)} = \frac{1}{n} - \frac{1}{n+1}, \\
S_N &= \sum_{n=1}^N \left(\frac{1}{n} - \frac{1}{n+1}\right) = 1 - \frac{1}{N+1} \longrightarrow 1, \\
R_N &= 1 - S_N = \frac{1}{N + 1}.
\end{aligned}
$$

Recognizing a telescoping structure supplies both the exact sum $1$ and the exact remainder $\frac{1}{N+1}$ rather than a loose estimate.

## Ratio tests and inconclusive outcomes

For a series whose terms are eventually nonzero, evaluate the limiting consecutive-term ratio $L = \lim_{n \to \infty} \left|\frac{a_{n+1}}{a_n}\right|$ when it exists:

$$
L = \lim_{n \to \infty} \left|\frac{a_{n+1}}{a_n}\right|:
\qquad
\begin{cases}
L < 1 &\implies \text{converges absolutely}, \\
L > 1 &\implies \text{diverges}, \\
L = 1 &\implies \text{inconclusive}.
\end{cases}
$$

When $L > 1$, the term magnitudes eventually grow and cannot approach zero. When $L = 1$, the test provides no decision: both the divergent harmonic series $\sum \frac{1}{n}$ and the convergent $p$-series $\sum \frac{1}{n^2}$ satisfy $L = 1$.

For factorial and geometric–polynomial combinations, the ratio test decides convergence cleanly:

$$
\begin{aligned}
a_n = \frac{3^n}{n!}: &\quad \frac{a_{n+1}}{a_n} = \frac{3^{n+1}/(n+1)!}{3^n/n!} = \frac{3}{n + 1} \longrightarrow 0 < 1 \quad (\text{converges}), \\
a_n = \frac{n}{2^n}: &\quad \frac{a_{n+1}}{a_n} = \frac{(n+1)/2^{n+1}}{n/2^n} = \frac{n + 1}{2n} \longrightarrow \frac{1}{2} < 1 \quad (\text{converges}).
\end{aligned}
$$

In $3^n/n!$, the first two ratios ($3/1$ and $3/2$) exceed $1$; the ratio test depends only on the eventual tail behavior as $n \to \infty$. Likewise, modifying finitely many initial terms alters the sum but never converts a convergent tail into a divergent one.

## Worked example

Suppose a constructed repeated contribution is $a_n = 0.4^n$ starting at $n = 0$. Adding the first four terms ($n = 0, 1, 2, 3$) gives $S_3 = 1 + 0.4 + 0.16 + 0.064 = 1.624$, with exact remainder $R_3 = \frac{0.4^4}{0.6} \approx 0.042667$. For a tighter tolerance of $0.001$, compare the consecutive tail certificates $R_7 \approx 0.001092$ and $R_8 \approx 0.000437$: they straddle $0.001$. Retain terms through index $N = 8$, corresponding to nine contributions ($n = 0, \ldots, 8$). Unlike a statistical measurement uncertainty, this remainder comes purely from the specified geometric mathematical model; any unmodeled drift in the ratio would require a separate error analysis.

## Common mistakes and checks

Do not conclude convergence from $\lim_{n \to \infty} a_n = 0$ or from a finite calculator sum. Do not treat a ratio limit $L = 1$ as proof of divergence. When applying the integral test, verify positivity, continuity and eventual monotonicity, and keep track of the $N$ (upper bound) versus $N + 1$ (lower bound) limits. Compare quantities with matching signs; inequalities can reverse when negative terms enter.

## Limits of this lesson

All accumulations are synthetic, and the tests cover selected standard series. Convergence establishes existence of a mathematical sum, not an experimental process continuing indefinitely or a biological mechanism. Practice checks numbers and test choices rather than grading proof quality. Original explanations were developed with substantial AI assistance, with no imported third-party text. This package remains partial, unreviewed and formative-only.
