# Averages, weighted averages and probability densities

The [accumulation lesson](05-integrals-as-accumulation-and-numerical-error.md) turned a rate into a total, and the [improper-integrals lesson](08-improper-integrals-and-comparison.md) let a total run to infinity. Dividing a total by its extent gives an **average**. Weighting that average by a density gives the position or value that a distribution centers on, and a density whose total is exactly $1$ is a **probability density**. This lesson develops these three uses of the integral together, because they are one operation. All rates, densities and distributions here are synthetic teaching constructions.

[MIT OCW 18.01SC Single Variable Calculus (Fall 2010), Unit 3 Part C](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-3-the-definite-integral-and-its-applications/part-c-average-value-probability-and-numerical-integration/) has sessions titled "Integrals and Averages", "Integrals and Weighted Averages", "Integrals and Probability" and "Bell Curve, Conclusion". The [Harvard Math 1b (Spring 2004) syllabus](https://abel.math.harvard.edu/archive/1b_spring_04/syllabus.html) has blocks on "Density and slicing", "Average value" and "Probability". Both are link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the average value of a function or a rate over an interval, locate where a continuous function attains it, and check it against the function's extreme values.
2. Total a quantity from a linear or population density by slicing, and compute a density-weighted average position.
3. Use a probability density: find a normalizing constant, interval and tail probabilities, the mean and the median, and decide with an improper integral whether a density's total and mean are finite.

## Average value

The average value of an integrable function $f$ over $[a, b]$ is its definite integral divided by the interval length:

$$
\bar{f} = \frac{1}{b - a}\int_a^b f(x)\,dx,
$$

which equals the height of the rectangle on $[a, b]$ having the same signed area as the region under $f$. Since $m(b - a) \le \int_a^b f(x)\,dx \le M(b - a)$ where $m = \min_{[a,b]} f$ and $M = \max_{[a,b]} f$, the average always satisfies $m \le \bar{f} \le M$. Whenever $f$ is continuous on $[a, b]$, the Intermediate Value Theorem guarantees at least one point $c \in [a, b]$ where $f(c) = \bar{f}$ (**Mean Value Theorem for Integrals**).

Take $f(x) = x^2 + 1$ on $[0, 3]$. Integrating and solving $f(c) = \bar{f}$ gives

$$
\begin{aligned}
\int_0^3 (x^2 + 1)\,dx &= \left[\frac{x^3}{3} + x\right]_0^3 = 9 + 3 = 12
\implies \bar{f} = \frac{12}{3} = 4, \\
c^2 + 1 = 4 &\implies c = \sqrt{3} \approx 1.73 \in [0, 3].
\end{aligned}
$$

Notice that $c \approx 1.73$ is not the midpoint $1.5$, because $f$ is convex rather than linear.

An average rate is total accumulation divided by elapsed time. A synthetic assay takes up substrate at the decaying rate $r(t) = 6e^{-0.5t}\,\mu\mathrm{mol/min}$ over $0 \le t \le 4\,\mathrm{min}$:

$$
\begin{aligned}
\text{Total uptake:}\quad & \int_0^4 6e^{-0.5t}\,dt = \bigl[-12e^{-0.5t}\bigr]_0^4 = 12\bigl(1 - e^{-2}\bigr) \approx 10.38\,\mu\mathrm{mol}, \\
\text{Average rate:}\quad & \bar{r} = \frac{10.38}{4} \approx 2.59\,\mu\mathrm{mol/min}, \\
\text{Crossing time:}\quad & 6e^{-0.5t} = 2.594 \implies t = -2\ln\!\left(\frac{2.594}{6}\right) \approx 1.68\,\mathrm{min}.
\end{aligned}
$$

The average rate $2.59\,\mu\mathrm{mol/min}$ sits strictly between the initial rate $r(0) = 6$ and the final rate $r(4) = 6e^{-2} \approx 0.81$. It matches neither the midpoint rate $r(2) \approx 2.21$ nor the arithmetic mean of the endpoints $\frac{6 + 0.81}{2} \approx 3.41$: for a curved rate, only the integral produces the true average.

## Density and weighted averages

A **linear density** $\lambda(x)$ (mass per unit length) assigns mass $dm = \lambda(x)\,dx$ to an infinitesimal slice of width $dx$, so the total mass of a rod on $[a, b]$ is $M = \int_a^b \lambda(x)\,dx$. A **population density** $n(x)$ (cells per unit length) accumulates identically:

$$
\begin{aligned}
\text{Rod }(\lambda(x) = 2 + x\,\mathrm{kg/m}\text{ on }[0, 3]):\quad &
M = \int_0^3 (2 + x)\,dx = 6 + 4.5 = 10.5\,\mathrm{kg}, \quad
\bar{\lambda} = \frac{10.5}{3} = 3.5\,\mathrm{kg/m}, \\
\text{Capillary }(n(x) = 400e^{-x/2}\,\text{cells/mm}\text{ on }[0, 6]):\quad &
N = \int_0^6 400e^{-x/2}\,dx = 800\bigl(1 - e^{-3}\bigr) \approx 760\;\text{cells}.
\end{aligned}
$$

The rod's average density $3.5\,\mathrm{kg/m}$ lies between $\lambda(0) = 2$ and $\lambda(3) = 5$.

When a nonnegative density $w(x) \ge 0$ weights each position $x$, the **weighted average** (center of mass) divides the first moment by the total weight:

$$
\bar{x} = \frac{\int_a^b x\,w(x)\,dx}{\int_a^b w(x)\,dx}.
$$

For the rod with $w(x) = \lambda(x) = 2 + x$ on $[0, 3]$,

$$
\int_0^3 x(2 + x)\,dx = \left[x^2 + \frac{x^3}{3}\right]_0^3 = 9 + 9 = 18
\implies \bar{x} = \frac{18}{10.5} \approx 1.71\,\mathrm{m}.
$$

The center of mass $\bar{x} \approx 1.71\,\mathrm{m}$ lies inside $[0, 3]$ and to the right of the geometric midpoint $1.5\,\mathrm{m}$, pulled toward the denser end $x = 3$. This is the one-variable form of the center of mass that the [multivariable course](../../calculus-3/modules/23-mass-average-value-and-moments-of-inertia.md) extends to plates and solids.

## Probability densities

A continuous **probability density function (PDF)** on an interval (or on $(-\infty, \infty)$) satisfies two axioms: $f(x) \ge 0$ everywhere and $\int_{-\infty}^\infty f(x)\,dx = 1$. Event probabilities are areas under $f$:

$$
P(a \le X \le b) = \int_a^b f(x)\,dx,
\qquad
P(X = c) = \int_c^c f(x)\,dx = 0.
$$

Any single exact point has probability $0$ because a point carries zero width. Because $f(x)$ is a *density* (probability per unit $x$), not a probability, its values may exceed $1$: the uniform density on $[0, 0.5]$ is $f(x) = 2$, whose total area is $2 \times 0.5 = 1$.

To **normalize** a nonnegative profile, solve for the constant making total area equal to $1$. For $f(x) = kx^2$ on $[0, 3]$,

$$
\int_0^3 kx^2\,dx = k\left[\frac{x^3}{3}\right]_0^3 = 9k = 1
\implies k = \frac{1}{9}.
$$

The exponential density $f(t) = \frac{1}{4}e^{-t/4}$ for $t \ge 0$ models a synthetic waiting time $T$ with mean $4\,\mathrm{min}$. Its total area is a convergent improper integral, $\lim_{b \to \infty}\bigl(1 - e^{-b/4}\bigr) = 1$, confirming normalization. Interval and tail probabilities evaluate directly:

$$
\begin{aligned}
P(T \le 2) &= \int_0^2 \frac{1}{4}e^{-t/4}\,dt = 1 - e^{-0.5} \approx 0.393, \\
P(T > 8) &= \int_8^\infty \frac{1}{4}e^{-t/4}\,dt = e^{-2} \approx 0.135.
\end{aligned}
$$

The **mean** (expected value) is the density-weighted average position (since total weight is $1$), while the **median** $m$ splits the total probability in half:

$$
\mu = \int_{-\infty}^\infty x\,f(x)\,dx,
\qquad
\int_{-\infty}^m f(x)\,dx = \frac{1}{2}.
$$

For the exponential waiting time, integration by parts gives the mean and inverting the cumulative integral gives the median:

$$
\begin{aligned}
\mu &= \int_0^\infty \frac{t}{4}e^{-t/4}\,dt = \lim_{b \to \infty}\bigl[-(t + 4)e^{-t/4}\bigr]_0^b = 4\,\mathrm{min}, \\
1 - e^{-m/4} &= \frac{1}{2} \implies m = 4\ln 2 \approx 2.77\,\mathrm{min}.
\end{aligned}
$$

The median $2.77\,\mathrm{min}$ sits well below the mean $4\,\mathrm{min}$ because the long right tail pulls the mean upward.

## When the improper integral decides

A valid probability density (finite total area $1$) can still have an **infinite mean**. Consider two heavy-tailed Pareto densities on $[1, \infty)$:

$$
\begin{aligned}
f_1(x) = \frac{1}{x^2}: &\quad \int_1^\infty \frac{dx}{x^2} = \lim_{B \to \infty}\left(1 - \frac{1}{B}\right) = 1,
\qquad \int_1^B x\cdot\frac{1}{x^2}\,dx = \int_1^B \frac{dx}{x} = \ln B \longrightarrow +\infty, \\
f_2(x) = \frac{2}{x^3}: &\quad \int_1^\infty \frac{2}{x^3}\,dx = 1,
\qquad \mu = \int_1^\infty \frac{2}{x^2}\,dx = 2,
\qquad \int_1^\infty x^2\cdot\frac{2}{x^3}\,dx = \int_1^\infty \frac{2}{x}\,dx = +\infty.
\end{aligned}
$$

For $f_1$, the boundary exponent $p = 1$ of the $p$-test forces the mean integral to diverge. For $f_2$, both the total area ($1$) and the mean ($2$) converge, yet the second moment $\int_1^\infty x^2 f_2(x)\,dx$ diverges, so the variance measuring spread does not exist. Normalization does not guarantee existence of higher moments; every moment integral requires its own convergence check against a $p$-integral.

## The bell curve and numerical integration

The standard normal (bell-curve) density has no elementary antiderivative:

$$
\varphi(z) = \frac{1}{\sqrt{2\pi}}\,e^{-z^2/2},
\qquad
\varphi(0) = \frac{1}{\sqrt{2\pi}} \approx 0.399.
$$

Its interval probabilities therefore come from numerical quadrature using the rules of the accumulation lesson. Composite Simpson's rule with $n = 4000$ panels yields the classic symmetric probabilities:

$$
\begin{aligned}
P(-1 \le Z \le 1) &= \int_{-1}^1 \varphi(z)\,dz \approx 0.6827, \\
P(-2 \le Z \le 2) &= \int_{-2}^2 \varphi(z)\,dz \approx 0.9545, \\
P(-3 \le Z \le 3) &= \int_{-3}^3 \varphi(z)\,dz \approx 0.9973.
\end{aligned}
$$

The normalizing constant $\frac{1}{\sqrt{2\pi}} \approx 0.399$ ensures total area $1$ on $(-\infty, \infty)$, and integrating numerically over $[-8, 8]$ already returns $1$ to eleven decimal places because the tails beyond $|z| = 8$ are negligible. Here the peak density $0.399$ is below $1$, though as the uniform density on $[0, 0.5]$ demonstrated, nothing restricts a density peak to be at most $1$.

## Common mistakes

- Forgetting to divide by the interval length $b - a$, or dividing by the wrong width, when computing an average value.
- Averaging endpoint values or evaluating at the midpoint instead of integrating a nonlinear function.
- Treating a density height $f(x)$ as a probability, or insisting that $f(x) \le 1$ everywhere.
- Computing probabilities before verifying both $f(x) \ge 0$ and $\int f(x)\,dx = 1$.
- Truncating a tail probability at an arbitrary finite bound instead of evaluating the improper integral to $\infty$.
- Assuming that every normalized density automatically possesses a finite mean or finite variance.
- Confusing the mean with the median for a skewed distribution.

## Worked example

**Problem.** A synthetic measurement follows the density $f(x) = \frac{3}{32}x(4 - x)$ on $0 \le x \le 4$ and $f(x) = 0$ elsewhere. Verify that it is a valid density, then find $P(1 \le X \le 3)$, the mean $\mu$, the peak value, and the average value of $f$ on $[0, 4]$.

**Step 1: normalization.** Clearly $f(x) \ge 0$ on $[0, 4]$, and integrating verifies total area $1$:

$$
\int_0^4 x(4 - x)\,dx = \left[2x^2 - \frac{x^3}{3}\right]_0^4 = 32 - \frac{64}{3} = \frac{32}{3}
\implies \int_0^4 f(x)\,dx = \frac{3}{32}\cdot\frac{32}{3} = 1.
$$

**Step 2: interval probability.** Integrating over $[1, 3]$ gives

$$
\begin{aligned}
P(1 \le X \le 3)
&= \frac{3}{32}\left[2x^2 - \frac{x^3}{3}\right]_1^3
= \frac{3}{32}\left((18 - 9) - \left(2 - \frac{1}{3}\right)\right) \\
&= \frac{3}{32}\left(9 - \frac{5}{3}\right)
= \frac{22}{32} = 0.6875.
\end{aligned}
$$

**Step 3: mean and median.** Computing the first moment gives

$$
\int_0^4 x^2(4 - x)\,dx = \left[\frac{4x^3}{3} - \frac{x^4}{4}\right]_0^4 = \frac{256}{3} - 64 = \frac{64}{3}
\implies \mu = \frac{3}{32}\cdot\frac{64}{3} = 2,
$$

the center of the symmetric interval $[0, 4]$; by the same symmetry around $x = 2$, the median is also $m = 2$.

**Step 4: peak and average value.** The parabola peaks at its midpoint $x = 2$, where $f(2) = \frac{3 \cdot 2 \cdot 2}{32} = 0.375$. Meanwhile, the average value of $f$ on $[0, 4]$ is $\bar{f} = \frac{1}{4}\int_0^4 f(x)\,dx = \frac{1}{4} = 0.25$. Any density supported on an interval of length $L$ has average value $\frac{1}{L}$, so its peak must be at least $\frac{1}{L} = 0.25$, which $0.375$ satisfies.

**Step 5: check.** The interval probability $0.6875$ lies in $[0, 1]$ and exceeds the $0.5$ that a uniform density would assign to the central half $[1, 3]$, reflecting the concentration of mass near $x = 2$.

## Limits of this lesson

All rates, densities and distributions are synthetic constructions, in one variable. Variance and spread, named distributions beyond the exponential and the bell curve, joint densities, estimation and statistical inference are not developed here; the [Probability, Biostatistics and Experimental Design course](../../statistics/modules/01-probability-distributions-and-sampling.md) takes up distributions. The bell-curve values are numerical results, not a derivation of the normalizing constant. Nothing here is a model of a real assay, capillary or measurement. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
