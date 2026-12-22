# Accumulation, the fundamental theorem and substitution

A rate curve answers how quickly a quantity changes at an instant; its integral answers how much change accumulates over an interval. A definite integral is a signed sum with a limiting definition, not simply an instruction to find an antiderivative. This lesson connects those viewpoints, differentiates accumulated quantities with changing bounds and derives substitution from the chain rule. All flows and functions are synthetic. The models teach accumulation and units, not instructions for dosing, infusion or operating a pump.

## Learning objectives

1. Interpret a definite integral through signed sums and recover accumulated change.
2. Differentiate an accumulation function, including changing upper and lower bounds.
3. Change variables in a definite integral and calculate an average rate.

## From small intervals to an integral

Partition $[a, b]$ into $n$ subintervals $[t_{i-1}, t_i]$ of widths $\Delta t_i = t_i - t_{i-1}$ and choose a sample point $t_i^* \in [t_{i-1}, t_i]$ in each. The Riemann sum $\sum_{i=1}^n v(t_i^*)\,\Delta t_i$ approximates the signed accumulation of a rate $v$. Under integrability conditions (for instance, whenever $v$ is continuous or piecewise continuous on $[a, b]$), refining the mesh $\|\Delta\| = \max_i \Delta t_i \to 0$ defines the definite integral:

$$
\int_a^b v(t)\,dt = \lim_{\|\Delta\| \to 0} \sum_{i=1}^n v(t_i^*)\,\Delta t_i.
$$

Its units are rate units multiplied by time units. Intervals where $v(t) > 0$ add to the accumulated state, and intervals where $v(t) < 0$ subtract from it.

Consider a synthetic volume rate $v(t) = 6t - t^2\,\mathrm{mL/min}$ on $[0, 6]$ minutes, where the numerical coefficients carry the units required for dimensional consistency. Because $v(t) = t(6 - t) \ge 0$ on $[0, 6]$, the flow is nonnegative everywhere on the window, with $v(0) = 0$, $v(3) = 9$, and $v(6) = 0\,\mathrm{mL/min}$. A single midpoint rectangle over $[0, 6]$ estimates $9 \times 6 = 54\,\mathrm{mL}$, substantially overestimating this concave-down profile because the rate peaks at the midpoint. That rectangle is a coarse one-sample approximation, not the exact accumulation.

## Two parts of the fundamental theorem

If $v$ is continuous on an interval containing $a$, define the accumulation function $F(t) = \int_a^t v(s)\,ds$. Part I of the Fundamental Theorem of Calculus proves that $F$ is differentiable and recovers the integrand at the moving upper limit:

$$
F(t) = \int_a^t v(s)\,ds \implies F'(t) = v(t).
$$

Here $s$ is a dummy integration variable while $t$ sets the upper boundary. Part II states that if $A$ is any antiderivative of $v$ on $[a, b]$ ($A'(t) = v(t)$), then

$$
\int_a^b v(t)\,dt = A(b) - A(a).
$$

Any additive constant $C$ in $A(t) + C$ cancels in $(A(b) + C) - (A(a) + C)$; a definite integral evaluates to a specific number with units, never an indefinite family with $+C$.

For $v(t) = 6t - t^2$, choose the antiderivative $A(t) = 3t^2 - \frac{t^3}{3}$. Over $[0, 6]$, the exact accumulated volume is

$$
\int_0^6 (6t - t^2)\,dt = \left[3t^2 - \frac{t^3}{3}\right]_0^6 = 108 - 72 = 36\,\mathrm{mL}.
$$

If the initial reservoir volume is $V(0) = 10\,\mathrm{mL}$ and $v(t)$ is the net inflow rate, then the final volume is $V(6) = 10 + 36 = 46\,\mathrm{mL}$: the integral gives the net change, not the final state. At $t = 3\,\mathrm{min}$, the accumulation from zero is $A(3) - A(0) = 27 - 9 = 18\,\mathrm{mL}$, and its instantaneous slope is $F'(3) = v(3) = 9\,\mathrm{mL/min}$.

## Average rate and an existence statement

The time-average value of an integrable rate $v$ over $[a, b]$ divides the total signed accumulation by the interval duration:

$$
\bar{v} = \frac{1}{b - a}\int_a^b v(t)\,dt.
$$

For $v(t) = 6t - t^2$ on $[0, 6]$, the average rate is $\bar{v} = \frac{36}{6} = 6\,\mathrm{mL/min}$. By the Mean Value Theorem for Integrals, a continuous rate on $[a, b]$ attains its average value at least once inside $[a, b]$. Solving $6t - t^2 = 6$ via the quadratic formula gives

$$
t^2 - 6t + 6 = 0 \implies t = \frac{6 \pm \sqrt{36 - 24}}{2} = 3 \pm \sqrt{3} \in [0, 6].
$$

Both $t \approx 1.268$ and $t \approx 4.732$ lie in $[0, 6]$: the theorem guarantees existence, not uniqueness, and the average rate $\bar{v} = 6$ does not equal the midpoint value $v(3) = 9$.

An average rate is likewise not the unweighted arithmetic mean of unevenly spaced measurements. Longer intervals carry larger $\Delta t_i$ weights than shorter intervals, so numerical integration of data must use the measurement timestamps rather than only the list of rate readings.

## Moving bounds add chain factors

When the upper limit of an integral is a differentiable function $u(t)$, composing $F(u) = \int_a^u v(s)\,ds$ with $u(t)$ applies the chain rule together with FTC Part I:

$$
\frac{d}{dt}\int_a^{u(t)} v(s)\,ds = v(u(t))\,u'(t).
$$

For $H(t) = \int_0^{t^2} e^{-s}\,ds$, taking $u(t) = t^2$ yields

$$
H'(t) = e^{-t^2}\cdot\frac{d}{dt}(t^2) = 2t e^{-t^2}.
$$

At $t = 1$, $H'(1) = 2/e \approx 0.735759$. Direct integration gives $H(t) = 1 - e^{-t^2}$, whose derivative is indeed $2t e^{-t^2}$; omitting the inner derivative $2t$ would miss the chain factor.

When both bounds depend differentiably on $t$, splitting the integral at any fixed point $c$ inside the continuity domain gives $M(t) = \int_c^{b(t)} v(s)\,ds - \int_c^{a(t)} v(s)\,ds$, yielding the Leibniz boundary rule:

$$
\frac{d}{dt}\int_{a(t)}^{b(t)} v(s)\,ds = v(b(t))\,b'(t) - v(a(t))\,a'(t).
$$

For $M(t) = \int_t^{2t} s^2\,ds$, this formula immediately yields

$$
M'(t) = (2t)^2 \cdot 2 - t^2 \cdot 1 = 8t^2 - t^2 = 7t^2,
$$

so $M'(2) = 7(4) = 28$. The subtraction arises from the moving lower bound, and the factor $2$ comes from the upper bound $b(t) = 2t$. Evaluating $M(t) = \left[\frac{s^3}{3}\right]_t^{2t} = \frac{7}{3}t^3$ directly confirms $M'(t) = 7t^2$.

## Substitution is reversed composition

Differentiating a composition $G(u(t))$ produces $G'(u(t))\,u'(t)$. Integrating both sides over $[a, b]$ with FTC Part II gives the change-of-variables (substitution) rule for definite integrals, whenever $u'$ is continuous on $[a, b]$ and $f = G'$ is continuous on the range of $u$:

$$
\int_a^b f(u(t))\,u'(t)\,dt = \int_{u(a)}^{u(b)} f(u)\,du.
$$

In $\int_0^2 \frac{2t}{1 + t^2}\,dt$, set $u = 1 + t^2$ so $du = 2t\,dt$; the limits transform from $t = 0, 2$ to $u(0) = 1$ and $u(2) = 5$:

$$
\int_0^2 \frac{2t}{1 + t^2}\,dt = \int_1^5 \frac{1}{u}\,du = \bigl[\ln u\bigr]_1^5 = \ln 5 \approx 1.609438.
$$

Because $u = 1 + t^2 \ge 1 > 0$ throughout $[0, 2]$, the logarithm has no domain issue. For the corresponding indefinite family, $\int \frac{2t}{1 + t^2}\,dt = \ln(1 + t^2) + C$, which differentiates back to $\frac{2t}{1 + t^2}$.

Changing variables in a definite integral requires transforming both the differential and the bounds; leaving the original bounds $0$ and $2$ on the $u$-integral evaluates the wrong interval. For $\int_0^3 (2s + 1)^2\,ds$, setting $u = 2s + 1$ gives $ds = \frac{du}{2}$ and bounds $u(0) = 1$, $u(3) = 7$:

$$
\int_0^3 (2s + 1)^2\,ds = \frac{1}{2}\int_1^7 u^2\,du = \frac{1}{2}\left[\frac{u^3}{3}\right]_1^7 = \frac{343 - 1}{6} = 57.
$$

## Worked example

Let a synthetic state satisfy $x'(t) = \frac{2t}{1 + t^2}$ with initial value $x(0) = 4$. Integrating from $0$ to $2$ yields the net change $\Delta x = \int_0^2 \frac{2t}{1 + t^2}\,dt = \ln 5$, so the state at $t = 2$ and the average rate on $[0, 2]$ are

$$
x(2) = x(0) + \int_0^2 x'(t)\,dt = 4 + \ln 5 \approx 5.609438,
\qquad
\bar{x}' = \frac{1}{2 - 0}\int_0^2 x'(t)\,dt = \frac{\ln 5}{2} \approx 0.804719.
$$

Differentiating the explicit state trajectory $x(t) = 4 + \ln(1 + t^2)$ recovers $x'(t) = \frac{2t}{1 + t^2}$ and checks $x(0) = 4$. Initial state, accumulated change, and average rate are three distinct but tightly coupled quantities.

## Common mistakes

- Reporting the accumulated change $\int_a^b v(t)\,dt$ as the final state without adding the initial condition $x(a)$.
- Appending an arbitrary constant $+C$ to the numerical value of a definite integral.
- Dropping a chain factor $b'(t)$ or the minus sign on the lower-bound term $-v(a(t))a'(t)$ when differentiating moving limits.
- Substituting $u = g(t)$ into the integrand while keeping the old $t$-bounds on the definite integral.
- Assuming that the midpoint rate $v\!\left(\frac{a+b}{2}\right)$ equals the time average $\bar{v}$.

## Limits of this lesson

The fundamental-theorem and Leibniz-rule calculations assume continuous rates and differentiable bounds as stated. Real sampled signals require interpolation and uncertainty decisions. Integrating a constructed model establishes neither a measured volume nor the behavior of a real physical process.
