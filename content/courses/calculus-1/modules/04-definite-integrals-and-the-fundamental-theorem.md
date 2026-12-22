# Definite integrals and the fundamental theorem

A definite integral accumulates a changing rate over an interval. It can be introduced as a limit of signed sums, calculated with an antiderivative when one is available, or approximated numerically from observations. These are connected views of the same quantity. A rate's units multiply by the independent variable's units, and the sign records whether the modeled state increases or decreases.

## From rate samples to accumulation

Divide the interval $[a, b]$ (here $[0, 6]$ minutes) into $n$ subintervals $[t_{i-1}, t_i]$ of widths $\Delta t_i = t_i - t_{i-1}$, and choose a sample time $t_i^* \in [t_{i-1}, t_i]$ in each piece. On each piece, $\text{rate} \times \text{duration} = r(t_i^*)\,\Delta t_i$ estimates the signed state change. Summing these signed rectangles forms a Riemann sum, and refining the maximum subinterval width $\|\Delta\| = \max_i \Delta t_i \to 0$ defines the definite integral whenever the limit exists:

$$
\int_a^b r(t)\,dt = \lim_{\|\Delta\| \to 0} \sum_{i=1}^n r(t_i^*)\,\Delta t_i.
$$

If a rate $r(t)$ is measured in $\mathrm{mg/min}$ and $dt$ is in $\mathrm{min}$, then the product $r(t)\,dt$ has units $\mathrm{mg}$ and its integral is a net mass change.

Consider a synthetic transfer rate $r(t) = 4 - t\,\mathrm{mg/min}$ for $0 \le t \le 6\,\mathrm{min}$. It begins at $r(0) = 4\,\mathrm{mg/min}$, reaches zero at $t = 4\,\mathrm{min}$, then reverses direction and ends at $r(6) = -2\,\mathrm{mg/min}$. The signed accumulation over $[0, 6]$ is

$$
\int_0^6 (4 - t)\,dt = \left[4t - \frac{t^2}{2}\right]_0^6 = \left(24 - 18\right) - 0 = 6\,\mathrm{mg}.
$$

The positive triangular region on $[0, 4]$ contributes $\int_0^4 (4 - t)\,dt = \frac{1}{2}(4)(4) = 8\,\mathrm{mg}$; the negative triangular region on $[4, 6]$ contributes $\int_4^6 (4 - t)\,dt = -\frac{1}{2}(2)(2) = -2\,\mathrm{mg}$. Their signed sum is $8 + (-2) = 6\,\mathrm{mg}$. If the initial state is $M(0) = 12\,\mathrm{mg}$, then state recovery adds the net change to the initial condition:

$$
M(6) = M(0) + \int_0^6 r(t)\,dt = 12 + 6 = 18\,\mathrm{mg}.
$$

The integral gives the change, not the final state by itself. The total amount transferred in either direction instead integrates the magnitude $|r(t)|$ by splitting at the sign-change zero $t = 4$:

$$
\int_0^6 |4 - t|\,dt = \int_0^4 (4 - t)\,dt + \int_4^6 (t - 4)\,dt = 8 + 2 = 10\,\mathrm{mg}.
$$

Net change and total change answer different questions.

## Two parts of the Fundamental Theorem

For a continuous rate $r$ on $[a, b]$, define its accumulated change from the lower limit $a$ (here $a = 0$) by

$$
F(t) = \int_0^t r(s)\,ds.
$$

**Part I (differentiation of accumulation).** For a small step $h \ne 0$, the incremental accumulation is $F(t + h) - F(t) = \int_t^{t+h} r(s)\,ds \approx r(t)\,h$ because $r$ is continuous near $t$. Dividing by $h$ and taking $h \to 0$ yields the first part of the Fundamental Theorem of Calculus:

$$
F'(t) = \frac{d}{dt}\int_0^t r(s)\,ds = r(t).
$$

The instantaneous slope of accumulated change is the rate at the current upper endpoint. The variable $s$ is a dummy integration variable; $t$ determines the moving upper bound. In this example $F(t) = 4t - \frac{t^2}{2}$, so $F'(t) = 4 - t = r(t)$. At $t = 5\,\mathrm{min}$, accumulation is $F(5) = 20 - 12.5 = 7.5\,\mathrm{mg}$ while the instantaneous rate is $r(5) = -1\,\mathrm{mg/min}$. A positive accumulated total can coexist with a negative current rate because the total reflects the entire prior interval $[0, 5]$.

**Part II (evaluation via any antiderivative).** If $A$ is any antiderivative of $r$ on $[a, b]$ (so $A'(t) = r(t) = F'(t)$), then $F(t)$ and $A(t)$ differ by a constant $C_0$, so $F(t) = A(t) - A(a)$ and therefore

$$
\int_a^b r(t)\,dt = A(b) - A(a).
$$

For the same rate, $A(t) = 4t - \frac{t^2}{2}$, and evaluating $A(6) - A(0)$ gives $6\,\mathrm{mg}$. Any constant added to $A$ cancels when the endpoint values are subtracted:

$$
\bigl(A(b) + C\bigr) - \bigl(A(a) + C\bigr) = A(b) - A(a).
$$

A definite integral is a number with units, not an indefinite family of antiderivatives, so no extra $+C$ belongs in its value.

The sign also depends on bound orientation:

$$
\int_b^a r(t)\,dt = A(a) - A(b) = -\int_a^b r(t)\,dt.
$$

Reversing the bounds reverses the direction of the reported net change. This is an algebraic property of signed accumulation, not a claim that physical time has run backward.

## Approximation and interpretation

For the affine rate $r(t) = 4 - t$ on $[0, 6]$, a single midpoint rectangle uses the midpoint time $t_m = 3\,\mathrm{min}$ with rate $r(3) = 1\,\mathrm{mg/min}$ and estimates

$$
M_1 = r(3)\cdot(6 - 0) = (1\,\mathrm{mg/min})(6\,\mathrm{min}) = 6\,\mathrm{mg},
$$

exactly matching the integral. More generally, for any affine function $r(t) = \alpha t + \beta$ on $[a, b]$, symmetry about the midpoint $m = \frac{a+b}{2}$ cancels the linear deviation $\alpha(t - m)$:

$$
\int_a^b \bigl[r(m) + \alpha(t - m)\bigr]\,dt = r(m)(b - a) + \alpha\int_a^b (t - m)\,dt = r(m)(b - a).
$$

That exactness is specific to linear functions; a single midpoint rectangle will not generally be exact for a curved rate. With sampled observations, subdividing the interval or using a justified quadrature rule can improve an approximation, but uncertainty, irregular timing and model assumptions still matter.

Before interpreting an integral, check what the integrand represents, its units, the bounds, and whether the question asks for net or total accumulation. For a rate that never changes sign, the absolute accumulated amount equals the magnitude of the net change. When the rate changes sign, split the interval at its zeros to calculate total change. If an initial condition is supplied, add net change to that initial state only after evaluating the integral.

These examples use a constructed rate curve for learning. Continuity supports the stated derivative form of the Fundamental Theorem; integrability is sufficient for the signed accumulation itself. A formula or numerical integral establishes no measured transfer or real process behavior.
