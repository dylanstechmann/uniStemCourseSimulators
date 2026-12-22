# Piecewise rates, signed accumulation and integral hypotheses

A negative rate subtracts from a state. It still contributes positively to total travel or total throughput when direction is ignored. A discontinuity in a rate can leave accumulation continuous while destroying its derivative at one instant. These distinctions matter before choosing an antiderivative or a numerical rule. This reading strengthens the [fundamental-theorem sequence](10-accumulation-ftc-and-substitution.md) with explicit sums, sign changes and a proof of the local theorem. All rates are constructed mathematical functions, with no device or biological interpretation.

## Derive an integral from a finite sum

Let $v(t) = 2t - 2$ on $0 \le t \le 3$, with time $t$ in seconds and velocity $v$ in $\mathrm{m/s}$ (coefficients carry the corresponding units). Divide $[0, 3]$ into $n$ equal subintervals of width $h = \frac{3}{n}$, with grid nodes $t_i = \frac{3i}{n}$ for $i = 0, 1, \dots, n$. Using the finite arithmetic summation identity $\sum_{i=1}^n i = \frac{n(n + 1)}{2}$, the right-endpoint Riemann sum evaluates in closed form:

$$
\begin{aligned}
R_n &= \frac{3}{n}\sum_{i=1}^n v\!\left(\frac{3i}{n}\right)
= \frac{3}{n}\sum_{i=1}^n \left(\frac{6i}{n} - 2\right) \\
&= \frac{18}{n^2}\cdot\frac{n(n + 1)}{2} - \frac{3}{n}(2n)
= 9\left(1 + \frac{1}{n}\right) - 6
= 3 + \frac{9}{n}.
\end{aligned}
$$

Passing to the limit $n \to \infty$ gives the exact signed definite integral:

$$
\int_0^3 (2t - 2)\,dt = \lim_{n \to \infty} R_n = \lim_{n \to \infty} \left(3 + \frac{9}{n}\right) = 3\,\mathrm{m}.
$$

Repeating the algebra on the left endpoints $t_{i-1} = \frac{3(i - 1)}{n}$ (using $\sum_{i=1}^n (i - 1) = \frac{n(n - 1)}{2}$) gives the left-endpoint sum

$$
L_n = \frac{3}{n}\sum_{i=1}^n \left(\frac{6(i - 1)}{n} - 2\right) = 3 - \frac{9}{n}.
$$

Because $v'(t) = 2 > 0$, $v$ is strictly increasing on $[0, 3]$, so the left and right sums bracket the exact integral for every $n \ge 1$: $L_n < 3 < R_n$. At $n = 6$, the bounds are $L_6 = 1.5\,\mathrm{m}$ and $R_6 = 4.5\,\mathrm{m}$. Each rectangle over $[0, 1]$ where $v(t) < 0$ contributes a negative signed term; drawing it as positive area silently changes the problem from net displacement to total distance.

Averaging the left and right sums produces the composite trapezoidal rule:

$$
T_n = \frac{L_n + R_n}{2} = \frac{(3 - 9/n) + (3 + 9/n)}{2} = 3
$$

for every $n \ge 1$, because $v$ is affine ($v'' \equiv 0$). The midpoint sum $M_n$ is likewise exact for every $n$. That exactness is specific to affine rates, not a general guarantee for curved or discontinuous data. Deriving the closed-form sum before running software provides an exact verification check. If the right-sum absolute error must be at most $0.1\,\mathrm{m}$, the error formula yields

$$
\left|R_n - 3\right| = \frac{9}{n} \le 0.1 \iff n \ge 90.
$$

The inequality is non-strict because the stated tolerance allows equality ($R_{90} - 3 = 0.1\,\mathrm{m}$).

## Net displacement and total distance

The velocity $v(t) = 2t - 2$ changes sign once on $[0, 3]$, at $t = 1\,\mathrm{s}$. With antiderivative $P(t) = t^2 - 2t$, the signed integral (net displacement) and the absolute integral (total distance traveled) split cleanly at $t = 1$:

$$
\int_0^3 (2t - 2)\,dt = P(3) - P(0) = 3\,\mathrm{m},
$$

$$
\int_0^3 |2t - 2|\,dt
= \int_0^1 (2 - 2t)\,dt + \int_1^3 (2t - 2)\,dt
= 1 + 4 = 5\,\mathrm{m}.
$$

On $[0, 1]$ the signed displacement is $-1\,\mathrm{m}$, and on $[1, 3]$ it is $+4\,\mathrm{m}$; taking the absolute value only *after* integrating gives $\left|\int_0^3 v(t)\,dt\right| = |3| = 3\,\mathrm{m}$, erasing the direction reversal.

With initial position $x(0) = 10\,\mathrm{m}$, the state trajectory is $x(t) = 10 + P(t) = 10 + t^2 - 2t$. Its minimum position is $x(1) = 9\,\mathrm{m}$ at the turning instant $t = 1\,\mathrm{s}$, and its final position is $x(3) = 13\,\mathrm{m}$. State minimum ($9\,\mathrm{m}$), final state ($13\,\mathrm{m}$), net displacement ($3\,\mathrm{m}$), and total distance ($5\,\mathrm{m}$) are four distinct quantities; none can substitute for another. If a cumulative odometer records total travel without reversing, it integrates speed $|v(t)|$ rather than signed velocity $v(t)$.

To integrate $|v(t)|$ in general, locate all sign-change zeros of $v$ on $[a, b]$, split the integral at those roots, and negate every branch where $v(t) < 0$. A zero where $v$ touches the axis without changing sign requires no sign flip. This procedure relies on knowing $v$ continuously; a coarse table of samples can easily miss a brief sign reversal between grid points.

## Why continuity gives the derivative of accumulation

Define the accumulation function $A(t) = \int_a^t v(s)\,ds$ for an integrable rate $v$. For any nonzero increment $h$ with both $t$ and $t + h$ in the domain, additivity of the integral gives $A(t + h) - A(t) = \int_t^{t+h} v(s)\,ds$, and writing $v(t) = \frac{1}{h}\int_t^{t+h} v(t)\,ds$ isolates the difference-quotient error:

$$
\frac{A(t + h) - A(t)}{h} - v(t)
= \frac{1}{h}\int_t^{t+h} \bigl[v(s) - v(t)\bigr]\,ds.
$$

Let $I_h$ denote the closed interval between $t$ and $t + h$ (whether $h > 0$ or $h < 0$, reversing orientation as needed). Bounding the integrand by its supremum on $I_h$ yields

$$
\left|\frac{A(t + h) - A(t)}{h} - v(t)\right|
\le \frac{1}{|h|} \cdot |h| \cdot \sup_{s \in I_h} |v(s) - v(t)|
= \sup_{s \in I_h} |v(s) - v(t)|.
$$

The absolute difference is bounded by the largest local difference $|v(s) - v(t)|$ on the small interval between $t$ and $t + h$. Whenever $v$ is continuous at $t$, this largest local difference vanishes as $h \to 0$, proving Part I of the Fundamental Theorem locally at $t$:

$$
A'(t) = \lim_{h \to 0} \frac{A(t + h) - A(t)}{h} = v(t).
$$

Notice that continuity of $v$ at the single evaluation point $t$ suffices for $A'(t) = v(t)$—no antiderivative formula is needed. Global continuity on $[a, b]$ is a convenient sufficient hypothesis to guarantee $A'(t) = v(t)$ at every interior point, but where $v$ jumps, the local continuity step fails and one must inspect the difference quotient of $A$ directly.

## A jump that accumulation does not erase

Define the piecewise-constant jump rate

$$
q(t) = \begin{cases}
-1, & 0 \le t < 1, \\
2, & 1 \le t \le 3.
\end{cases}
$$

Integrating from $0$ produces the continuous piecewise-linear accumulation function

$$
A(t) = \int_0^t q(s)\,ds = \begin{cases}
-t, & 0 \le t \le 1, \\
-1 + 2(t - 1) = 2t - 3, & 1 \le t \le 3.
\end{cases}
$$

Both branches give $A(1) = -1$, so $A$ is continuous at $t = 1$. However, its one-sided derivatives disagree at the jump:

$$
A_-'(1) = \lim_{h \to 0^-} \frac{A(1 + h) - A(1)}{h} = -1
\ne 2 = \lim_{h \to 0^+} \frac{A(1 + h) - A(1)}{h} = A_+'(1).
$$

Thus $A$ has a sharp corner and no two-sided derivative at $t = 1$. Reassigning the isolated value $q(1)$ to $0$, $2$, or any other finite number does not change $A(t)$ anywhere, because a single-point contribution has zero width, nor can it reconcile the unequal one-sided derivatives.

Over $[0, 3]$, the net integral is $\int_0^3 q(t)\,dt = -1 + 4 = 3$, and the absolute integral is $\int_0^3 |q(t)|\,dt = 1 + 4 = 5$. Matching both the net total ($3$) and total variation ($5$) of the smooth linear rate $v(t) = 2t - 2$ does not imply identical trajectories or differentiability: cumulative endpoint summaries alone cannot uniquely identify the rate history.

## Changing bounds and sign-aware checks

For a continuous rate $v$ and differentiable moving limits $a(t)$ and $b(t)$, combining FTC Part I with the chain rule gives the Leibniz differentiation rule:

$$
\frac{d}{dt}\int_{a(t)}^{b(t)} v(s)\,ds = v(b(t))\,b'(t) - v(a(t))\,a'(t).
$$

For $v(s) = s^2 - 1$, $a(t) = t$, and $b(t) = 2t$, this formula yields

$$
\frac{d}{dt}\int_t^{2t} (s^2 - 1)\,ds
= \bigl((2t)^2 - 1\bigr)(2) - (t^2 - 1)(1)
= (8t^2 - 2) - (t^2 - 1)
= 7t^2 - 1.
$$

Direct integration independently checks the result:

$$
\int_t^{2t} (s^2 - 1)\,ds
= \left[\frac{s^3}{3} - s\right]_t^{2t}
= \left(\frac{8t^3}{3} - 2t\right) - \left(\frac{t^3}{3} - t\right)
= \frac{7}{3}t^3 - t,
$$

whose derivative is indeed $7t^2 - 1$. If either moving endpoint crosses a jump discontinuity of $v$, the continuity hypothesis behind this formula fails there; evaluate the one-sided derivatives directly instead of applying the formula mechanically.

Before accepting an integral calculation, verify units, bound orientation, sign-change zeros, and whether the question requests state, net change, or total absolute accumulation. Cross-check exact models using both finite-sum limits and antiderivatives whenever feasible. The [cumulative accumulation assignment](../assignments/coursework-04-accumulation-and-synthesis.md) applies these checks to distinct rate profiles.

## Provenance and boundary

MIT OCW [18.01SC Single Variable Calculus Fall 2010, Unit 3](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-3-the-definite-integral-and-its-applications/) is a link-only scope comparator for integral definitions, fundamental-theorem reasoning and accumulated quantities. This original explanation, proof and input set were developed with substantial AI assistance; no source problem, diagram or prose was imported. Advanced integration, geometry and series remain in the paired Calculus II package; the pair shares one comparator and claims no two-course equivalence. Broader integration theory, real measurement validation, qualified review and measured workload remain outside this selected lesson. The package is partial and unreviewed.
