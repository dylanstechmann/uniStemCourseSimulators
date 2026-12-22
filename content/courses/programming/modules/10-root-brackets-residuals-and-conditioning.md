# Root brackets, residuals and conditioning

**Status:** original formative instruction with substantial AI assistance. All functions and thresholds below are synthetic. Root finding asks which input makes a declared model equal a target. It does not identify a real biological parameter unless the model and measurements support that interpretation.

## Learning objectives

1. Trace bisection updates and derive an interval-based error bound.
2. Diagnose a false bracket, an invalid Newton step or an ambiguous stopping condition.
3. Distinguish a small residual from a small parameter error using local sensitivity.

## Start with an equation and a domain

Write a target problem as $f(x)=0$. The variable has a meaning and permitted domain; $f$ has a scale and perhaps units. A synthetic saturation law $y(c) = \frac{c}{2 + c}$ is defined for $c \ge 0$. To find the concentration at half response, solve

$$
f(c) = \frac{c}{2 + c} - 0.5 = 0, \qquad c \in [0, \infty).
$$

A bracket $[0, 6]$ has $f(0) = -0.5 < 0$ and $f(6) = 0.25 > 0$. Because $f$ is continuous on $[0, 6]$ and changes sign ($f(0)\,f(6) < 0$), the Intermediate Value Theorem guarantees at least one root $r \in (0, 6)$; here the unique solution is $c = 2$.

Opposite signs alone do not prove a root without continuity. The function $g(x) = \frac{1}{x - 1}$ has opposite signs at $x = 0$ ($g(0) = -1$) and $x = 2$ ($g(2) = +1$), yet is undefined at the pole $x = 1$ and never equals zero. Applying a sign-based solver across that discontinuity can return a misleading location or encounter division by zero. Domain inspection is a mathematical prerequisite, not a cosmetic programming check.

An even-multiplicity root can also lack a sign change: $h(x) = (x - 2)^2$ equals zero at $x = 2$ while remaining nonnegative on both sides. A bracketed sign method may reject an interval containing that root. This does not show that roots are absent; it shows that this particular method's assumptions are absent. Monotonicity gives additional information when uniqueness matters.

## Bisection preserves a justified interval

For a continuous function with an opposite-sign bracket $[a_0, b_0]$ ($f(a_0)\,f(b_0) < 0$), evaluate the midpoint $m = (a + b)/2$. If $f(m) = 0$, the exact computed midpoint is a root under the model. Otherwise keep the half-interval whose endpoints still have opposite signs. Each update halves the interval width. After $k$ completed interval halvings, the bracket width $w_k$ and guaranteed distance from the final interval's midpoint $m_k = (a_k + b_k)/2$ to any root $r \in [a_k, b_k]$ satisfy

$$
w_k = b_k - a_k = \frac{b_0 - a_0}{2^k}, \qquad |m_k - r| \le \frac{w_k}{2} = \frac{b_0 - a_0}{2^{k+1}}, \qquad k \ge \left\lceil \log_2\!\left(\frac{b_0 - a_0}{2\epsilon}\right)\right\rceil,
$$

where the rightmost inequality gives the minimum number of halvings needed to guarantee $|m_k - r| \le \epsilon$.

That last distinction matters when counting iterations. In this lesson, $k$ counts completed interval halvings, and the reported estimate is the midpoint $m_k$ of the retained final interval $[a_k, b_k]$. It is not necessarily the midpoint evaluated during the last update. State the convention before attaching a factor of two to an error bound.

An implementation also needs finite endpoint values, an iteration limit and a policy for stalled midpoints at floating-point resolution. Multiplying huge function values to compare signs ($f(a)\,f(m) < 0$) can overflow; comparing signs directly avoids that particular failure. A routine should report nonconvergence explicitly. A numerical answer without its convergence status hides whether the stated tolerance was reached.

## Newton uses a different kind of information

Newton–Raphson linearizes $f$ about the current iterate $x_k$ via its tangent line $f(x_k) + f'(x_k)(x - x_k) = 0$, giving the update

$$
x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}.
$$

Near a simple root $r$ ($f(r) = 0$, $f'(r) \ne 0$) with $f \in C^2$, define the error $e_k = x_k - r$. Expanding $f(x_k) = f'(r)e_k + \frac{1}{2}f''(r)e_k^2 + O(e_k^3)$ and $f'(x_k) = f'(r) + f''(r)e_k + O(e_k^2)$ yields **local quadratic convergence**:

$$
e_{k+1} = e_k - \frac{f'(r)e_k + \frac{1}{2}f''(r)e_k^2 + O(e_k^3)}{f'(r) + f''(r)e_k + O(e_k^2)} = \frac{f''(r)}{2f'(r)}\,e_k^2 + O(e_k^3) \implies |e_{k+1}| \approx \frac{|f''(r)|}{2|f'(r)|}\,|e_k|^2.
$$

Each step roughly doubles the number of accurate digits once $|e_k|$ is sufficiently small. For $f(x) = x^2 - 2$ and $x_0 = 1$, the first update is $x_1 = 1 - (-1)/2 = 1.5$, and the second is $x_2 = 1.5 - 0.25/3 \approx 1.416667$. However, a zero derivative ($f'(x_k) = 0$) makes the step undefined, and even a nonzero derivative can step outside the physical domain.

For the saturation model $f(c) = \frac{c}{2+c} - \frac{1}{2}$, differentiating gives $f'(c) = \frac{2}{(2+c)^2}$. Starting at $c_0 = 10$ gives $f(10) = \frac{1}{3}$ and $f'(10) = \frac{2}{12^2} = \frac{1}{72}$, so the unguarded Newton step overshoots to

$$
c_1 = 10 - \frac{1/3}{1/72} = 10 - 24 = -14 \notin [0, \infty).
$$

A negative concentration is not justified by the fact that the update formula was executed correctly. A safeguarded method retains a valid bracket and accepts a Newton step only when the proposed iterate stays inside the bracket and decreases the residual sufficiently. The stopping and rejection rules must be explicit.

## Residual scale and parameter scale

The residual is $f(\hat{x})$, while the parameter error is $e = \hat{x} - r$. Near a simple root $r$, first-order Taylor expansion connects residual magnitude to parameter error through the local slope $f'(r)$:

$$
f(\hat{x}) \approx f'(r)(\hat{x} - r) \implies |\hat{x} - r| \approx \frac{|f(\hat{x})|}{|f'(r)|}.
$$

Therefore a small residual may correspond to a large parameter error whenever $|f'(r)|$ is small (ill-conditioned root finding, culminating in infinite sensitivity at a multiple root where $f'(r) = 0$). Rescaling the equation $f \mapsto \alpha f$ multiplies the residual by $|\alpha|$ without changing its root $r$. A universal residual threshold such as “below one thousandth” has no meaning without a declared function scale.

Consider $f(x) = 0.001(x - 2)$. At $\hat{x} = 3$, the residual is $|f(3)| = 0.001$ while the parameter error is $|\hat{x} - 2| = 1$. Multiplying the function by $1000$ makes the residual $1$ at the exact same estimate. Both equations have the same root $r = 2$. A bracket-width stopping condition addresses location directly; a residual condition addresses the equation value. Using both can be useful, but neither repairs an invalid model or discontinuity.

## Worked example

Use $f(x) = x^2 - 2$ on $[1, 2]$. The first midpoint $1.5$ has positive residual ($f(1.5) = 0.25 > 0$), so retain $[1, 1.5]$. The next midpoint $1.25$ has negative residual ($f(1.25) = -0.4375 < 0$), so retain $[1.25, 1.5]$. After $k = 2$ halvings the width is $w_2 = 1/2^2 = 0.25$ and the final midpoint is $m_2 = 1.375$, with location error bound $w_2/2 = 0.125$. Its actual error from $\sqrt{2}$ is $|1.375 - \sqrt{2}| \approx 0.039214$, smaller than the bound.

Starting instead with $[0, 4]$, $k = 8$ halvings give width $4/256 = 0.015625$ and final-midpoint error bound $4/512 = 0.0078125$. To guarantee a bound no greater than $\epsilon = 0.001$, solve $4 / 2^{k+1} \le 0.001$, which gives $2^{k+1} \ge 4000$, so $k + 1 \ge \lceil \log_2 4000 \rceil = 12$ and the minimum integer is $k = 11$. These bounds require the valid root-containing interval to be preserved at every update. They are deterministic algorithmic guarantees, not confidence intervals for an estimated physical parameter.

## Common mistakes

Ignoring continuity, using a derivative at a pole, confusing the last evaluated midpoint with the final interval midpoint, and accepting a step outside the domain all break the argument. A tiny residual can also be caused by scaling. An unchanged printed value can hide ongoing changes beneath display precision; convergence checks use internal values and stated scales.

## Limits of this lesson

This lesson covers scalar deterministic models, not multidimensional roots or uncertainty propagation through fitted models. Choices assess solver decisions and numbers assess traces; no learner solver runs on the server. The official [SciPy bisection documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.bisect.html) is a link-only reference for continuity, bracket and convergence conventions. Original examples are CC BY 4.0 and unreviewed; no source code or documentation example was copied.
