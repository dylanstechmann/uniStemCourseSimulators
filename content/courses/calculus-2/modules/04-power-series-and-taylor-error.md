# Power series and Taylor error

A Taylor polynomial builds a local model from the value and derivatives of a function at a chosen center $a$:

$$
P_n(x) = \sum_{k=0}^n \frac{f^{(k)}(a)}{k!}(x - a)^k
= f(a) + f'(a)(x - a) + \frac{f''(a)}{2!}(x - a)^2 + \cdots + \frac{f^{(n)}(a)}{n!}(x - a)^n.
$$

The degree $n$ tells how many derivative orders are retained; a remainder theorem then bounds what was left out. This is different from checking a few decimal digits or assuming that the next term equals the entire error.

## Build a polynomial at zero

For $f(x) = e^x$, every derivative equals $e^x$, so $f^{(k)}(0) = e^0 = 1$ for every $k \ge 0$. The degree-two Maclaurin (center $a = 0$) polynomial is

$$
P_2(x) = 1 + x + \frac{x^2}{2!}= 1 + x + \frac{x^2}{2}.
$$

At $x = 0.2$, the polynomial evaluation and exact value compare as

$$
\begin{aligned}
P_2(0.2) &= 1 + 0.2 + \frac{0.2^2}{2} = 1 + 0.2 + 0.02 = 1.22, \\
e^{0.2} &\approx 1.2214028, \\
\left|e^{0.2} - P_2(0.2)\right| &\approx 0.0014028.
\end{aligned}
$$

This difference is small for $x = 0.2$, but a decimal comparison alone does not certify a guaranteed accuracy across an interval.

## Attach a Lagrange error bound

Suppose $f$ is $(n+1)$-times continuously differentiable on the closed interval $I$ connecting the center $a$ and the input $x$. Taylor's theorem states that the remainder $R_n(x) = f(x) - P_n(x)$ takes the Lagrange form for some unknown interior point $\xi$ between $a$ and $x$:

$$
R_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}(x - a)^{n+1}.
$$

If $\left|f^{(n+1)}(t)\right| \le M$ for every $t$ between $a$ and $x$, taking magnitudes produces the guaranteed Lagrange error bound:

$$
\left|R_n(x)\right| \le M\,\frac{|x - a|^{n+1}}{(n+1)!},
\qquad
M \ge \sup_{t \in I} \left|f^{(n+1)}(t)\right|.
$$

For $f(x) = e^x$ on $[0, 0.2]$, the third derivative $f'''(t) = e^t$ is positive and increasing, so its maximum on $[0, 0.2]$ is $M = e^{0.2}$:

$$
\left|R_2(0.2)\right| \le e^{0.2}\,\frac{0.2^3}{3!} = \frac{0.008\,e^{0.2}}{6} \approx 0.0016285 < 0.00163.
$$

The actual error $0.0014028$ lies safely below this guaranteed upper limit. At $x = 0.5$, the same polynomial gives $P_2(0.5) = 1 + 0.5 + \frac{0.25}{2} = 1.625$ with actual error $e^{0.5} - 1.625 \approx 0.0237213$, while the valid bound on $[0, 0.5]$ uses $M = e^{0.5}$:

$$
\left|R_2(0.5)\right| \le e^{0.5}\,\frac{0.5^3}{3!} = \frac{e^{0.5}}{48} \approx 0.034348 < 0.0344.
$$

The larger distance $|x - a| = 0.5$ increases both the cubic factor $|x - a|^3$ and the derivative envelope $M = e^{0.5}$, requiring a larger bound here.

The interval matters because $M$ must bound the derivative everywhere between $a$ and $x$, not only at the center or one endpoint. The factorial $(n+1)!$ and distance power $|x-a|^{n+1}$ both depend on the polynomial degree. To meet a prescribed absolute tolerance $\tau$, compute a valid bound and raise the degree $n$ or shrink the interval until $M\frac{|x-a|^{n+1}}{(n+1)!} \le \tau$. If no suitable derivative bound $M$ is known, the displayed certificate has not been established.

## Finite polynomials and infinite series

A Taylor polynomial $P_n(x)$ is a finite expression and can be evaluated whether or not the associated infinite Taylor series $\sum_{k=0}^\infty \frac{f^{(k)}(a)}{k!}(x - a)^k$ converges at $x$. Even when the infinite series converges, establishing that $\lim_{n \to \infty} R_n(x) = 0$ — so that the partial sums approach $f(x)$ itself — requires a separate convergence argument. For $f(x) = e^x$, the ratio of successive terms satisfies

$$
\lim_{n \to \infty} \left|\frac{x^{n+1}/(n+1)!}{x^n / n!}\right| = \lim_{n \to \infty} \frac{|x|}{n+1} = 0 < 1 \qquad (\forall x \in \mathbb{R}),
$$

and $\left|R_n(x)\right| \le e^{|x|}\frac{|x|^{n+1}}{(n+1)!} \to 0$, so $e^x = \sum_{n=0}^\infty \frac{x^n}{n!}$ for every real $x$. Other power series $\sum_{n=0}^\infty c_n(x - a)^n$ have a finite radius of convergence $R$ (converging absolutely for $|x - a| < R$ and diverging for $|x - a| > R$), and their endpoints $x = a \pm R$ need separate tests; the later power-series lesson develops those questions.

A geometric tail formula applies only when the omitted terms share a fixed ratio. A Taylor Lagrange bound instead uses a derivative over an interval. Alternating-series bounds and integrated Taylor remainders use their own assumptions. Name the theorem that supports an error claim rather than borrowing a formula because the terms appear to shrink.

## Reporting an approximation

State the center $a$, degree $n$ and input $x$, then report the polynomial value $P_n(x)$ and a justified error bound. Distinguish actual error $|f(x) - P_n(x)|$, which compares with the exact value, from a guaranteed bound, which may be larger. If units are present, keep them attached to the modeled quantity; the independent variable's units must be consistent with the derivatives. These examples use a constructed mathematical function and say nothing about measurement noise or a separate model's accuracy.
