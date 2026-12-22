# Curve shape, critical points and constrained optimization

A derivative tells us where a quantity is increasing, but locating its largest value requires more than setting the derivative to zero. Feasible boundaries, points where a derivative fails and the shape between candidates all matter. This lesson uses sign analysis to connect first and second derivatives to graph shape, then minimizes a geometric cost after eliminating a constraint. The functions, dimensions and objectives are synthetic. A mathematically optimal design within a stated model is not evidence that a real design is safe, feasible or optimal under omitted constraints.

## Learning objectives

1. Use derivative signs to identify increasing intervals, local extrema and concavity.
2. Compare interior candidates and feasible endpoints for an absolute optimum.
3. Eliminate a geometric constraint before optimizing and interpret model-dependent conclusions.

## First derivative: intervals before labels

Let $f(x) = x^3 - 6x^2 + 9x + 1$ on the closed interval $[0, 3]$. Differentiating and factoring immediately exposes the sign structure of $f'$:

$$
f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3).
$$

On $(0, 1)$, both $(x - 1)$ and $(x - 3)$ are negative, so $f'(x) > 0$ and $f$ is strictly increasing. On $(1, 3)$, $(x - 1) > 0$ while $(x - 3) < 0$, so $f'(x) < 0$ and $f$ is strictly decreasing. Because $f'$ changes sign from positive to negative across $x = 1$, the first-derivative test certifies $x = 1$ as a strict local maximum. At $x = 3$, $f'(3) = 0$ as well, and $x = 3$ is simultaneously the right endpoint of the feasible interval $[0, 3]$.

Fermat's theorem states that every interior local extremum where $f$ is differentiable must satisfy $f'(c) = 0$, yet the converse is false: vanishing derivative is only a candidate screen. For $g(x) = x^3$, we have $g'(0) = 0$, while $g'(x) = 3x^2 > 0$ for all $x \ne 0$, so $g$ increases monotonically through $0$ with no local extremum. Conversely, $h(x) = |x|$ attains its global minimum at $x = 0$ where $h'(0)$ does not exist. A complete critical-point search on $[a, b]$ therefore gathers all interior points where $f'(x) = 0$ or $f'(x)$ is undefined together with the endpoints $a$ and $b$.

## Absolute extrema on a closed interval

By the Extreme Value Theorem, every continuous function $f$ on a closed, bounded interval $[a, b]$ attains both an absolute maximum and an absolute minimum on $[a, b]$. Evaluating the cubic $f(x) = x^3 - 6x^2 + 9x + 1$ at every candidate in $\{0, 1, 3\}$ gives

$$
f(0) = 1, \qquad f(1) = 1 - 6 + 9 + 1 = 5, \qquad f(3) = 27 - 54 + 27 + 1 = 1.
$$

Thus the absolute maximum is $5$ at $x = 1$, while the absolute minimum value $1$ is attained at both endpoints $x = 0$ and $x = 3$. Reporting only one minimizer would omit an equally optimal feasible choice: the Extreme Value Theorem guarantees existence of global extrema, not uniqueness, and direct value comparison identifies the winners.

The domain topology is part of the optimization specification. On the open interval $(0, 1)$, the continuous function $u(x) = x$ is bounded between $0$ and $1$ ($\inf_{(0,1)} u = 0$, $\sup_{(0,1)} u = 1$), yet neither bound is attained at any $x \in (0, 1)$. Likewise, if a physical design variable must remain strictly positive, a limiting optimum at $0$ is not an attainable feasible design. Always record whether boundary points belong to the feasible set before comparing values.

## Second derivative and inflection

Differentiating $f'(x) = 3x^2 - 12x + 9$ yields the second derivative

$$
f''(x) = 6x - 12 = 6(x - 2).
$$

We have $f''(x) < 0$ for $x < 2$ (concave down, slope decreasing) and $f''(x) > 0$ for $x > 2$ (concave up, slope increasing). Because $f''$ changes sign across $x = 2$, the point $(2, f(2)) = (2, 3)$ is an inflection point. Finding $f''(c) = 0$ alone never proves an inflection point: $q(x) = x^4$ has $q''(x) = 12x^2$, which vanishes at $x = 0$ yet remains nonnegative on both sides, so $x^4$ is concave up across $0$ and has no inflection there.

At an interior stationary point $c$ with $f'(c) = 0$, the second-derivative test classifies strict local extrema via the local quadratic approximation $f(c + h) \approx f(c) + \frac{1}{2}f''(c)h^2$:

$$
f'(c) = 0 \;\text{ and }\; f''(c) > 0 \implies \text{strict local minimum},
\qquad
f'(c) = 0 \;\text{ and }\; f''(c) < 0 \implies \text{strict local maximum}.
$$

When $f''(c) = 0$, the test is inconclusive and one must examine the sign of $f'$ around $c$ (or higher derivatives). Concavity governs how the slope changes, not the sign of the slope itself: on $(2, 3)$, our cubic has $f'(x) < 0$ and $f''(x) > 0$, so it is simultaneously decreasing and concave up.

## Feasible boundaries can decide the answer

Consider the synthetic quadratic cost $C(p) = 4p^2 - 12p + 15$ on the bounded feasible interval $0 \le p \le 1$. Setting the derivative to zero gives

$$
C'(p) = 8p - 12 = 0 \implies p = 1.5 \notin [0, 1].
$$

Because $C'(p) = 8p - 12 \le -4 < 0$ throughout $[0, 1]$, the cost decreases strictly across the entire feasible domain. The constrained minimum therefore occurs at the right boundary $p = 1$, where $C(1) = 4 - 12 + 15 = 7$; the unconstrained vertex $p = 1.5$ is infeasible and irrelevant to the stated problem. This illustrates the mathematical pattern behind the compact course case on constrained design, using synthetic cost coefficients rather than measured costs.

## Eliminate a geometric constraint

A closed right circular cylinder of radius $r > 0$ and height $h > 0$ has volume $V = \pi r^2 h$ and total surface area $S = 2\pi r^2 + 2\pi r h$. Fixing the volume at $V = 16\pi\,\mathrm{cm}^3$ eliminates $h$ in terms of $r$:

$$
\pi r^2 h = 16\pi \implies h = \frac{16}{r^2},
\qquad
S(r) = 2\pi r^2 + 2\pi r\left(\frac{16}{r^2}\right) = 2\pi r^2 + \frac{32\pi}{r} \qquad (r > 0).
$$

Differentiating $S(r)$ twice on $(0, \infty)$ locates and certifies the stationary point:

$$
S'(r) = 4\pi r - \frac{32\pi}{r^2} = 0 \implies r^3 = 8 \implies r = 2\,\mathrm{cm},\quad h = \frac{16}{2^2} = 4\,\mathrm{cm},
$$

$$
S''(r) = 4\pi + \frac{64\pi}{r^3} > 0 \qquad \forall r > 0.
$$

Because $S''(r) > 0$ on the entire open domain $(0, \infty)$ and $S(r) \to +\infty$ as $r \to 0^+$ or $r \to +\infty$, the stationary point $r = 2\,\mathrm{cm}$ is the unique global minimizer, with minimum area

$$
S(2) = 2\pi(4) + \frac{32\pi}{2} = 24\pi \approx 75.398224\,\mathrm{cm}^2.
$$

The proportion $h = 2r$ depends strictly on counting both circular caps and assigning uniform cost per unit area. An open-top vessel, different material costs for walls and ends, or a ceiling on $h$ changes either the objective or the feasible set. Always state the objective, units, and every constraint before differentiating.

## Worked example

Suppose the same fixed-volume cylinder ($V = 16\pi\,\mathrm{cm}^3$) must additionally satisfy a height cap $h \le 1\,\mathrm{cm}$. Substituting $h = 16 / r^2$ translates this constraint into a lower bound on the radius:

$$
\frac{16}{r^2} \le 1 \implies r^2 \ge 16 \implies r \ge 4\,\mathrm{cm}.
$$

Thus feasible radii satisfy r ≥ 4 cm, which excludes the unconstrained optimum $r = 2\,\mathrm{cm}$. For every $r \ge 4$, we have $r^3 \ge 64 > 8$, so

$$
S'(r) = 4\pi\left(r - \frac{8}{r^2}\right) > 0 \qquad \forall r \ge 4.
$$

Because $S(r)$ is strictly increasing on $[4, \infty)$, the constrained global minimum is attained at the boundary $r = 4\,\mathrm{cm}$, $h = 1\,\mathrm{cm}$:

$$
S(4) = 2\pi(4)^2 + 2\pi(4)(1) = 32\pi + 8\pi = 40\pi\,\mathrm{cm}^2.
$$

The new feasible minimum $40\pi\,\mathrm{cm}^2$ exceeds $24\pi\,\mathrm{cm}^2$ because restricting an objective to a smaller feasible subset can never lower its minimum.

## Common mistakes

- Treating every solution of $f'(c) = 0$ as a local extremum without checking a sign change or second derivative.
- Omitting endpoints or feasible points where $f'$ does not exist when searching for absolute extrema.
- Declaring an inflection point from $f''(c) = 0$ without verifying that $f''$ changes sign across $c$.
- Retaining an unconstrained stationary point that lies outside the feasible domain.
- Differentiating before writing all constraints or silently altering the objective function.

## Limits of this lesson

The examples use exact single-variable functions and idealized geometry. Real design problems involve parameter uncertainty, discrete choices, non-smooth constraints, and competing multi-objective tradeoffs omitted here. These are synthetic calculus exercises, not engineering specifications or validated experimental choices.
