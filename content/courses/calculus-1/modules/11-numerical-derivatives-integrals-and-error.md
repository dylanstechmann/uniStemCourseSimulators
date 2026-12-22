# Numerical derivatives, quadrature and error budgets

Measurements provide values at selected times, while derivatives and integrals describe a continuous function. Numerical calculus connects them through an approximation and an error budget. A smaller time step can reduce smooth-function truncation error while making a noisy derivative worse. An integration formula can be accurate for a stated smooth curve yet unjustified for irregular samples or an unresolved jump. This lesson compares finite differences, trapezoids and Simpson's rule using a synthetic decay function, then separates mathematical approximation error from measurement error.

## Learning objectives

1. Compare finite-difference derivatives and explain the tradeoff between truncation and noise.
2. Calculate composite trapezoidal and Simpson approximations from sampled values.
3. Apply smooth-function error bounds and state the assumptions they require.

## A reference curve for checking the methods

Use the synthetic decay profile $C(t) = 20e^{-0.1t}$, with time $t$ in hours and $C$ in a chosen concentration unit. Its exact derivative and exact definite integral over $[0, 20]$ are

$$
C'(t) = -2e^{-0.1t}, \qquad C'(10) = -\frac{2}{e} \approx -0.735759\,\text{concentration units/h},
$$

$$
\int_0^{20} 20e^{-0.1t}\,dt = \left[-200e^{-0.1t}\right]_0^{20} = 200\left(1 - e^{-2}\right) \approx 172.932943\,\text{concentration-unit hours}.
$$

These exact benchmarks provide a teaching reference; real experimental observations generally do not come with an analytical curve against which to check numerical schemes.

The forward difference $D_+(t; h) = \frac{C(t + h) - C(t)}{h}$ approximates $C'(t)$ from the interval $[t, t + h]$. Expanding $C(t + h)$ by Taylor's theorem gives

$$
\frac{C(t + h) - C(t)}{h} = C'(t) + \frac{h}{2}\,C''(\xi_+), \qquad \xi_+ \in (t, t + h),
$$

so its leading local truncation error is first-order, $O(h)$. For $h = 5$ at $t = 10$, the forward difference evaluates to −0.578997 concentration units per hour. It is less negative than $C'(10) \approx -0.735759$ because $C''(t) = 0.2e^{-0.1t} > 0$: the decay slope flattens over $[10, 15]$. This truncation expansion characterizes exact function samples before adding measurement or rounding error.

## Centering cancels a leading error

The symmetric central difference $D_0(t; h) = \frac{C(t + h) - C(t - h)}{2h}$ samples both sides of $t$. Subtracting the Taylor expansions for $C(t + h)$ and $C(t - h)$ cancels all even powers of $h$:

$$
\begin{aligned}
C(t + h) &= C(t) + h C'(t) + \frac{h^2}{2} C''(t) + \frac{h^3}{6} C'''(\xi_1), \\
C(t - h) &= C(t) - h C'(t) + \frac{h^2}{2} C''(t) - \frac{h^3}{6} C'''(\xi_2), \\
\frac{C(t + h) - C(t - h)}{2h} &= C'(t) + \frac{h^2}{6}\,C'''(\xi_0),
\end{aligned}
$$

leaving a second-order truncation error proportional to $h^2$. At $t = 10$, $D_0(10; 5) \approx -0.766801$ and $D_0(10; 1) \approx -0.736986$, cutting the bias by roughly a factor of $25$ relative to $C'(10) \approx -0.735759$. The bias remains nonzero; symmetry cancels the $O(h)$ term without making the formula exact for exponential curves.

This second-order central formula requires equally spaced samples $t - h$ and $t + h$. With unequal spacing, the same unweighted difference estimates a shifted-interval slope unless nonuniform finite-difference weights are derived. Near the boundary of an observation window, a central stencil reaches outside the data; use a justified one-sided formula or restrict the evaluation points rather than fabricating missing samples.

## Noise can reverse the benefit of smaller steps

Suppose each measured concentration $\tilde{C}(t) = C(t) + \eta(t)$ carries an unknown perturbation bounded by $|\eta(t)| \le \varepsilon$. Applying the triangle inequality to the central difference separates truncation error from amplified measurement noise:

$$
\left|\frac{\tilde{C}(t + h) - \tilde{C}(t - h)}{2h} - C'(t)\right|
\le \frac{|\eta(t + h)| + |\eta(t - h)|}{2h} + \frac{M_3 h^2}{6}
\le \frac{\varepsilon}{h} + \frac{M_3 h^2}{6},
$$

where $M_3 = \max |C'''|$ on $[t - h, t + h]$. The deterministic noise bound alone is $\frac{\varepsilon + \varepsilon}{2h} = \frac{\varepsilon}{h}$. For $\varepsilon = 0.02$ and $h = 0.1$, this noise bound is $0.2\,\text{concentration units/h}$. Halving $h$ doubles the noise bound $\varepsilon / h$ while shrinking smooth truncation error by a factor of $4$; past the crossover scale $h \sim (3\varepsilon / M_3)^{1/3}$, shrinking $h$ further makes total derivative error worse.

This bound is worst-case deterministic and allows opposing error signs ($\eta(t + h) = +\varepsilon$, $\eta(t - h) = -\varepsilon$). When errors have known variance and correlation, statistical uncertainty propagation uses the covariance rather than the worst-case bound. Smoothing or regression can temper noise amplification but introduces model assumptions and bias; select the step size from an explicit error budget and validation rather than blindly picking the finest grid spacing.

## Composite trapezoids

Partition $[a, b]$ of length $L = b - a$ into $n$ equal subintervals of width $h = L / n$, with nodes $t_k = a + kh$ and samples $C_k = C(t_k)$. Integrating piecewise linear interpolants across each panel yields the composite trapezoidal rule:

$$
T_n = h\left[\frac{C_0}{2} + \sum_{k=1}^{n-1} C_k + \frac{C_n}{2}\right].
$$

At times $0, 5, 10, 15, 20$ ($n = 4$, $h = 5$) using exact model values, $T_4 \approx 176.520790$. This exceeds the exact integral $172.932943$ by $3.587847$ because $C''(t) > 0$: straight secant chords lie strictly above a convex curve.

When $|C''(t)| \le M_2$ throughout $[a, b]$, summing the single-panel error bounds $\frac{M_2 h^3}{12}$ across $n = L / h$ panels gives the composite trapezoidal error bound:

$$
\left|T_n - \int_a^b C(t)\,dt\right| \le \frac{L M_2 h^2}{12}.
$$

For our decay curve, $C''(t) = 0.2e^{-0.1t}$ attains its maximum on $[0, 20]$ at $t = 0$, so $M_2 = 0.2$. With $L = 20$ and $h = 5$, the upper bound is

$$
\frac{20 \times 0.2 \times 5^2}{12} = \frac{100}{12} \approx 8.333333.
$$

The actual error $3.587847$ lies safely below $8.333333$. A worst-case bound guarantees a ceiling; it is not a point estimate of the actual discrepancy.

## Simpson's rule and its conditions

When $n$ is even and panels have uniform width $h = L / n$, integrating a quadratic interpolant over each consecutive pair of panels produces composite Simpson's rule with alternating weights $1, 4, 2, 4, \dots, 2, 4, 1$:

$$
S_n = \frac{h}{3}\left[C_0 + 4\sum_{\substack{k=1 \\ k\text{ odd}}}^{n-1} C_k + 2\sum_{\substack{k=2 \\ k\text{ even}}}^{n-2} C_k + C_n\right].
$$

With $n = 4$ and $h = 5$ on $[0, 20]$, we obtain

$$
S_4 = \frac{5}{3}\bigl(C_0 + 4C_1 + 2C_2 + 4C_3 + C_4\bigr) \approx 172.991248,
$$

whose actual error is only $0.058305$—more than sixty times tighter than the trapezoidal error on the exact same five samples. If $|C^{(4)}(t)| \le M_4$ on $[a, b]$, the composite Simpson error bound is fourth-order:

$$
\left|S_n - \int_a^b C(t)\,dt\right| \le \frac{L M_4 h^4}{180}.
$$

Here $C^{(4)}(t) = 20(-0.1)^4 e^{-0.1t} = 0.002e^{-0.1t}$, so $M_4 = 0.002$ on $[0, 20]$, yielding the bound

$$
\frac{20 \times 0.002 \times 5^4}{180} = \frac{25}{180} \approx 0.138889,
$$

which cleanly bounds the observed error $0.058305$. Both fourth-derivative smoothness and the evenly spaced, even-panel grid are mandatory hypotheses.

Fourth-order accuracy on smooth curves is not a universal advantage for noisy measurements, because alternating weights ($4/3$ versus $2/3$) weight measurement errors unevenly compared with trapezoids. Nor may standard Simpson weights be applied to unevenly spaced timestamps. For irregular grids, integrate trapezoid-by-trapezoid using each panel's actual width $\Delta t_k$, and always split the domain at any known jump discontinuity rather than invoking a smooth error bound across it.

## Worked example

Integrate $f(t) = t^2$ on $[0, 2]$ using $n = 2$ equal panels of width $h = 1$. The node samples are $f(0) = 0$, $f(1) = 1$, and $f(2) = 4$, while the exact integral is $\int_0^2 t^2\,dt = \left[\frac{t^3}{3}\right]_0^2 = \frac{8}{3}$.

$$
T_2 = 1\left(\frac{0}{2} + 1 + \frac{4}{2}\right) = 3,
\qquad
S_2 = \frac{1}{3}\bigl(0 + 4(1) + 4\bigr) = \frac{8}{3}.
$$

Trapezoids overestimate by $3 - \frac{8}{3} = \frac{1}{3}$ (matching $\frac{L M_2 h^2}{12} = \frac{2 \cdot 2 \cdot 1}{12} = \frac{1}{3}$ exactly because $f''(t) \equiv 2$ is constant), whereas Simpson's rule is exact because $f^{(4)}(t) \equiv 0$, forcing $M_4 = 0$ and zero remainder. Exactness on quadratics (and cubics) does not make Simpson exact for general non-polynomial smooth functions.

## Common mistakes

- Confusing a forward difference $[C(t + h) - C(t)] / h$ with the exact derivative $C'(t)$ at the left endpoint.
- Assuming smaller step size $h$ always improves a numerical derivative of noisy observations.
- Applying equal-spacing trapezoid or Simpson weights to irregularly spaced sample times.
- Interpreting a deterministic upper bound ($\varepsilon / h$ or $L M_2 h^2 / 12$) as a statistical standard deviation.
- Applying composite Simpson weights with an odd number of panels or across a jump where $C^{(4)}$ fails to exist.

## Limits of this lesson

All reference calculations use exact synthetic functions. Real laboratory data introduce correlated measurement noise, quantization, irregular timing, and model uncertainty. Smooth-function error bounds certify only the discretization error against the stated exact integrand; they do not capture omitted dynamics or validate a physical measurement.
