# Improper integrals, singularities and comparison

## Learning objectives

1. Define improper integrals through limits at infinite bounds and singular endpoints.
2. Apply power and comparison criteria with the correct endpoint conditions.
3. Distinguish convergent integrals, divergent totals and principal-value cancellation.

## An integral with a limit attached

A finite interval and a familiar antiderivative are not enough to guarantee an ordinary definite integral. An integrand may become unbounded near an endpoint or inside the interval, and an infinite integration range also requires a limit. Define Type I (infinite-interval) and Type II (singular-endpoint) improper integrals explicitly as limits of ordinary definite integrals:

$$
\begin{aligned}
\int_1^\infty f(x)\,dx &= \lim_{b \to \infty} \int_1^b f(x)\,dx, \\
\int_0^1 f(x)\,dx &= \lim_{a \to 0^+} \int_a^1 f(x)\,dx \qquad (\text{when } f \text{ is unbounded as } x \to 0^+),
\end{aligned}
$$

whenever the corresponding limit exists as a finite real number. These definitions separate the ordinary Riemann integration on a compact domain from the limiting convergence question.

The distinction matters for accumulated rates. A synthetic release can continue forever while having a finite total if its tail decays sufficiently fast. Conversely, a rate can approach zero and still accumulate an infinite total. For $f(x) = \frac{1}{x}$, the tail integral satisfies $\int_1^b \frac{dx}{x} = \ln b \to +\infty$, diverging even though $\lim_{x \to \infty} \frac{1}{x} = 0$. Small instantaneous values alone do not settle total accumulation.

## Two power criteria

Evaluating the power family $x^{-p}$ on $[1, b]$ for $p \ne 1$ gives $\int_1^b x^{-p}\,dx = \frac{b^{1-p} - 1}{1 - p}$, while $p = 1$ gives $\ln b$. Taking $b \to \infty$ produces the infinite-interval $p$-criterion:

$$
\int_1^\infty x^{-p}\,dx = \lim_{b \to \infty} \int_1^b x^{-p}\,dx =
\begin{cases}
\dfrac{1}{p - 1}, & p > 1 \quad (\text{converges}), \\[10pt]
+\infty, & p \le 1 \quad (\text{diverges}).
\end{cases}
$$

For $p = 2$, the full total from $1$ to $\infty$ is $\int_1^\infty x^{-2}\,dx = 1$, and the exact omitted tail beyond any finite cutoff $b > 0$ is

$$
\int_b^\infty x^{-2}\,dx = \lim_{M \to \infty}\left[-\frac{1}{x}\right]_b^M = \frac{1}{b}.
$$

Cutting off at $b = 100$ therefore leaves an exact remaining tail of $\frac{1}{100} = 0.01$. That is a rigorous tail amount for this exact model, not a numerical integration error estimate for an arbitrary function.

At the singular endpoint $x = 0^+$, evaluating $\int_a^1 x^{-p}\,dx = \frac{1 - a^{1-p}}{1 - p}$ ($p \ne 1$) and taking $a \to 0^+$ reverses the threshold:

$$
\int_0^1 x^{-p}\,dx = \lim_{a \to 0^+} \int_a^1 x^{-p}\,dx =
\begin{cases}
\dfrac{1}{1 - p}, & p < 1 \quad (\text{converges}), \\[10pt]
+\infty, & p \ge 1 \quad (\text{diverges}).
\end{cases}
$$

Thus for $p = \frac{1}{2} < 1$,

$$
\int_0^1 x^{-1/2}\,dx = \lim_{a \to 0^+} \bigl[2\sqrt{x}\bigr]_a^1 = \lim_{a \to 0^+} \bigl(2 - 2\sqrt{a}\bigr) = 2,
$$

even though the integrand is unbounded at zero. The criterion reverses because the limit probes small positive $x \to 0^+$ rather than large $x \to \infty$. Applying the infinity rule ($p > 1$) at zero incorrectly classifies this integrable singularity.

If both endpoints are improper, split the integral at any convenient finite interior point (such as $x = 1$) and require both one-sided pieces to converge independently:

$$
\int_0^\infty f(x)\,dx = \lim_{a \to 0^+} \int_a^1 f(x)\,dx + \lim_{b \to \infty} \int_1^b f(x)\,dx.
$$

The split point is arbitrary when both limits are finite, and it cannot be manipulated to make divergent positive and negative pieces cancel.

## Comparison and positive tails

Suppose $0 \le f(x) \le g(x)$ for all $x \ge c$. Direct comparison links their tail convergence in two valid directions:

$$
\begin{aligned}
\int_c^\infty g(x)\,dx < \infty &\implies \int_c^\infty f(x)\,dx < \infty, \\
\int_c^\infty f(x)\,dx = \infty &\implies \int_c^\infty g(x)\,dx = \infty.
\end{aligned}
$$

The opposite directions are inconclusive: a large divergent upper bound does not prove that a smaller function diverges, and a small convergent lower bound does not prove that a larger function converges.

For $f(x) = \frac{1}{x^2 + 1}$ on $x \ge 1$, we have $0 \le \frac{1}{x^2 + 1} \le \frac{1}{x^2}$. Because $\int_1^\infty \frac{dx}{x^2} = 1$ converges, so does $\int_1^\infty \frac{dx}{x^2 + 1}$. Its exact value follows from the arctangent antiderivative:

$$
\int_1^\infty \frac{dx}{x^2 + 1}
= \lim_{b \to \infty} \bigl[\arctan x\bigr]_1^b
= \frac{\pi}{2} - \frac{\pi}{4} = \frac{\pi}{4}.
$$

Limit comparison provides a closely related test: if $f(x) \ge 0$ and $g(x) > 0$ on $[c, \infty)$ satisfy $\lim_{x \to \infty} \frac{f(x)}{g(x)} = L$ with $0 < L < \infty$, then $\int_c^\infty f(x)\,dx$ and $\int_c^\infty g(x)\,dx$ either both converge or both diverge. Here $\lim_{x \to \infty} \frac{1/(x^2 + 1)}{1/x^2} = \lim_{x \to \infty} \frac{x^2}{x^2 + 1} = 1 \in (0, \infty)$.

A horizontal shift does not alter the power criterion at infinity. For the constructed rate $q(t) = \frac{6}{(1 + t)^2}$ in amount units per hour — with $t$ expressed numerically in hours and the constant $1$ representing one hour — the infinite-horizon total is $6$ amount units, and the amount remaining after $t = 3$ is $\frac{6}{1 + 3} = 1.5$. The model's rate constant and time scale must be carried when converting units; replacing hours by minutes without scaling the constant $1$ would define a different model.

## Internal singularities and cancellation

For $\int_{-1}^1 \frac{dx}{x}$, the integrand has an interior pole at $x = 0$, so splitting at zero is mandatory:

$$
\begin{aligned}
\lim_{a \to 0^-} \int_{-1}^a \frac{dx}{x} &= \lim_{a \to 0^-} \ln|a| = -\infty, \\
\lim_{c \to 0^+} \int_c^1 \frac{dx}{x} &= \lim_{c \to 0^+} (-\ln c) = +\infty.
\end{aligned}
$$

Because neither one-sided limit is finite, the ordinary improper integral $\int_{-1}^1 \frac{dx}{x}$ diverges. Mechanically evaluating $\bigl[\ln|x|\bigr]_{-1}^1 = \ln 1 - \ln 1 = 0$ skips both divergent limits and produces a spurious result.

By contrast, forcing a symmetric approach yields the **Cauchy principal value**:

$$
\operatorname{P.V.}\int_{-1}^1 \frac{dx}{x}
= \lim_{a \to 0^+} \left(\int_{-1}^{-a} \frac{dx}{x} + \int_a^1 \frac{dx}{x}\right)
= \lim_{a \to 0^+} \bigl(\ln a - \ln a\bigr) = 0.
$$

This is a separately defined cancellation rule, not the ordinary improper integral. Choosing a nonsymmetric approach changes the limit arbitrarily — for example, cutting at $-a$ and $2a$ gives $\lim_{a \to 0^+}\bigl(\ln a - \ln(2a)\bigr) = -\ln 2 \ne 0$. Always state explicitly which definition is being computed rather than treating opposite infinities as ordinary numbers.

## Worked example

Evaluate the total and remaining tail for the synthetic rate $q(t) = \frac{6}{(1 + t)^2}$ on $[0, \infty)$, and compare with $q_1(t) = \frac{6}{1 + t}$.

Integrate first on the compact window $[0, b]$ using the antiderivative $-\frac{6}{1 + t}$:

$$
\begin{aligned}
\int_0^b \frac{6}{(1 + t)^2}\,dt &= \left[-\frac{6}{1 + t}\right]_0^b = 6 - \frac{6}{1 + b}, \\
\int_0^\infty \frac{6}{(1 + t)^2}\,dt &= \lim_{b \to \infty}\left(6 - \frac{6}{1 + b}\right) = 6.
\end{aligned}
$$

If observations stop at $t = 3$, the observed-window accumulation and model-based remaining tail partition the total exactly:

$$
\int_0^3 \frac{6}{(1 + t)^2}\,dt = 6 - \frac{6}{4} = 4.5,
\qquad
\int_3^\infty \frac{6}{(1 + t)^2}\,dt = \frac{6}{1 + 3} = 1.5,
\qquad
4.5 + 1.5 = 6.
$$

Contrast this with $q_1(t) = \frac{6}{1 + t}$, whose finite-window integral is $\int_0^b \frac{6}{1 + t}\,dt = 6\ln(1 + b) \to +\infty$. Its instantaneous rate also tends to zero as $t \to \infty$, yet its unlimited total diverges. The difference comes from the tail exponent ($p = 2 > 1$ versus $p = 1$), not from whether the curve looks nearly flat on a finite plot.

## Common mistakes and checks

Never substitute $\infty$ as an ordinary endpoint number: evaluate the finite primitive on $[a, b]$ and then take the explicit limit. Inspect the original integrand for every singularity before algebraic cancellation or numerical quadrature. A finite computed value from a truncated window establishes only that finite window's integral; it never proves tail convergence.

For a positive integrand, accumulated amounts increase monotonically with the cutoff $b$. A claimed finite total smaller than a valid finite-window integral is immediately inconsistent. Any tail estimate requires a justified tail model or inequality bound. Real measurements may have background baselines, changing kinetics or detection limits that violate an assumed asymptotic law. A mathematical comparison theorem governs functions that satisfy its hypotheses everywhere on the tail; it does not prove that a real release follows those functions indefinitely.

## Limits of this lesson

The examples and rates are synthetic. Only selected nonnegative comparisons and elementary singularities are developed; oscillatory integral convergence and specialized regularization are outside this increment. Practice points do not evaluate a written proof or establish a real infinite-time exposure. All content is original with substantial AI assistance, and no third-party dataset was used. The course remains partial, unreviewed and formative-only.
