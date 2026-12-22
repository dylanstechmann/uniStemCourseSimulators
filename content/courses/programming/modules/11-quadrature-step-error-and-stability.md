# Quadrature, step error and stability checks

**Status:** original formative instruction with substantial AI assistance. Functions, time steps and states are synthetic. This lesson extends the compact numerical-integration reading by separating approximation error from unstable dynamics and from error in the model itself.

## Learning objectives

1. Compute trapezoid and Simpson approximations with explicit grids and units.
2. Use refinement to estimate error only when a stated order model is plausible.
3. Distinguish stability, accuracy and physical constraints in an explicit time step.

## Integrating observations is a weighted sum

For ordered samples $(t_0, y_0), \dots, (t_m, y_m)$ on a possibly nonuniform grid with interval widths $\Delta t_i = t_{i+1} - t_i$, the composite trapezoidal approximation sums adjacent panel areas:

$$
T = \sum_{i=0}^{m-1} \frac{t_{i+1} - t_i}{2}\,(y_i + y_{i+1}), \qquad |I - T_h| \le \frac{(b - a)\,h^2}{12}\max_{t \in [a,b]} |f''(t)|,
$$

where the right-hand error bound applies to a uniform step $h = (b-a)/m$ and $f \in C^2([a,b])$. If $t$ is in seconds and $y$ in $\text{mg/s}$, the integral is in $\text{mg}$. An unweighted sum $\sum y_i$ has different units and depends on the number of observations. Nonuniform time intervals require their own widths $\Delta t_i$ rather than a single average time step.

Sorting timestamps is not sufficient if duplicate times represent independent measurements rather than a trajectory. A pipeline must decide how replicates are aggregated, how missing intervals are treated and whether adjacent points belong to the same run. Joining the last point from one specimen to the first point from another creates an integral across an invented interval. Identity and units are part of the numerical problem.

On a uniform grid with an even number $m$ of subintervals of width $h = (b - a)/m$, composite Simpson's rule attains fourth-order accuracy for $f \in C^4([a,b])$:

$$
S_h = \frac{h}{3}\left[y_0 + 4\sum_{\substack{k=1\\k\text{ odd}}}^{m-1} y_k + 2\sum_{\substack{k=2\\k\text{ even}}}^{m-2} y_k + y_m\right], \qquad |I - S_h| \le \frac{(b - a)\,h^4}{180}\max_{t \in [a,b]} |f^{(4)}(t)|.
$$

For the smooth constructed function $y(t) = t^2$ on $[0, 1]$, the exact integral is $I = \int_0^1 t^2\,dt = \frac{1}{3}$. With spacing $h = 0.5$, the trapezoid sum is $T_{0.5} = 0.375$. With spacing $h = 0.25$ it is $T_{0.25} = 0.34375$. Simpson's rule on the three equally spaced points $0, 0.5, 1$ gives $S_{0.5} = \frac{0.5}{3}\,(0 + 4 \times 0.25 + 1) = \frac{1}{3}$. That exactness is a property of this polynomial ($y^{(4)} \equiv 0$), not a guarantee about noisy observations or arbitrary curves.

Simpson's composite rule in its usual equal-spacing form needs an even number of intervals. Applying its alternating $4, 2, 4$ weights to irregular timestamps without a different derivation changes the method. Higher formal order also does not remove measurement noise, missing peaks or the inability to observe variation between widely separated times.

## What refinement can and cannot show

Suppose a method's asymptotic error expands as $I_h = I + C h^p + O(h^{p+1})$ for order $p > 0$. Comparing grid spacing $h$ with refined spacing $h/2$ gives $I_h - I_{h/2} = C h^p (1 - 2^{-p}) + O(h^{p+1})$, yielding both an a posteriori fine-grid error estimate and **Richardson extrapolation** that cancels the leading $O(h^p)$ term:

$$
|I_{h/2} - I| \approx \frac{|I_h - I_{h/2}|}{2^p - 1}, \qquad I_{\text{Rich}} = I_{h/2} + \frac{I_{h/2} - I_h}{2^p - 1} = I + O(h^{p+1}).
$$

For second-order trapezoids ($p = 2$), the divisor is $2^2 - 1 = 3$. The fine approximation for $t^2$ has estimated error $(0.375 - 0.34375)/3 = 0.0104167$, exactly its difference from $1/3$ here, and Richardson extrapolation gives $0.34375 + (0.34375 - 0.375)/3 = \frac{1}{3}$. The derivation requires refinement of the same mathematical problem and an appropriate asymptotic error regime. Adding independently noisy measurements is not equivalent to refining evaluations of a known function. Neither is shifting the endpoint or changing a discontinuity treatment between runs.

Three nested resolutions ($h$, $h/2$, $h/4$) diagnose the observed order of convergence directly:

$$
p_{\text{obs}} = \log_2\!\left(\frac{|I_h - I_{h/2}|}{|I_{h/2} - I_{h/4}|}\right).
$$

If successive differences shrink by a factor near $2^2 = 4$ when $h$ halves ($p_{\text{obs}} \approx 2$), second-order behavior is plausible. At very fine resolution, floating-point roundoff can dominate. At coarse resolution, leading-order behavior may not yet apply. An apparent convergence pattern does not establish that a fitted curve is physically correct; numerical accuracy is conditional on the curve being integrated.

## A stable step can still be inaccurate

For the synthetic differential equation $y' = -\lambda y$ with $\lambda = 2\;\text{s}^{-1}$, explicit (forward) Euler advances by $y_{n+1} = (1 - \lambda h)y_n = (1 - 2h)y_n$, yielding $y_n = (1 - \lambda h)^n y_0$. More generally, for $y' = \mu y$ ($\mu \in \mathbb{C}$), absolute stability requires $|1 + h\mu| \le 1$. Along the real decay axis ($\mu = -\lambda < 0$), stability and nonnegativity impose distinct step-size limits:

$$
\text{Stability: } |1 - \lambda h| < 1 \iff 0 < h < \frac{2}{\lambda}, \qquad \text{Positivity: } 1 - \lambda h \ge 0 \iff 0 < h \le \frac{1}{\lambda}.
$$

With $\lambda = 2\;\text{s}^{-1}$, stability requires $0 < h < 1\;\text{s}$, while positivity requires $h \le 0.5\;\text{s}$. At $h = 0.75\;\text{s}$, the multiplier is $1 - 2(0.75) = -0.5$. Its magnitude decays ($0.5^n \to 0$), but the sign alternates, which is inappropriate if $y$ represents a nonnegative concentration. Stability and positivity are distinct requirements.

At $h = 1.1\;\text{s}$, the multiplier is $1 - 2(1.1) = -1.2$, so the numerical solution alternates with growing magnitude ($|-1.2|^n \to \infty$) while the exact state decays. More iterations do not repair that instability. At $h = 0.25\;\text{s}$ over $t = 1\;\text{s}$, four Euler steps from $y_0 = 1$ give $y_4 = 0.5^4 = 0.0625$, whereas the exact value is $e^{-2} \approx 0.135335$. The stable positive step is still substantially inaccurate. Refinement addresses this error when the model and interval are fixed.

Stiff systems have widely separated time scales ($\lambda_{\max} \gg \lambda_{\min}$). A step suitable for a slow component can violate an explicit solver's stability limit $h < 2/\lambda_{\max}$ for a fast component. Selecting a solver solely because it has a higher formal order does not guarantee an adequate stability region. The general problem requires more analysis than this scalar example supplies.

## Worked example

Three nonuniform synthetic observations at times $t = [0, 1, 3]\;\text{s}$ have rates $y = [0, 2, 2]\;\text{mg/s}$. Applying the nonuniform trapezoidal rule gives

$$
T = \frac{1 - 0}{2}\,(0 + 2) + \frac{3 - 1}{2}\,(2 + 2) = 1\;\text{mg} + 4\;\text{mg} = 5\;\text{mg}.
$$

Replacing both interval widths by $1\;\text{s}$ gives $3\;\text{mg}$ and incorrectly shortens the experiment. Plotting the points and intervals makes the difference visible before choosing a method.

For forward Euler with $\lambda = 2\;\text{s}^{-1}$ and $h = 0.1\;\text{s}$, ten steps yield $0.8^{10} \approx 0.107374$ after $1\;\text{s}$. Halving $h$ to $0.05\;\text{s}$ gives $0.9^{20} \approx 0.121577$, closer to $e^{-2} \approx 0.135335$. The refinement difference is $|0.121577 - 0.107374| \approx 0.014202$. A first-order ($p = 1$) estimate uses divisor $2^1 - 1 = 1$, predicting error $\approx 0.014202$, whereas the exact fine-grid error is $|0.121577 - e^{-2}| \approx 0.013759$: the leading-order estimate is approximate at these finite steps. Report that distinction rather than calling the refinement difference a measured uncertainty interval.

## Common mistakes

Dropping interval widths, pooling different trajectories, applying equal-grid weights to irregular points, and confusing solver stability with accuracy all change the problem. Reporting more decimal places cannot recover an unobserved peak. A conservation check must match the model: a decaying state alone is not conserved unless its sink is also included in the ledger.

## Limits of this lesson

These deterministic examples cover simple quadrature and one linear differential mode. They do not validate experimental time sampling, adaptive solvers, stiff systems or numerical confidence intervals. Practice checks selected calculations and judgments without executing learner code. Existing numerical-methods curriculum links remain link-only scope comparators. Original instruction is CC BY 4.0; qualified review and measured workload remain outstanding.
