# Numerical ODEs and error control

An initial-value problem specifies a differential equation together with the state at a starting time. A numerical integrator replaces the continuous trajectory $x(t)$ with a discrete sequence of approximations $x_0, x_1, x_2, \dots$ at grid times $t_n$. The step size $h$ controls how far the method advances before re-evaluating the slope field; a step can be numerically stable yet too inaccurate, or accurate over a short horizon yet unstable under repeated updates.

## Forward Euler uses the slope at the start

For the scalar initial-value problem $\dot{x} = f(t, x)$ with $x(t_0) = x_0$, expanding a smooth exact solution in a Taylor series around $t_n$ gives

$$
x(t_n + h) = x(t_n) + h\,f\bigl(t_n, x(t_n)\bigr) + \frac{h^2}{2}\,\ddot{x}(\xi_n),
\qquad
\xi_n \in (t_n, t_n + h).
$$

Truncating the quadratic remainder defines the **forward Euler** method, which extrapolates the tangent slope at the start of the step across the entire interval $[t_n, t_n + h]$:

$$
x_{n+1} = x_n + h\,f(t_n, x_n),
\qquad
t_{n+1} = t_n + h.
$$

The step $h$ has units of time, so $h\,f(t_n, x_n)$ has the units of the state $x$. Because $x_{n+1}$ is computed directly from known values at $t_n$ without solving an algebraic equation, forward Euler is an **explicit** method. Over a single step from an exact starting point, the local truncation error scales as $O(h^2)$; accumulated over $N = (t_{\mathrm{end}} - t_0)/h$ steps on a fixed finite horizon, the **global error** scales as

$$
\left|x(t_N) - x_N\right| = O(N \cdot h^2) = O(h),
$$

making forward Euler a first-order accurate method.

**Worked step.** If $\dot{x} = 2$ with $x_0 = 3$, one forward Euler step of $h = 0.25$ yields

$$
x_1 = 3 + 0.25 \times 2 = 3.5.
$$

Because the slope is constant ($\ddot{x} \equiv 0$), the Taylor remainder vanishes identically and this step is exact for this equation. Whenever the slope varies with $t$ or $x$, holding the starting slope constant across $h$ introduces truncation error.

## Stability is not the same as accuracy

To separate numerical stability from truncation accuracy, apply forward Euler to the linear decay test equation $\dot{y} = -\lambda y$ ($\lambda > 0$), whose exact solution advances over one step by the exact multiplier $e^{-\lambda h}$:

$$
\begin{aligned}
y(t_{n+1}) &= e^{-\lambda h}\,y(t_n), \\
y_{n+1} &= y_n + h(-\lambda y_n) = (1 - \lambda h)\,y_n = g(h)\,y_n,
\qquad
g(h) = 1 - \lambda h.
\end{aligned}
$$

After $n$ equal steps, $y_n = g(h)^n y_0$. The discrete iterates decay in magnitude ($|y_n| \to 0$) if and only if $|g(h)| < 1$, which defines the **strict interval** of absolute stability, whereas keeping nonnegative states nonnegative and nonoscillatory requires $g(h) \ge 0$, defining the stricter **positivity interval**:

$$
\begin{aligned}
\text{Strict stability:} \quad & |1 - \lambda h| < 1 \iff 0 < h < \frac{2}{\lambda}, \\
\text{Positivity (monotone decay):} \quad & 1 - \lambda h \ge 0 \iff 0 < h \le \frac{1}{\lambda}.
\end{aligned}
$$

The upper **stability boundary** $h_{\mathrm{stab}} = 2/\lambda$ is a supremum, not an included decaying step: at $h = 2/\lambda$, $g = -1$ and the numerical iterates alternate sign with constant amplitude forever. For $h > 2/\lambda$, $|g| > 1$ and numerical values or rounding perturbations grow exponentially. In the intermediate band $1/\lambda < h < 2/\lambda$, the iterates converge to zero in magnitude but flip sign at every step—unphysical for a nonnegative concentration or population.

**Boundary example.** With $\lambda = 50\,\mathrm{s}^{-1}$, the strict stability interval ends at $h_{\mathrm{stab}} = \frac{2}{50} = 0.04\,\mathrm{s}$ and the positivity boundary sits at $h_{\mathrm{pos}} = \frac{1}{50} = 0.02\,\mathrm{s}$:

$$
\begin{aligned}
h = 0.04\,\mathrm{s}: &\quad g = 1 - 50(0.04) = -1 \quad (\text{constant magnitude, alternating sign}), \\
h = 0.02\,\mathrm{s}: &\quad g = 1 - 50(0.02) = 0 \quad (\text{reaches zero in one step, remains nonnegative}), \\
h = 0.01\,\mathrm{s}: &\quad g = 1 - 50(0.01) = 0.5 \in (0, 1) \quad (\text{monotone positive decay}).
\end{aligned}
$$

These bounds characterize forward Euler on this linear test equation; they do not guarantee small truncation error or establish accuracy for a different model or step size.

Stability asks whether numerical perturbations remain bounded or decay under repeated updates. Accuracy asks how closely $x_n$ tracks the continuous solution $x(t_n)$. A stable step can still accumulate large global error, and a visually smooth curve can still violate the ODE or a physical invariant. Always pair stability bounds with convergence and domain checks.

## Step refinement: test the result

For a fixed horizon $T$, run **step refinement** by comparing solutions computed at $h$, $h/2$, and if needed $h/4$. In the asymptotic first-order regime of forward Euler, halving $h$ cuts the global error roughly in half:

$$
E(h) = \left|y_N(h) - y(T)\right| \approx C h
\implies
\frac{E(h/2)}{E(h)} \approx \frac{1}{2}.
$$

For example, integrating $\dot{y} = -y$, $y(0) = 1$ to $T = 1$ (where $y(1) = e^{-1} \approx 0.367879$) with $h = 0.1$ ($10$ steps) versus $h = 0.05$ ($20$ steps) gives

$$
\begin{aligned}
y_{10}(0.1) &= (1 - 0.1)^{10} \approx 0.348678, \qquad E(0.1) \approx 0.019201, \\
y_{20}(0.05) &= (1 - 0.05)^{20} \approx 0.358486, \qquad E(0.05) \approx 0.009394, \\
\frac{E(0.05)}{E(0.1)} &\approx 0.4892 \approx \frac{1}{2}.
\end{aligned}
$$

Compare numerical outputs against an exact solution when one exists, or against a much finer reference integration. Agreement under step refinement provides evidence that numerical discretization error is controlled; it does not prove that the ODE itself accurately represents a real physical or biological system.

Check units at every update, verify positivity and conservation invariants, and document the time span, solver, step size, tolerances, and refinement results. If a nonnegative state turns negative, diagnose whether the cause is a step-size violation, a solver limitation, an incorrect equation, or incompatible initial data—never silently clip negative values without analyzing how clipping alters the dynamics.

## Stiff systems and solver choice

A system is **stiff** when it couples widely separated time scales and an explicit method is forced to take tiny steps dictated by a rapidly decaying mode long after that transient has vanished. For a linear system $\dot{\mathbf{y}} = A\mathbf{y}$ with eigenvalues $\lambda_k$, forward Euler requires

$$
|1 + h\lambda_k| < 1 \quad \text{for every mode } k,
$$

so the largest $|\lambda_k|$ caps $h$ throughout the entire simulation. By contrast, implicit (backward) Euler solves $y_{n+1} = y_n + h\,f(t_{n+1}, y_{n+1})$; on the decay test equation $\dot{y} = -\lambda y$ ($\lambda > 0$), its amplification factor is

$$
g_{\mathrm{imp}}(h) = \frac{1}{1 + \lambda h} \in (0, 1) \qquad \text{for all } h > 0,
$$

which removes the stability cap for decaying modes while still remaining first-order accurate and requiring accuracy, tolerance, and invariant checks.

Higher-order Runge–Kutta methods reduce truncation error per step for smooth nonstiff problems, but higher order does not eliminate explicit stability boundaries and never replaces step-refinement checks. Choose a solver based on the equation's time scales, stiffness, required accuracy, and physical constraints rather than convenience alone. Solver tolerance is not the same as measured model uncertainty.

## Common mistakes

- Applying the starting slope as if it were the exact average slope over a long step.
- Calling the Euler stability boundary a step that strictly decays; the boundary factor has magnitude one.
- Confusing the stability interval with the stricter positivity interval.
- Treating stability as evidence of accuracy or model validity.
- Increasing the number of sampled output points without reducing the integration step.
- Using an implicit solver for a stiff equation and skipping accuracy, positivity, or convergence checks.
