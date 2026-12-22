# Limits of series operations and Taylor representation

The power-series reading permits termwise operations on justified interior intervals. The Taylor reading warns that smoothness alone does not guarantee representation by a Taylor series. This original extension supplies explicit bounds and counterexamples so those qualifications can be checked. It selects elementary examples relevant to calculus operations; it is not a replacement for a real-analysis course. All functions and numerical targets are synthetic mathematical exercises.

## Pointwise and uniform claims quantify differently

For a sequence of functions $\{f_n\}$ on a domain $D$, **pointwise convergence** and **uniform convergence** reverse the order of quantifiers between the point $x$ and the threshold index $N$:

$$
\begin{aligned}
\text{Pointwise convergence on } D:\quad &
\forall x \in D,\; \forall \varepsilon > 0,\; \exists N(\varepsilon, x) \;\text{ such that }\; n \ge N \implies \bigl|f_n(x) - f(x)\bigr| < \varepsilon, \\
\text{Uniform convergence on } D:\quad &
\forall \varepsilon > 0,\; \exists N(\varepsilon) \;\text{ such that }\; n \ge N \implies \sup_{x \in D} \bigl|f_n(x) - f(x)\bigr| < \varepsilon.
\end{aligned}
$$

Consider $f_n(x) = x^n$ on $[0, 1]$. For every fixed $x \in [0, 1)$, $x^n \to 0$, whereas $f_n(1) = 1^n = 1$ for every $n$. The pointwise limit is therefore discontinuous at the right endpoint:

$$
f(x) = \lim_{n \to \infty} x^n =
\begin{cases}
0, & 0 \le x < 1, \\
1, & x = 1,
\end{cases}
\qquad
\sup_{x \in [0, 1]} \bigl|f_n(x) - f(x)\bigr| = \sup_{0 \le x < 1} x^n = 1 \quad (\forall n \ge 1).
$$

Because points arbitrarily close to $1$ from below keep $x^n$ arbitrarily close to $1$ for any fixed $n$, the supremum error remains $1$ for every $n$ — even though that supremum is never attained at an interior point — so convergence on $[0, 1]$ is **not** uniform.

Restricting to a compact subinterval $[0, r]$ with fixed $0 \le r < 1$ eliminates the endpoint obstruction: the pointwise limit is $0$ everywhere on $[0, r]$, and the supremum error vanishes geometrically:

$$
\sup_{x \in [0, r]} \bigl|x^n - 0\bigr| = r^n \longrightarrow 0 \qquad (0 \le r < 1).
$$

At $r = \frac{1}{2}$ and $n = 10$, the uniform certificate is

$$
2^{-10} = \frac{1}{1024} = 9.765625 \times 10^{-4} < 0.001,
\qquad
\text{while } 2^{-9} = \frac{1}{512} \approx 1.953 \times 10^{-3} > 0.001,
$$

showing that $n = 10$ is the smallest positive integer exponent forcing the supremum error strictly below $0.001$. An interval's endpoint belongs to the theorem's hypotheses, not to a cosmetic plotting choice.

Even without uniform convergence on $[0, 1]$, integrating $f_n(x) = x^n$ term by term still matches the integral of the pointwise limit:

$$
\lim_{n \to \infty} \int_0^1 x^n\,dx = \lim_{n \to \infty} \frac{1}{n + 1} = 0 = \int_0^1 f(x)\,dx.
$$

Uniform convergence on a compact interval is a **sufficient** condition to justify interchanging limit and integral, not a necessary condition in every example. Never mistake failure of a sufficient condition for proof that the interchange itself fails.

## Pointwise convergence alone can still fail for integrals

To show that pointwise convergence alone cannot protect integration, define a continuous triangular tent $h_n(x)$ on $[0, 1]$ for every integer $n \ge 2$:

$$
h_n(x) =
\begin{cases}
n^2 x, & 0 \le x \le \dfrac{1}{n}, \\[6pt]
n(2 - nx), & \dfrac{1}{n} \le x \le \dfrac{2}{n}, \\[6pt]
0, & \dfrac{2}{n} < x \le 1.
\end{cases}
$$

The two linear ramps meet continuously at $x = \frac{1}{n}$ with peak height $h_n\!\left(\frac{1}{n}\right) = n$, forming a triangle of base $\frac{2}{n}$ and constant area $1$:

$$
\int_0^1 h_n(x)\,dx
= \int_0^{1/n} n^2 x\,dx + \int_{1/n}^{2/n} n(2 - nx)\,dx
= \frac{1}{2} + \frac{1}{2} = 1 \qquad (\forall n \ge 2).
$$

Yet for every fixed $x > 0$, choosing $n > \frac{2}{x}$ guarantees $h_n(x) = 0$, while $h_n(0) = 0$ for all $n$. Hence $\lim_{n \to \infty} h_n(x) = 0$ at every single point of $[0, 1]$, breaking the limit–integral interchange:

$$
\lim_{n \to \infty} \int_0^1 h_n(x)\,dx = 1
\;\ne\;
0 = \int_0^1 \left(\lim_{n \to \infty} h_n(x)\right) dx.
$$

At $n = 5$, the peak height is $5$ and the base width is $\frac{2}{5} = 0.4$, while the integral stays exactly $1$. A fixed sampling or plotting grid can eventually skip the narrowing spike altogether, making a graph or naive numerical quadrature severely misleading. This counterexample uses only continuous piecewise-linear functions and elementary area; it shows precisely what pointwise convergence leaves uncontrolled — the location, width and height of the peak can drift with $n$.

## A uniform tail bound for a power series

Consider the power series $S(x) = \sum_{n=1}^\infty \frac{x^n}{n^2}$ on $[0, 1]$. For every $x \in [0, 1]$, each term satisfies $0 \le \frac{x^n}{n^2} \le \frac{1}{n^2}$. By comparison with the integral tail of $t^{-2}$, the remainder after index $N$ obeys a point-independent uniform bound throughout $[0, 1]$:

$$
\sup_{0 \le x \le 1} \left|\sum_{n > N} \frac{x^n}{n^2}\right|
\le \sum_{n > N} \frac{1}{n^2}
\le \int_N^\infty \frac{dt}{t^2}
= \frac{1}{N}.
$$

Because $\frac{1}{N} \to 0$ independently of $x$, this certifies uniform convergence all the way through the endpoint $x = 1$ (an instance of the Weierstrass $M$-test). At $N = 100$, the uniform certificate is $\frac{1}{100} = 0.01$ — an upper bound, not a claim that the actual tail equals $0.01$.

Now examine the formally differentiated series:

$$
\sum_{n=1}^\infty \frac{x^{n-1}}{n}
=
\begin{cases}
1, & x = 0, \\[4pt]
-\dfrac{\ln(1 - x)}{x}, & 0 < |x| < 1.
\end{cases}
$$

At the interior point $x = \frac{1}{2}$, this derivative series evaluates to $-\frac{\ln(1/2)}{1/2} = 2\ln 2 \approx 1.3863$. At the right endpoint $x = 1$, however, it becomes the divergent harmonic series $\sum_{n=1}^\infty \frac{1}{n} = +\infty$. Uniform convergence of the original series on $[0, 1]$ therefore guarantees neither uniform convergence of the derivative series nor a finite endpoint derivative. Termwise differentiation demands its own uniform-convergence hypothesis on the derivative series, separate from termwise integration.

## Smooth does not mean equal to a Taylor series

Infinitely many derivatives at a center do not by themselves force a function to equal its Taylor series on any open neighborhood. Define the flat bump function

$$
F(x) =
\begin{cases}
e^{-1/x^2}, & x \ne 0, \\
0, & x = 0.
\end{cases}
$$

Away from zero, repeated differentiation produces $F^{(m)}(x) = P_m\!\left(\frac{1}{x}\right) e^{-1/x^2}$ for a polynomial $P_m$. Setting $u = \frac{1}{x^2} \to +\infty$ as $x \to 0$ and selecting any integer $k > \frac{m}{2}$ gives the exponential-dominance bound

$$
e^u = \sum_{j=0}^\infty \frac{u^j}{j!} \ge \frac{u^k}{k!}
\implies
0 \le u^{m/2} e^{-u} \le k!\, u^{m/2 - k} \longrightarrow 0 \qquad (u \to +\infty).
$$

By induction on the difference quotient $\frac{F^{(m)}(h) - 0}{h}$ (which merely introduces one extra power of $1/h$), every derivative at the origin exists and vanishes identically:

$$
F^{(m)}(0) = 0 \quad (\forall m \ge 0)
\implies
\sum_{m=0}^\infty \frac{F^{(m)}(0)}{m!}\,x^m \equiv 0,
\qquad \text{yet } F\!\left(\frac{1}{2}\right) = e^{-4} \approx 0.0183156 > 0.
$$

Every Maclaurin polynomial of $F$ is the zero polynomial, and its Maclaurin series converges everywhere — to $0$, not to $F(x)$ for any $x \ne 0$.

This counterexample does not contradict finite-order Taylor's theorem. For any fixed order $n$, Taylor's theorem guarantees $|F(x) - P_n(x)| \le \frac{M_{n+1}}{(n+1)!}|x|^{n+1}$ on an interval, where the derivative envelope $M_{n+1} = \sup |F^{(n+1)}|$ depends on $n$; here $M_{n+1}$ grows fast enough with $n$ that the remainder does not shrink to zero as $n \to \infty$. A finite remainder certificate and an infinite Taylor-series representation claim are logically distinct statements.

## Evidence and scope

Retain a domain, quantifier and bound ledger before interchanging limits, integrals or derivatives. The [MIT OCW 18.01SC Fall 2010 Taylor-series scope](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-5-exploring-the-infinite/part-b-taylor-series/) motivates explicit approximation/operation conditions; these original selected counterexamples deepen the local qualification without claiming a full analysis curriculum. No source proof, problem or text is imported. Content is AI-assisted, partial and unreviewed; general function-series theory, measured workload and qualified mathematical review remain open.
