# Taylor polynomials and integrated error

## Learning objectives

1. Build Taylor polynomials with the correct center, factorial and degree.
2. Compare Lagrange and alternating-series bounds with actual approximation errors.
3. Carry a pointwise remainder into an accumulated integral and select a sufficient order.

## Coefficients from local derivatives

The degree-$n$ Taylor polynomial of $f$ centered at $a$ matches $f$ and its derivatives through order $n$ at $x = a$:

$$
P_n(x) = \sum_{j=0}^n \frac{f^{(j)}(a)}{j!}(x - a)^j.
$$

Degree and number of nonzero terms are distinct. A cubic exponential polynomial $P_3$ has four nonzero terms ($j = 0, 1, 2, 3$), whereas a degree-five sine polynomial $P_5$ has only three nonzero terms ($j = 1, 3, 5$). Vanishing coefficients still govern the polynomial's degree and the derivative order required by an error theorem.

For $f(x) = e^{-x}$ centered at $a = 0$, the cubic polynomial is $P_3(x) = 1 - x + \frac{x^2}{2} - \frac{x^3}{6}$. At $x = 0.4$, the approximation, exact value, actual error and alternating-series remainder bound compare as

$$
\begin{aligned}
P_3(0.4) &= 1 - 0.4 + \frac{0.4^2}{2} - \frac{0.4^3}{6} \approx 0.669333, \\
e^{-0.4} &\approx 0.670320, \qquad e^{-0.4} - P_3(0.4) \approx +0.000987, \\
\bigl|e^{-0.4} - P_3(0.4)\bigr| &\le \frac{0.4^4}{4!} = \frac{0.0256}{24} \approx 0.001067.
\end{aligned}
$$

Because the Maclaurin series of $e^{-x}$ alternates with decreasing term magnitudes for $x = 0.4 > 0$, the first omitted term $+\frac{0.4^4}{24}$ bounds the remainder and predicts its positive sign ($P_3(0.4)$ lies below $e^{-0.4}$).

For $g(x) = e^x$ at $x = 0.5$, every term in the Maclaurin series is positive, so the alternating-series theorem does not apply. Instead, use the Lagrange remainder with $g^{(4)}(s) = e^s \le e^{0.5}$ on $[0, 0.5]$:

$$
\begin{aligned}
P_3(0.5) &= 1 + 0.5 + \frac{0.5^2}{2} + \frac{0.5^3}{6} \approx 1.645833, \\
\bigl|e^{0.5} - P_3(0.5)\bigr| &\le e^{0.5}\,\frac{0.5^4}{4!} = \frac{0.0625\,e^{0.5}}{24} \approx 0.004294.
\end{aligned}
$$

The actual error $e^{0.5} - P_3(0.5) \approx 0.002888$ is strictly below the $0.004294$ certificate. Evaluating $g^{(4)}$ only at the center $s = 0$ would yield a smaller number ($\frac{0.5^4}{24} \approx 0.002604$) that actually fails to bound the true error $0.002888$.

## Lagrange's remainder and assumptions

If $f$ is $(n+1)$-times continuously differentiable on the closed interval between $a$ and $x$, and $\left|f^{(n+1)}(s)\right| \le M$ throughout that interval, then

$$
\bigl|f(x) - P_n(x)\bigr| \le M\,\frac{|x - a|^{n+1}}{(n + 1)!}.
$$

This inequality is a sufficient upper bound. It can be conservative, and failure of a bound to fall below a tolerance does not prove that the actual error exceeds that tolerance.

For $\sin x$, the fifth-degree Maclaurin polynomial $P_5(x) = x - \frac{x^3}{6} + \frac{x^5}{120}$ evaluated at $x = 0.6$ gives

$$
\begin{aligned}
P_5(0.6) &= 0.6 - \frac{0.6^3}{6} + \frac{0.6^5}{120} \approx 0.564648, \\
\bigl|\sin(0.6) - P_5(0.6)\bigr| &\le \frac{0.6^7}{7!} = \frac{0.6^7}{5040} \approx 5.554 \times 10^{-6}.
\end{aligned}
$$

This sharp certificate exploits the alternating odd-power series of $\sin x$ (equivalently, noting that $P_6(x) = P_5(x)$ so the degree-$6$ Lagrange remainder involves $|\cos s| \le 1$ and $7!$). A naive degree-$5$ Lagrange bound using the sixth derivative and $6!$ would be noticeably looser and cannot be swapped silently for the degree-$7$ argument without justification.

Changing the expansion center can improve local accuracy without raising degree. For $\ln x$ around $a = 1$, substitute $x = 1 + h$ and expand $\ln(1 + h) = \sum_{n=1}^\infty (-1)^{n+1}\frac{h^n}{n}$ for $-1 < h \le 1$ (that is, $0 < x \le 2$). Real logarithms require $x > 0$; evaluating a Taylor polynomial at negative $x$ does not extend the logarithm's domain. The expansion's radius $R = 1$ around $a = 1$ is dictated by the singularity at $x = 0$, even though $\ln x$ remains smooth for all $x > 2$.

## Integrating an approximation

Suppose an integrand satisfies a pointwise remainder bound $\bigl|f(x) - P(x)\bigr| \le B(x)$ for every $x \in [a, b]$. By the triangle inequality for integrals, the accumulated error over $[a, b]$ satisfies

$$
\left|\int_a^b f(x)\,dx - \int_a^b P(x)\,dx\right|
\le \int_a^b \bigl|f(x) - P(x)\bigr|\,dx
\le \int_a^b B(x)\,dx.
$$

If $B(x) \le E$ is replaced by a uniform constant bound $E$, this simplifies to $(b - a)E$; however, integrating a position-dependent bound $B(x)$ is often dramatically sharper than multiplying the worst-case endpoint error by the full interval length.

For the synthetic dimensionless accumulation $\int_0^{0.4} e^{-x}\,dx$, integrate $P_3(x) = 1 - x + \frac{x^2}{2} - \frac{x^3}{6}$ term by term and integrate the pointwise alternating bound $B(x) = \frac{x^4}{24}$ across $[0, 0.4]$:

$$
\begin{aligned}
\int_0^{0.4} P_3(x)\,dx
&= \left[x - \frac{x^2}{2} + \frac{x^3}{6} - \frac{x^4}{24}\right]_0^{0.4} = 0.3296, \\
\int_0^{0.4} e^{-x}\,dx &= 1 - e^{-0.4} \approx 0.329680, \\
\left|\int_0^{0.4} \bigl(e^{-x} - P_3(x)\bigr)\,dx\right|
&\le \int_0^{0.4} \frac{x^4}{24}\,dx
= \left[\frac{x^5}{120}\right]_0^{0.4}
= \frac{0.4^5}{120} \approx 8.5333 \times 10^{-5}.
\end{aligned}
$$

The actual integrated error $(1 - e^{-0.4}) - 0.3296 \approx 7.9954 \times 10^{-5}$ sits cleanly inside the integrated bound $8.5333 \times 10^{-5}$. By contrast, multiplying the endpoint pointwise bound $\frac{0.4^4}{24}$ by the width $0.4$ yields $4.2667 \times 10^{-4}$ — also valid, but five times looser because it ignores how much smaller $x^4$ is near $x = 0$.

Output units of an integral include the integration variable's units. If a rate approximation error has units of amount per hour and is integrated over hours, the accumulated error carries units of amount. A dimensionless exponential argument requires a rate constant multiplied by time; omitting that normalization turns a small numerical remainder into a dimensionally inconsistent claim.

## Selecting order

At $x = 0.8$, a degree-$n$ Maclaurin polynomial for $e^{-x}$ carries the alternating-series certificate $B_n(0.8) = \frac{0.8^{n+1}}{(n + 1)!}$ because term magnitudes decrease for all $n \ge 0$. To guarantee absolute error at most $0.0001$, test neighboring degrees:

$$
\begin{aligned}
n = 5: &\quad \frac{0.8^6}{6!} = \frac{0.262144}{720} \approx 0.000364 > 0.0001 \quad (\text{insufficient}), \\
n = 6: &\quad \frac{0.8^7}{7!} = \frac{0.2097152}{5040} \approx 0.00004161 \le 0.0001 \quad (\text{sufficient}).
\end{aligned}
$$

Degree $n = 6$ is therefore the smallest certified degree at tolerance $0.0001$, retaining seven terms ($j = 0, 1, \ldots, 6$). Always carry sufficient intermediate precision to separate neighboring bounds cleanly.

## Worked example

Approximate $\int_0^{0.4} e^{-x}\,dx$ with a certified error bound in three disciplined stages:

1. **Polynomial integral:** Integrating $P_3(x)$ over $[0, 0.4]$ yields $0.3296$ exactly.
2. **Integrated certificate:** Since $e^{-x}$ has decreasing alternating Maclaurin terms throughout $[0, 0.4]$, $|e^{-x} - P_3(x)| \le \frac{x^4}{24}$, and integrating this bound produces $\frac{0.4^5}{120} \approx 8.5333 \times 10^{-5}$.
3. **Reference comparison:** Only after completing the certificate do we compare with the exact integral $1 - e^{-0.4} \approx 0.329680$: the actual error $7.9954 \times 10^{-5}$ falls strictly below the $8.5333 \times 10^{-5}$ guarantee.

This sequence separates an approximation, a theorem-based certificate and a reference check; knowing the exact answer was never required to prove the error bound.

## Common mistakes and checks

Do not omit factorials $(n+1)!$ or confuse the degree of the first omitted term with the number of included nonzero terms. Do not apply an alternating-series bound to $e^x$ for $x > 0$. Do not evaluate a derivative bound at a single point as though it held across an entire integration interval. Keep truncation error, numerical rounding, input uncertainty and model discrepancy separate: Taylor remainder formulas bound only the first.

## Limits of this lesson

All numerical targets are synthetic mathematical examples. The lesson does not guarantee that an arbitrary infinitely differentiable function equals its Taylor series, nor does it assess physical-model validity. Automated items check numbers and interpretations instead of grading derivations. Original content was developed with substantial AI assistance. The course remains partial, unreviewed and formative-only, with accessibility and qualified mathematical review outstanding.
