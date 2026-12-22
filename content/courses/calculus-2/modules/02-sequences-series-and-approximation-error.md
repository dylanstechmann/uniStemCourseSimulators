# Sequences, series, and approximation error

A sequence is an ordered list of terms $a_0, a_1, a_2, \ldots$. A series asks what happens when those terms are added. Its $N$th partial sum is $S_N = \sum_{n=0}^N a_n$, and the infinite series converges to a finite sum $S$ if and only if the sequence of partial sums converges:

$$
S = \sum_{n=0}^\infty a_n = \lim_{N \to \infty} S_N,
\qquad
S_N = \sum_{n=0}^N a_n.
$$

Because $a_N = S_N - S_{N-1}$, convergence $S_N \to S$ forces $a_N \to S - S = 0$. The terms themselves must therefore approach zero for a series to converge, but this necessary condition is not sufficient: the harmonic terms $a_n = 1/n$ tend to zero while their partial sums grow without bound. Grouping terms in dyadic blocks of length $2^{k-1}$ makes the divergence explicit:

$$
\begin{aligned}
S_{2^m} = \sum_{n=1}^{2^m} \frac{1}{n}
&= 1 + \frac{1}{2} + \left(\frac{1}{3} + \frac{1}{4}\right) + \left(\frac{1}{5} + \cdots + \frac{1}{8}\right) + \cdots + \sum_{n=2^{m-1}+1}^{2^m} \frac{1}{n} \\
&\ge 1 + \frac{1}{2} + 2\cdot\frac{1}{4} + 4\cdot\frac{1}{8} + \cdots + 2^{m-1}\cdot\frac{1}{2^m}
= 1 + \frac{m}{2} \longrightarrow \infty.
\end{aligned}
$$

## A geometric series has an exact tail

For a geometric series with first term $1$ and ratio $r \ne 1$, multiplying the partial sum $S_N = 1 + r + r^2 + \cdots + r^N$ by $r$ and subtracting telescopes every interior term:

$$
\begin{aligned}
S_N - r S_N &= \bigl(1 + r + r^2 + \cdots + r^N\bigr) - \bigl(r + r^2 + \cdots + r^N + r^{N+1}\bigr) = 1 - r^{N+1}, \\
S_N &= \sum_{n=0}^N r^n = \frac{1 - r^{N+1}}{1 - r} \qquad (r \ne 1).
\end{aligned}
$$

When $|r| < 1$, the omitted power $r^{N+1} \to 0$ as $N \to \infty$, so $S_N \to \frac{1}{1 - r}$. The tail after including terms through index $N$ is exact and equals the sum of all omitted powers:

$$
R_N = S - S_N = \sum_{n=N+1}^\infty r^n = \frac{r^{N+1}}{1 - r},
\qquad
|R_N| = \frac{|r|^{N+1}}{|1 - r|} \qquad (|r| < 1).
$$

For a negative ratio $r \in (-1, 0)$, the tail alternates in sign with magnitude $|r|^{N+1}/|1-r|$. A small next term $r^{N+1}$ is not itself the full error: dividing by $1 - r$ accounts for all later terms.

Set $r = 0.2$. The infinite sum is $S = \frac{1}{1 - 0.2} = 1.25$. Keeping terms through $n = 2$ ($3$ terms) gives

$$
S_2 = 1 + 0.2 + 0.04 = 1.24,
\qquad
R_2 = \frac{0.2^3}{1 - 0.2} = \frac{0.008}{0.8} = 0.01,
$$

so $S_2 + R_2 = 1.24 + 0.01 = 1.25$ and the approximation is low by precisely $0.01$. This geometric-series remainder formula applies because the omitted terms continue with the same ratio; it is not a universal error bound for arbitrary approximations.

For $r = 0.4$, the partial sum through $n = 3$ ($4$ terms) and its exact tail are

$$
S_3 = 1 + 0.4 + 0.16 + 0.064 = 1.624,
\qquad
S = \frac{1}{1 - 0.4} = \frac{5}{3},
\qquad
R_3 = \frac{0.4^4}{1 - 0.4} = \frac{0.0256}{0.6} = \frac{16}{375} \approx 0.042667.
$$

If a calculation requires absolute error at most $0.001$, four terms are insufficient; solve $\frac{0.4^{N+1}}{0.6} \le 0.001$ and continue until the exact tail bound falls below the stated tolerance. State whether the final retained index is $N$ or whether $N$ denotes the number of terms, since for a series starting at $n = 0$ those conventions differ by one.

## A series test needs its hypotheses

The $n$th-term divergence test ($\lim_{n \to \infty} a_n \ne 0 \implies \sum a_n$ diverges) can reject a divergent series immediately. Passing the check $a_n \to 0$ does not decide convergence, as the harmonic series shows. For positive terms, the $p$-series criterion states

$$
\sum_{n=1}^\infty \frac{1}{n^p} \quad
\begin{cases}
\text{converges}, & p > 1, \\
\text{diverges}, & p \le 1.
\end{cases}
$$

Other tests answer other structural questions: a direct comparison $0 \le a_n \le b_n$ requires a valid inequality on a tail, a ratio limit $L = \lim_{n \to \infty} \left|\frac{a_{n+1}}{a_n}\right| < 1$ controls a tail geometrically, and $L = 1$ is inconclusive. Later readings develop positive, alternating and power-series tests with their assumptions and endpoint checks.

Convergence is a statement about the infinite tail. Changing finitely many terms can change the sum $S$ but not whether the series converges. A finite partial sum $S_N$ is always computable; its existence says nothing by itself about $\lim_{N \to \infty} S_N$.

## Taylor approximation has a different error argument

A Taylor polynomial is another finite sum, but its error is generally controlled by a Taylor remainder theorem rather than by the geometric-tail formula. For $f(x) = e^x$ near $a = 0$, the quadratic polynomial is $P_2(x) = 1 + x + \frac{x^2}{2}$, which gives $P_2(0.5) = 1 + 0.5 + \frac{0.25}{2} = 1.625$. By Taylor's theorem, there exists $\xi \in (0, 0.5)$ such that $R_2(0.5) = f(0.5) - P_2(0.5) = \frac{f'''(\xi)}{3!}(0.5)^3$. On $[0, 0.5]$, the third derivative satisfies $0 < e^\xi \le e^{0.5} \approx 1.64872$, so the Lagrange remainder bound is

$$
\begin{aligned}
|R_2(0.5)|
&= \left|e^{0.5} - P_2(0.5)\right|
= \frac{e^\xi}{3!}\,(0.5)^3 \\
&\le e^{0.5}\,\frac{0.5^3}{3!}
= \frac{e^{0.5}}{48} \approx 0.03435 < 0.0344.
\end{aligned}
$$

The actual error $e^{0.5} - 1.625 \approx 0.023721$ lies strictly inside that bound ($0 < 0.023721 < 0.03435 < 0.0344$). The bound guarantees an interval containing the error; it does not say that the error equals the upper limit. A valid remainder claim names the degree, interval and derivative bound. The later Taylor lessons provide other estimates, including error integrated over an interval.

When reporting a truncated sum, identify the terms kept, give the value and the error bound, and state the interval or convergence conditions that justify it. These examples are mathematical constructions: an error bound for the stated function does not cover data noise, a different model or unrepresented behavior.
