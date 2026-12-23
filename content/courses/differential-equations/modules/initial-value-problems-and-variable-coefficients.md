# Initial-value problems, variable coefficients and solution intervals

An equation specifies a slope rule; an initial value selects a unique trajectory only when the rule supports existence and uniqueness. The existing relaxation reading states an integrating-factor recipe for constant rates. This reading derives the exact initial-value form for genuinely variable coefficients, establishes uniqueness by direct subtraction, and tests the analytical assumptions that a smooth-looking numerical curve can easily conceal. All quantities below are normalized synthetic mathematical examples. No real organism or device is being fitted.

## Derive the integrating-factor solution

Consider the general first-order linear initial-value problem

$$
y'(t) + p(t)\,y(t) = q(t), \qquad y(t_0) = y_0,
$$

where $p(t)$ and $q(t)$ are continuous on an open interval $I$ containing $t_0$. Define the normalized integrating factor anchored at $t_0$:

$$
M(t) = \exp\!\left(\int_{t_0}^{t} p(s)\,ds\right), \qquad M(t_0) = 1.
$$

By the Fundamental Theorem of Calculus and chain rule, $M'(t) = p(t)\,M(t)$ and $M(t) > 0$ on $I$. Multiplying the ODE by $M(t)$ collapses the left-hand side via the product rule into $\frac{d}{dt}\bigl[M(t)y(t)\bigr] = M(t)q(t)$. Integrating from $t_0$ to $t$ yields the exact initial-value solution:

$$
\begin{aligned}
M(t)\,y(t) - M(t_0)\,y(t_0) &= \int_{t_0}^{t} M(s)\,q(s)\,ds, \\
y(t) &= M(t)^{-1}\left[y_0 + \int_{t_0}^{t} M(s)\,q(s)\,ds\right].
\end{aligned}
$$

This construction immediately proves uniqueness on $I$. If $y_1$ and $y_2$ both solve the same forced equation, their difference $z = y_1 - y_2$ satisfies the homogeneous equation $z' + p(t)z = 0$, so

$$
\frac{d}{dt}\bigl[M(t)\,z(t)\bigr] = 0 \implies z(t) = \frac{M(t_0)}{M(t)}\,z(t_0) = \frac{z(t_0)}{M(t)}.
$$

Equal initial data ($z(t_0) = 0$) force $z(t) \equiv 0$ everywhere on $I$. Nonzero initial differences propagate as $z(t_0)/M(t)$, which need not decay when $p(t)$ takes negative values.

Rewriting $M(t)^{-1} M(s)$ introduces the **two-time propagator** (state-transition kernel) $K(t, s)$:

$$
K(t, s) = \frac{M(s)}{M(t)} = \exp\!\left(-\int_{s}^{t} p(v)\,dv\right),
\qquad
y(t) = K(t, t_0)\,y_0 + \int_{t_0}^{t} K(t, s)\,q(s)\,ds.
$$

For variable $p(t)$, $K(t, s)$ generally depends on the two times $t$ and $s$ separately rather than solely on the elapsed difference $t - s$. Replacing $K(t, s)$ with a single-argument convolution kernel $w(t - s)$ imposes time-invariance that a variable-coefficient system does not possess; constant-coefficient transfer functions therefore cannot be applied unchanged when parameters drift in time.

## Worked variable-coefficient case

Consider the variable-coefficient initial-value problem $y' + 2t\,y = 4t$ with $y(0) = 1$. Computing the anchored integrating factor and integrating from $0$ to $t$ gives

$$
\begin{aligned}
M(t) &= \exp\!\left(\int_0^t 2s\,ds\right) = e^{t^2}, \\
\int_0^t M(s)\,q(s)\,ds &= \int_0^t 4s\,e^{s^2}\,ds = \bigl[2e^{s^2}\bigr]_0^t = 2e^{t^2} - 2, \\
y(t) &= e^{-t^2}\bigl[1 + (2e^{t^2} - 2)\bigr] = 2 - e^{-t^2}.
\end{aligned}
$$

Evaluating state and derivative at $t = 1$ yields

$$
y(1) = 2 - e^{-1} \approx 1.63212,
\qquad
y'(t) = 2t\,e^{-t^2} \implies y'(1) = 2e^{-1} \approx 0.735759.
$$

Direct substitution checks the identity for all $t \in \mathbb{R}$: $y' + 2ty = 2te^{-t^2} + 2t(2 - e^{-t^2}) = 4t$ and $y(0) = 2 - 1 = 1$. Notice that the deviation from the steady level $2$ decays as a Gaussian $e^{-t^2}$, not as a single exponential with a constant time constant. Because $p(t) = 2t$ and $q(t) = 4t$ are continuous on $(-\infty, \infty)$, this linear solution exists globally for all real $t$.

A distinct rehearsal problem uses $y' + t\,y = 3t$ with $y(0) = 5$:

$$
\begin{aligned}
M(t) &= e^{t^2/2}, \qquad
y(t) = e^{-t^2/2}\left[5 + \int_0^t 3s\,e^{s^2/2}\,ds\right] = 3 + 2e^{-t^2/2}, \\
y(2) &= 3 + 2e^{-2} \approx 3.27067, \qquad
y'(2) = -2t\,e^{-t^2/2}\Big|_{t=2} = -4e^{-2} \approx -0.541341.
\end{aligned}
$$

Always check both the differential residual on the whole claimed interval and the initial value before relying on numerical evaluations; verifying a zero residual at a single timestamp is weaker than proving the identity everywhere on the interval.

## What local existence and uniqueness assert

For a general scalar nonlinear initial-value problem $y' = f(t, y)$, $y(t_0) = y_0$ on a rectangle $R$ containing $(t_0, y_0)$:

- **Local existence (Peano):** continuity of $f(t, y)$ on $R$ guarantees at least one continuously differentiable solution on some open interval $(t_0 - \delta, t_0 + \delta)$.
- **Local uniqueness (Picard–Lindelöf):** continuity of $f$ together with a **local Lipschitz condition** in $y$,

$$
\bigl|f(t, y_1) - f(t, y_2)\bigr| \le L\,|y_1 - y_2| \qquad \text{for all } (t, y_1), (t, y_2) \in R,
$$

guarantees that the local solution is unique. Continuity of the partial derivative $\frac{\partial f}{\partial y}$ on $R$ implies the local Lipschitz bound with $L = \sup_R |\partial f/\partial y|$ and provides a quick sufficient test.

Crucially, these are **sufficient** hypotheses, not necessary conditions: failure of $\partial f/\partial y$ to be bounded does not automatically prove nonuniqueness, and "local" guarantees a solution only on some small interval around $t_0$. Existence and uniqueness never promise global existence for all $t$, nonnegativity of the state, boundedness, or physical plausibility. Domain constraints (such as $y \ge 0$) require a separate invariance argument checking the direction of the vector field at the boundary $y = 0$, and numerical discretizations can violate even valid analytical invariants.

## A nonunique family that can be checked directly

Consider the autonomous nonlinear initial-value problem $y' = 2\sqrt{|y|}$ with $y(0) = 0$. The zero function $y_*(t) \equiv 0$ clearly satisfies both the ODE and the initial value. However, for every waiting time $a \ge 0$, define the delayed quadratic branch

$$
y_a(t) = \begin{cases}
0, & 0 \le t \le a, \\
(t - a)^2, & t > a.
\end{cases}
$$

At the joining instant $t = a$, both value and first derivative match continuously ($y_a(a^-) = y_a(a^+) = 0$ and $y_a'(a^-) = y_a'(a^+) = 0$). Before $t = a$, both sides of the ODE equal zero; for $t > a$,

$$
y_a'(t) = 2(t - a) = 2\sqrt{(t - a)^2} = 2\sqrt{|y_a(t)|}.
$$

This explicit continuum of verified solutions establishes nonuniqueness directly. By contrast, merely noting that $\frac{\partial}{\partial y}\bigl(2\sqrt{|y|}\bigr) = \operatorname{sgn}(y)/\sqrt{|y|}$ blows up as $y \to 0$ only shows that one sufficient theorem hypothesis fails—it is the verified branches themselves that prove nonuniqueness.

A numerical solver launched at $y(0) = 0$ typically stays on $y \equiv 0$, which is one valid solution; a step-refinement convergence plot along that branch cannot detect the infinitely many other branches departing at $t = a$. Similarly, dividing a separable equation by a state-dependent factor can discard equilibrium solutions; always check divided-out roots directly in the original ODE.

## Finite-time escape and maximal intervals

Smoothness guarantees local uniqueness, not global existence. Consider $y' = y^2$ with $y(0) = 1$, where $f(t, y) = y^2$ is infinitely differentiable everywhere. Separating variables on $y \neq 0$ gives

$$
\begin{aligned}
\int_1^{y} \frac{du}{u^2} &= \int_0^t ds \implies -\frac{1}{y} + 1 = t, \\
y(t) &= \frac{1}{1 - t}, \qquad \lim_{t \to 1^-} y(t) = +\infty.
\end{aligned}
$$

The **maximal interval of existence** containing $t_0 = 0$ is $(-\infty, 1)$. Although the algebraic formula $\frac{1}{1 - t}$ is also defined for $t > 1$, that disconnected branch cannot continue the IVP across the vertical asymptote at $t = 1$. Changing the initial condition $y(0) = y_0 > 0$ shifts the finite escape time to $t_{\mathrm{esc}} = 1/y_0$, so every new initial condition requires rederiving the maximal domain.

Maintain an explicit equation/initial-value/domain ledger rather than keeping only an algebraic formula: differentiate the candidate solution, test the initial data, identify singular coefficient points or state boundaries, and record which theorem hypotheses hold there. The next coursework applies these checks to compare exact and numerical trajectories. Browser checkpoints evaluate selected outputs and interpretations; they do not grade a proof, solver code, or full written report.

## Scope and sources

The actual local first-order reading is expanded here beyond a stated recipe, using the analytic/geometric/numerical and integrating-factor strands of [MIT OCW 18.03SC Fall 2011 Unit I](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-i-first-order-differential-equations/) and the [syllabus](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/syllabus/syllabus/) as link-only scope comparators. All explanations and examples are original and developed with substantial AI assistance. General existence-theorem proofs, boundary-value problems and partial differential equations remain outside this selected treatment. The package remains partial and unreviewed.
