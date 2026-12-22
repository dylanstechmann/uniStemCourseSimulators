# Integration techniques and improper integrals

An integral can be difficult for two different reasons: its antiderivative may require a method choice, or its interval may be unbounded or contain a singularity. Separate those questions. First inspect the algebraic structure to choose a technique; then verify the antiderivative by differentiating it. If an endpoint is infinite or the integrand is unbounded, replace that endpoint by a variable cutoff and take a limit. A finite-looking plot is not a convergence test.

## Choose a method from the integrand

Substitution reverses the chain rule and is useful when part of the integrand is the derivative of an inner expression:

$$
\int_a^b f\bigl(g(x)\bigr)\,g'(x)\,dx = \int_{g(a)}^{g(b)} f(u)\,du.
$$

For the definite integral $\int_0^2 \frac{2x}{x^2+3}\,dx$, set $u = x^2 + 3$, so $du = 2x\,dx$ and the bounds transform from $x = 0, 2$ to $u(0) = 3$ and $u(2) = 7$:

$$
\begin{aligned}
\int_0^2 \frac{2x}{x^2+3}\,dx
&= \int_3^7 \frac{1}{u}\,du \\
&= \bigl[\ln|u|\bigr]_3^7 = \ln 7 - \ln 3 = \ln\!\left(\frac{7}{3}\right) \approx 0.8473.
\end{aligned}
$$

Differentiating $\ln(x^2+3)$ returns $\frac{2x}{x^2+3}$, confirming the antiderivative on the entire real line since $x^2+3 > 0$. Substitution changes the variable, differential and bounds together.

Integration by parts follows directly from integrating the product rule $\frac{d}{dx}\bigl(u(x)v(x)\bigr) = u'(x)v(x) + u(x)v'(x)$:

$$
\int u\,dv = uv - \int v\,du,
\qquad
\int_a^b u\,dv = \bigl[uv\bigr]_a^b - \int_a^b v\,du.
$$

It is useful when differentiating one factor simplifies it and integrating the other is manageable. For $\int_0^1 x\ln x\,dx$, note that $\ln x$ is unbounded as $x \to 0^+$, so replace the lower bound by $\varepsilon > 0$, choose $u = \ln x$ and $dv = x\,dx$ (giving $du = \frac{dx}{x}$ and $v = \frac{x^2}{2}$), and take the right-hand limit:

$$
\begin{aligned}
\int_0^1 x\ln x\,dx
&= \lim_{\varepsilon \to 0^+} \left( \left[\frac{x^2}{2}\ln x\right]_\varepsilon^1 - \int_\varepsilon^1 \frac{x^2}{2}\cdot\frac{1}{x}\,dx \right) \\
&= \lim_{\varepsilon \to 0^+} \left[ \frac{x^2\ln x}{2} - \frac{x^2}{4} \right]_\varepsilon^1 \\
&= \left(0 - \frac{1}{4}\right) - \lim_{\varepsilon \to 0^+} \left(\frac{\varepsilon^2\ln \varepsilon}{2} - \frac{\varepsilon^2}{4}\right) = -\frac{1}{4}.
\end{aligned}
$$

Here $\frac{d}{dx}\!\left(\frac{x^2\ln x}{2} - \frac{x^2}{4}\right) = x\ln x + \frac{x}{2} - \frac{x}{2} = x\ln x$, and at the lower endpoint $\lim_{x \to 0^+} x^2\ln x = 0$. That endpoint limit matters: substituting $x = 0$ directly into the intermediate logarithm is not valid.

Partial fractions are useful for a rational function with a factorable denominator. Decomposing $\frac{1}{(x+1)(x+3)} = \frac{A}{x+1} + \frac{B}{x+3}$ gives $1 = A(x+3) + B(x+1)$; evaluating at $x = -1$ and $x = -3$ yields $A = \frac{1}{2}$ and $B = -\frac{1}{2}$:

$$
\begin{aligned}
\frac{1}{(x+1)(x+3)} &= \frac{1}{2}\left(\frac{1}{x+1} - \frac{1}{x+3}\right), \\
\int_0^1 \frac{dx}{(x+1)(x+3)}
&= \frac{1}{2}\left[\ln\left|\frac{x+1}{x+3}\right|\right]_0^1
= \frac{1}{2}\left(\ln\frac{2}{4} - \ln\frac{1}{3}\right)
= \frac{1}{2}\ln\!\left(\frac{3}{2}\right) \approx 0.2027.
\end{aligned}
$$

The antiderivative $\frac{1}{2}\ln\!\left|\frac{x+1}{x+3}\right| + C$ holds on any interval that avoids the poles $x = -1$ and $x = -3$. The absolute values preserve the real logarithm's domain; an antiderivative formula is valid only on an interval that avoids its singularities.

These patterns are clues, not a mechanical classifier. After obtaining a primitive, differentiate it, check that every denominator stays nonzero on the interval, and only then apply the bounds. Numerical agreement can help catch arithmetic errors but cannot establish that a proposed antiderivative is correct everywhere.

## Infinite intervals are limits

An integral to infinity is defined by a limit of finite-interval integrals. Evaluating the power family $x^{-p}$ on $[1, B]$ gives two cases:

$$
\int_1^B x^{-p}\,dx =
\begin{cases}
\dfrac{B^{1-p} - 1}{1 - p}, & p \ne 1, \\[10pt]
\ln B, & p = 1.
\end{cases}
$$

Taking $B \to \infty$ separates convergent tails from divergent ones:

$$
\int_1^\infty x^{-p}\,dx = \lim_{B \to \infty} \int_1^B x^{-p}\,dx =
\begin{cases}
\dfrac{1}{p - 1}, & p > 1 \quad (\text{converges}), \\[10pt]
+\infty, & p \le 1 \quad (\text{diverges}).
\end{cases}
$$

Thus $\int_1^\infty x^{-p}\,dx$ converges exactly when $p>1$. At $p = 1$, the integral is $\ln B$ and grows without bound; for $p < 1$, the power term $B^{1-p}$ also grows without bound. The fact that $x^{-p}$ tends to zero is insufficient by itself: the harmonic integrand $1/x$ tends to zero, but its integral diverges.

An endpoint singularity also requires a limit, even when the interval is finite. Evaluating $x^{-p}$ on $[\varepsilon, 1]$ with $0 < \varepsilon < 1$ yields

$$
\int_\varepsilon^1 x^{-p}\,dx =
\begin{cases}
\dfrac{1 - \varepsilon^{1-p}}{1 - p}, & p \ne 1, \\[10pt]
-\ln \varepsilon, & p = 1,
\end{cases}
\qquad
\lim_{\varepsilon \to 0^+} \int_\varepsilon^1 x^{-p}\,dx =
\begin{cases}
\dfrac{1}{1 - p}, & p < 1 \quad (\text{converges}), \\[10pt]
+\infty, & p \ge 1 \quad (\text{diverges}).
\end{cases}
$$

Taking $\varepsilon \to 0^+$ gives a finite limit when $p<1$, and divergence when $p \ge 1$. Notice how the threshold flips relative to the infinite-interval test. If a singularity $s \in (a, b)$ lies inside an interval, split the integral there and require both one-sided limits to converge independently:

$$
\int_a^b f(x)\,dx = \lim_{c_1 \to s^-} \int_a^{c_1} f(x)\,dx + \lim_{c_2 \to s^+} \int_{c_2}^b f(x)\,dx.
$$

Cancellation across a singularity does not make the ordinary improper integral converge.

## A decaying exposure example

For a constructed exponential rate $C(t) = C_0 e^{-kt}$ with $C_0 > 0$ and $k > 0$, integrate first to a finite horizon $B > 0$ and then take $B \to \infty$:

$$
\begin{aligned}
\int_0^B C_0 e^{-kt}\,dt
&= \left[-\frac{C_0}{k} e^{-kt}\right]_0^B
= \frac{C_0}{k}\bigl(1 - e^{-kB}\bigr), \\
\int_0^\infty C_0 e^{-kt}\,dt
&= \lim_{B \to \infty} \frac{C_0}{k}\bigl(1 - e^{-kB}\bigr)
= \frac{C_0}{k}.
\end{aligned}
$$

For instance, with synthetic constants $C_0 = 4$ and $k = 2$, the total is $\int_0^\infty 4 e^{-2t}\,dt = \frac{4}{2} = 2$. The limit exists because $e^{-kB} \to 0$ when $k > 0$. If $k = 0$, the curve is constant and $\int_0^B C_0\,dt = C_0 B \to \infty$. For $k < 0$, the curve grows exponentially and also has no finite total. In the convergent case, the units of $C_0 / k$ are concentration multiplied by time. This is a mathematical example only: its parameters are constructed and imply no real exposure, biological behavior or dosing conclusion.

## A checking routine

Before reporting an integral, state the interval and any excluded points, identify the method, verify the resulting derivative, and inspect every endpoint that can cause an infinite limit. Evaluate the finite expression before taking a limit. Convergence is part of the answer, not a detail that can be inferred from a small graph or from a rate approaching zero.
