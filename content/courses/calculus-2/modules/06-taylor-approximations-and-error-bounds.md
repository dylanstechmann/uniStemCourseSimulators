# Taylor approximations with an error bound: when "approximately" is good enough

Scientists linearize constantly: $e^{-kt} \approx 1 - kt$ for short times, $\ln(1 + x) \approx x$ for small fractional changes, and $\sin\theta \approx \theta$ for small angles in radians. Each formula retains the leading term or two of a Taylor series, and each comes with a remainder that can be bounded rigorously rather than guessed. This lesson builds Taylor polynomials, bounds their error with the Lagrange remainder, and uses that bound to decide when a simplified formula — such as treating exponential decay as linear or a fold change as a difference of logarithms — is accurate enough for a stated tolerance.

## Learning objectives

By the end of this lesson, you should be able to:

1. Construct first- and second-order Taylor polynomials of standard functions about a point.
2. Bound the approximation error with the Lagrange remainder and compare it with the actual error.
3. Decide whether a linearization used in a scientific formula is accurate enough for a stated tolerance.

## Taylor polynomials

If $f$ is $n$-times differentiable at a center $a$, its degree-$n$ Taylor polynomial centered at $a$ matches $f$ and its first $n$ derivatives at $x = a$:

$$
P_n(x) = \sum_{k=0}^n \frac{f^{(k)}(a)}{k!}(x - a)^k
= f(a) + f'(a)(x - a) + \frac{f''(a)}{2!}(x - a)^2 + \cdots + \frac{f^{(n)}(a)}{n!}(x - a)^n.
$$

About $a = 0$ (Maclaurin polynomials), computing derivatives at zero gives the standard local models:

$$
\begin{aligned}
e^{-x}: &\quad P_1(x) = 1 - x, \qquad P_2(x) = 1 - x + \frac{x^2}{2}, \\
\ln(1 + x): &\quad P_1(x) = x, \qquad P_2(x) = x - \frac{x^2}{2}, \\
\sin x: &\quad P_1(x) = P_2(x) = x, \qquad P_3(x) = x - \frac{x^3}{6}.
\end{aligned}
$$

Notice that for $\sin x$, $P_2(x)$ coincides with $P_1(x) = x$ because the second derivative $-\sin 0 = 0$ vanishes at the origin, which automatically makes the linear approximation unusually accurate near zero.

## The remainder and its bound

Taylor's theorem states that when $f$ is $(n+1)$-times continuously differentiable on the interval between $a$ and $x$, the error $R_n(x) = f(x) - P_n(x)$ equals the Lagrange remainder for some point $c$ strictly between $a$ and $x$:

$$
R_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}(x - a)^{n+1}.
$$

Bounding the $(n+1)$st derivative uniformly over that interval yields a guaranteed error bound:

$$
\bigl|R_n(x)\bigr| \le \frac{M}{(n+1)!}\,|x - a|^{n+1},
\qquad
M \ge \max_{t \text{ between } a \text{ and } x} \bigl|f^{(n+1)}(t)\bigr|.
$$

**Example at $x = 0.2$.** For $f(x) = e^{-x}$ around $a = 0$, compare the exact value with $P_1(0.2)$ and $P_2(0.2)$:

$$
\begin{aligned}
e^{-0.2} &\approx 0.818731, \\
P_1(0.2) &= 1 - 0.2 = 0.800000, \qquad \bigl|e^{-0.2} - P_1(0.2)\bigr| \approx 0.018731, \\
P_2(0.2) &= 1 - 0.2 + \frac{0.2^2}{2} = 0.820000, \qquad \bigl|e^{-0.2} - P_2(0.2)\bigr| \approx 0.001269.
\end{aligned}
$$

To certify $P_2(0.2)$, note that $f'''(t) = -e^{-t}$ satisfies $|f'''(t)| = e^{-t} \le e^0 = 1$ for every $t \in [0, 0.2]$, so $M = 1$ is valid:

$$
\bigl|R_2(0.2)\bigr| \le 1 \cdot \frac{0.2^3}{3!} = \frac{0.008}{6} \approx 0.001333.
$$

The actual error $0.001269$ sits below the bound $0.001333$, as the theorem guarantees. Each extra term in this Maclaurin series reduces the error by roughly a factor of $\frac{x}{n+1}$, which is why only two or three terms suffice when $|x|$ is small.

## Using the bound: three common linearizations

**First-order decay.** For a quantity decaying as $e^{-kt}$, the fraction lost by time $t$ is $1 - e^{-kt} \approx kt$. With synthetic rate constant $k = 0.1\,\mathrm{d}^{-1}$ over $t = 0.5\,\mathrm{d}$ (so $kt = 0.05$), the linear estimate, exact loss, relative error and quadratic remainder bound compare as

$$
\begin{aligned}
\text{linear estimate:}\quad & kt = 0.0500, \\
\text{exact loss:}\quad & 1 - e^{-0.05} \approx 0.04877, \\
\text{relative error:}\quad & \frac{0.0500 - 0.04877}{0.04877} \approx 2.5\%, \\
\text{Lagrange bound:}\quad & \bigl|R_1(kt)\bigr| \le \frac{(kt)^2}{2} = \frac{0.05^2}{2} = 0.00125.
\end{aligned}
$$

Dividing the bound $\frac{(kt)^2}{2}$ by the leading signal $kt$ shows why the relative error is approximately $\frac{kt}{2}$: "linear decay" is reliable precisely while the dimensionless product $kt$ remains small.

**Log ratios.** Approximating $\ln(1 + x) \approx x$ asserts that a small fractional change $x$ is nearly a difference of natural logarithms, with $|R_1(x)| \le \frac{x^2}{2}$ for $x \ge 0$ because $\left|\frac{d^2}{dt^2}\ln(1+t)\right| = \frac{1}{(1+t)^2} \le 1$ on $[0, x]$:

$$
\begin{aligned}
x = 0.05\ (5\%\text{ increase}): &\quad \ln(1.05) \approx 0.04879 \text{ vs. } 0.05 \quad (2.5\%\text{ relative error}), \\
x = 0.50\ (50\%\text{ increase}): &\quad \ln(1.50) \approx 0.4055 \text{ vs. } 0.50 \quad (23\%\text{ off}).
\end{aligned}
$$

Logarithmic scales are used for fold changes partly because they convert multiplicative ratios into exact differences $\ln(y_2/y_1) = \ln y_2 - \ln y_1$ without needing any linear approximation.

**Small angles.** Because $P_2(\theta) = \theta$ for $\sin\theta$ in radians and $|\frac{d^3}{d\theta^3}\sin\theta| = |\cos\theta| \le 1$, the cubic remainder bound applies directly to the linear formula $\sin\theta \approx \theta$ used in optics, pendulums and levers:

$$
\bigl|\sin\theta - \theta\bigr| \le \frac{|\theta|^3}{6}
\qquad (\theta\text{ in radians}).
$$

At $\theta = 10^\circ = \frac{\pi}{18} \approx 0.17453\,\mathrm{rad}$, $\sin\theta \approx 0.17365$; the relative error is $\frac{\theta - \sin\theta}{\sin\theta} \approx 0.51\%$, closely predicted by $\frac{\theta^2}{6} \approx 0.51\%$.

## Interpretation: what the bound buys

A bound is a guarantee, not an estimate: the actual error cannot exceed it under the stated hypotheses. That makes the Lagrange remainder the right tool when an approximation sits inside a calculation whose result matters, such as the amount of a synthetic reagent or a tolerance on a calibrated response. When the bound is loose, the actual error may be substantially smaller, but you only know how much smaller by computing the exact value or a tighter estimate.

## Approximations inside larger calculations

An approximation's error does not stay put. If a linearized term is multiplied by a large scale factor $C$, its absolute error scales as $C\,|R_n(x)|$; if it is subtracted from a nearly equal quantity, catastrophic cancellation can inflate its relative error dramatically. A practical habit is to propagate the remainder bound through the subsequent algebra, or to evaluate the full expression once with the exact function as an independent check. When the exact check and the approximation agree within the needed tolerance, the simpler formula can be used with confidence; when they do not, the remainder formula identifies which next term to keep.

## Common mistakes

- Using degrees instead of radians in $\sin\theta \approx \theta$, which breaks $\frac{d}{d\theta}\sin\theta = \cos\theta$.
- Forgetting the factorial $(n+1)!$ in the denominator of the Lagrange remainder.
- Bounding $\left|f^{(n+1)}(t)\right|$ only at the expansion center $a$ instead of over the entire closed interval between $a$ and $x$.
- Applying a linearization outside the range where its error bound was checked.

## Worked example

**Problem.** A synthetic protocol approximates the fraction of a reagent remaining after time $t$ as $P_1(kt) = 1 - kt$. For what dimensionless values of $kt \ge 0$ is this linear formula guaranteed to stay within $1\%$ absolute error ($0.01$) of $e^{-kt}$?

**Step 1: remainder bound.** Write $u = kt \ge 0$ and $f(u) = e^{-u}$. Since $f''(s) = e^{-s}$ satisfies $|f''(s)| = e^{-s} \le 1$ for every $s \in [0, u]$, taking $M = 1$ in the degree-$1$ Lagrange remainder gives

$$
\bigl|e^{-kt} - (1 - kt)\bigr| = \bigl|R_1(kt)\bigr| \le \frac{1 \cdot (kt)^2}{2!} = \frac{(kt)^2}{2}.
$$

**Step 2: solve for the tolerance threshold.** Requiring the guaranteed bound to be at most $0.01$ yields

$$
\frac{(kt)^2}{2} \le 0.01
\implies (kt)^2 \le 0.02
\implies kt \le \sqrt{0.02} \approx 0.141.
$$

**Step 3: interpret in time units.** With synthetic decay rate $k = 0.1\,\mathrm{d}^{-1}$, the linear formula is guaranteed to stay within $0.01$ ($1\%$ absolute) for

$$
t \le \frac{\sqrt{0.02}}{0.1} \approx 1.41\,\mathrm{days}.
$$

Beyond $t = 1.41\,\mathrm{days}$, either use the full exponential $e^{-kt}$ or add the quadratic term $+\frac{(kt)^2}{2}$ and recompute the cubic remainder bound.

## Limits of this lesson

All parameters are synthetic. The lesson covers single-variable Taylor polynomials about a point; convergence of the full infinite Taylor series and multivariable Taylor expansions are not covered here.
