# Power series, radius and endpoints

## Learning objectives

1. Determine the radius of convergence and test boundary points separately.
2. Differentiate and integrate power series on justified interior intervals.
3. Track centers, indices and domain restrictions in transformed expansions.

## A series of functions

A power series centered at $c$ defines a function of $x$ on its domain of convergence:

$$
f(x) = \sum_{n=0}^\infty a_n (x - c)^n.
$$

By the Cauchy–Hadamard / ratio structure of power series, there is a unique radius of convergence $R \in [0, \infty]$ such that the series converges absolutely whenever $|x - c| < R$ and diverges whenever $|x - c| > R$. At the center $x = c$, only the constant term $a_0$ survives, so $c$ is always in the domain. Behavior at the two boundary points $x = c - R$ and $x = c + R$ must be tested separately with numerical-series tests; the radius $R$ alone never determines whether either endpoint is included.

Consider the centered series $\sum_{n=1}^\infty \frac{(x - 2)^n}{n\,3^n}$ with center $c = 2$. Applying the ratio test to the absolute term ratio yields

$$
L(x) = \lim_{n \to \infty} \left|\frac{(x - 2)^{n+1} / \bigl((n+1)\,3^{n+1}\bigr)}{(x - 2)^n / \bigl(n\,3^n\bigr)}\right|
= \lim_{n \to \infty} \frac{n}{n+1}\cdot\frac{|x - 2|}{3}
= \frac{|x - 2|}{3}.
$$

Interior convergence requires $L(x) < 1 \iff |x - 2| < 3 \iff -1 < x < 5$, so the radius is $R = 3$. Now test each boundary point individually:

$$
\begin{aligned}
x = -1: &\quad \sum_{n=1}^\infty \frac{(-3)^n}{n\,3^n} = \sum_{n=1}^\infty \frac{(-1)^n}{n} \quad (\text{alternating harmonic, conditionally convergent}), \\
x = 5: &\quad \sum_{n=1}^\infty \frac{3^n}{n\,3^n} = \sum_{n=1}^\infty \frac{1}{n} \quad (\text{harmonic, divergent}).
\end{aligned}
$$

The full real interval of convergence is therefore $[-1, 5)$, centered at $c = 2$ with radius $R = 3$. Distinguish center and radius from endpoint inclusion.

At the interior point $x = 2.5 \in (-1, 5)$, introduce the dimensionless argument $z = \frac{x - 2}{3} = \frac{0.5}{3} = \frac{1}{6}$ ($|z| < 1$). Applying the interior logarithm identity $\sum_{n=1}^\infty \frac{z^n}{n} = -\ln(1 - z)$ gives

$$
\sum_{n=1}^\infty \frac{(2.5 - 2)^n}{n\,3^n}
= \sum_{n=1}^\infty \frac{(1/6)^n}{n}
= -\ln\!\left(1 - \frac{1}{6}\right)
= -\ln\!\left(\frac{5}{6}\right) \approx 0.182322.
$$

This identity is justified inside $|z| < 1$; the endpoint verdicts at $x = -1$ and $x = 5$ came from separate numerical-series tests.

## Geometric functions and substitution

Substituting $z = x/2$ into $\frac{1}{1 - z} = \sum_{n=0}^\infty z^n$ ($|z| < 1$) generates an expansion centered at $c = 0$ with radius $R = 2$:

$$
\frac{1}{1 - x/2} = \sum_{n=0}^\infty \left(\frac{x}{2}\right)^n
= 1 + \frac{x}{2} + \frac{x^2}{4} + \frac{x^3}{8} + \cdots
\qquad (|x| < 2).
$$

Its quadratic truncation is $P_2(x) = 1 + \frac{x}{2} + \frac{x^2}{4}$. At $x = 0.5$ (so $x/2 = 0.25$), compare the polynomial, exact value and exact geometric tail:

$$
\begin{aligned}
P_2(0.5) &= 1 + 0.25 + 0.0625 = 1.3125, \\
\frac{1}{1 - 0.5/2} &= \frac{4}{3} \approx 1.333333, \\
R_2(0.5) &= \frac{0.25^3}{1 - 0.25} = \frac{1}{48} \approx 0.020833.
\end{aligned}
$$

A finite polynomial $P_2(x)$ can be evaluated at any real $x$, but its agreement with the infinite series is restricted to $|x| < 2$.

Notice how the rational function's domain differs from the series' convergence interval. At $x = 3$, the rational function is finite and equals $\frac{1}{1 - 3/2} = -2$, whereas the infinite series $\sum_{n=0}^\infty (3/2)^n$ diverges because its terms grow unboundedly. Substituting $x = 3$ into $P_2(x)$ returns a finite number ($1 + 1.5 + 2.25 = 4.75$) that bears no valid approximation relation to $-2$. At $x = 2$, the rational function has a vertical pole; at $x = -2$, the rational function is finite ($\frac{1}{2}$), yet the series terms $(-1)^n$ alternate with fixed magnitude $1$ and fail to approach zero.

Centering changes both the coefficients and the usable neighborhood. A series in $(x - c)^n$ must be evaluated in powers of the displacement $x - c$, not $x$, unless $c = 0$. When a scientific variable carries physical units, normalize it by a characteristic scale $x_0$ so that every power-series argument $u = (x - c)/x_0$ is dimensionless, and let the outer prefactor carry the output units. That bookkeeping prevents summing incompatible physical dimensions across powers.

## Differentiation and integration

Inside the open interval of convergence $|x - c| < R$, a power series converges uniformly on every closed subinterval $[c - r, c + r]$ ($0 < r < R$) and may be differentiated and integrated term by term without changing the radius of convergence $R$:

$$
\begin{aligned}
f'(x) &= \sum_{n=1}^\infty n\,a_n (x - c)^{n-1} && (|x - c| < R), \\
\int_c^x f(t)\,dt &= \sum_{n=0}^\infty \frac{a_n}{n + 1}(x - c)^{n+1} && (|x - c| < R).
\end{aligned}
$$

Although the radius $R$ stays invariant, endpoint convergence may be lost under differentiation or gained under integration. Merely observing pointwise convergence at an endpoint does not by itself authorize arbitrary limit or integral interchanges there; compact interior subintervals provide the uniform control needed.

Starting from the unit-radius geometric series $\frac{1}{1 - x} = \sum_{n=0}^\infty x^n$ ($|x| < 1$), differentiate and integrate term by term:

$$
\begin{aligned}
\frac{d}{dx}\left(\frac{1}{1 - x}\right) &= \frac{1}{(1 - x)^2} = \sum_{n=1}^\infty n\,x^{n-1} && (|x| < 1), \\
\int_0^x \frac{dt}{1 - t} &= -\ln(1 - x) = \sum_{n=0}^\infty \frac{x^{n+1}}{n + 1} = \sum_{m=1}^\infty \frac{x^m}{m} && (|x| < 1).
\end{aligned}
$$

Evaluating at the interior point $x = 0.5$ gives $\sum_{n=1}^\infty n(0.5)^{n-1} = \frac{1}{(1 - 0.5)^2} = 4$ and $\sum_{n=0}^\infty \frac{0.5^{n+1}}{n+1} = -\ln(0.5) = \ln 2 \approx 0.693147$. The integrated series also gains convergence at the left endpoint $x = -1$ by the alternating-series test ($\sum_{m=1}^\infty \frac{(-1)^m}{m} = -\ln 2$), while at $x = 1$ it remains the divergent harmonic series; its radius is still $R = 1$.

The constant of integration is fixed by the lower bound $0$ in $\int_0^x$. An indefinite antiderivative requires an explicit $+C$. Whenever you shift an index — rewriting $\sum_{n=0}^\infty \frac{x^{n+1}}{n+1}$ as $\sum_{m=1}^\infty \frac{x^m}{m}$ via $m = n + 1$ — check that the first several expanded terms match identically ($x + \frac{x^2}{2} + \frac{x^3}{3} + \cdots$) and never allow a zero denominator at $m = 0$.

## Worked example

Analyze $\sum_{n=1}^\infty \frac{(x - 2)^n}{n\,3^n}$ in three distinct steps:

1. **Radius:** The ratio limit $\frac{|x - 2|}{3} < 1$ establishes $R = 3$ around center $c = 2$ (interior $(-1, 5)$).
2. **Endpoints:** Substituting $x = -1$ yields the convergent alternating harmonic series $\sum_{n=1}^\infty \frac{(-1)^n}{n}$, while $x = 5$ yields the divergent harmonic series $\sum_{n=1}^\infty \frac{1}{n}$, giving the exact interval $[-1, 5)$.
3. **Interior evaluation:** At $x = 2.5$, the dimensionless ratio $z = \frac{2.5 - 2}{3} = \frac{1}{6}$ lies inside $|z| < 1$, so $-\ln(1 - z) = -\ln\!\left(\frac{5}{6}\right) \approx 0.182322$.

These are three separate mathematical tasks; a single ratio inequality resolves only the first.

## Common mistakes and checks

Do not attach closed brackets automatically to a ratio inequality $|x - c| < R$: test both endpoints $x = c \pm R$ individually. Do not claim that a finite partial-sum polynomial "diverges" outside $R$; divergence belongs to the infinite series limit. Check the first three expanded terms before and after every index shift to catch off-by-one errors.

When integrating a truncated power series over $[a, b]$, verify that the entire interval lies inside the justified convergence range (or supply an additional endpoint argument). The largest displacement $|x - c|$ on $[a, b]$ typically controls a uniform error bound. A series that converges rapidly near $c$ can converge very slowly near $c \pm R$, and adding more terms reduces truncation error inside the radius but can never rescue an evaluation outside it.

## Limits of this lesson

These synthetic algebraic examples cover selected geometric and logarithmic expansions. Complex-variable analyticity and a full proof of uniform convergence are outside this increment. Practice verifies numerical values and endpoint classifications, not symbolic series manipulation or written proofs. Original material was developed with substantial AI assistance using existing calculus scope references. The package remains partial, unreviewed and formative-only.
