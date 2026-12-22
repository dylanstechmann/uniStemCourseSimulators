# Water-balance feedback: lags, control effort and reserve

A regulated output can remain near its reference while the controller works harder, and a stable final state can be approached with damped overshoot. To analyze those behaviors cleanly, separate the state conservation balance from the lagged sensor–effector dynamics. This reading extends [homeostasis and feedback gain](08-homeostasis-balance-and-feedback-gain.md), [renal/endocrine regulation](04-renal-endocrine-and-integrated-regulation.md), and [compensation/reserve](14-compensation-and-reserve.md) with an original two-state model. Every parameter is normalized and invented; none is a hormone concentration, fluid-intake target, or physiological time constant measured in a person.

## Define deviations and signs

Let $w = (W - W_{\mathrm{ref}})/W_{\mathrm{scale}}$ be a dimensionless scaled water-pool deviation (with declared positive scale $W_{\mathrm{scale}} > 0$), and let $h$ be a normalized water-retaining control-signal deviation around a positive reference baseline. A positive $h$ reduces water loss and tends to increase $w$. At fixed solute amount, a lower water pool raises osmolality, so a simple local negative-feedback sensor makes negative $w$ drive positive $h$. Actual fluid regulation combines osmotic, circulatory, neural, and hormonal signals; this model isolates one signed negative-feedback pathway.

Let $u$ be a scaled excess-input disturbance, $\tau_W > 0$ and $\tau_H > 0$ response time constants, and $g > 0$, $k > 0$ dimensionless gains. The stipulated coupled linear state equations are

$$
\begin{aligned}
\tau_W\dot{w} &= u - w + g h, \qquad \tau_H\dot{h} = -h - k w, \\
\frac{d}{dt}\begin{pmatrix} w \\ h \end{pmatrix} &= \underbrace{\begin{pmatrix} -1/\tau_W & g/\tau_W \\ -k/\tau_H & -1/\tau_H \end{pmatrix}}_{A}\begin{pmatrix} w \\ h \end{pmatrix} + \begin{pmatrix} u/\tau_W \\ 0 \end{pmatrix}.
\end{aligned}
$$

The term $-w$ represents intrinsic restoring output dependence, whereas $g h$ is the effector contribution. Rather than responding instantaneously, the controller $h$ relaxes with lag $\tau_H$ toward the proportional target $-kw$. Because $h$ is a deviation around a positive baseline, $h < 0$ denotes below-reference activity rather than a negative absolute hormone concentration. Any physiological interpretation would require explicit baselines, bounds, measured transfer functions, and coupled solute balances.

## Solve steady balance before studying the transient

For a constant step disturbance $u$, setting $\dot{w} = 0$ and $\dot{h} = 0$ yields the unbounded closed-loop steady state $(w^*, h^*)$:

$$
\begin{aligned}
0 &= -h^* - k w^* \implies h^* = -k w^*, \\
0 &= u - w^* + g(-k w^*) \implies w^* = \frac{u}{1 + g k}, \qquad h^* = -\frac{k u}{1 + g k}.
\end{aligned}
$$

Here $G = g k$ is the dimensionless open-loop gain of this linear feedback model. Removing the controller ($k = 0$) leaves $w^* = u$; finite negative feedback attenuates steady error by $1/(1 + g k)$ without eliminating it completely. Driving steady error to zero would require integral action or another control structure rather than this proportional-lag system.

**Worked case.** Take $\tau_W = 4$, $\tau_H = 1$ (in arbitrary time units), $g = 1$, $k = 3$, and step input $u = 0.2$ starting from $w(0) = h(0) = 0$:

$$
\begin{aligned}
w^* &= \frac{0.2}{1 + (1)(3)} = 0.05, \qquad h^* = -(3)(0.05) = -0.15, \\
\dot{w}(0^+) &= \frac{u}{\tau_W} = \frac{0.2}{4} = 0.05, \qquad \dot{h}(0^+) = 0.
\end{aligned}
$$

Because $\dot{h}(0^+) = 0$, the water state initially rises unopposed before the lagged controller catches up. Reporting only the final equilibrium $w^* = 0.05$ hides both the sustained control effort ($h^* = -0.15$) and the initial transient excursion.

## Derive the modes and their limits

Subtracting equilibrium $(\tilde{w}, \tilde{h}) = (w - w^*, h - h^*)$ and substituting solutions proportional to $e^{\lambda t}$ yields the characteristic polynomial $\det(\lambda I - A) = 0$:

$$
\begin{aligned}
\tau_W\tau_H\lambda^2 + (\tau_W + \tau_H)\lambda + (1 + g k) &= 0, \\
\lambda &= \frac{-(\tau_W + \tau_H) \pm \sqrt{(\tau_W - \tau_H)^2 - 4 g k\,\tau_W\tau_H}}{2\tau_W\tau_H}.
\end{aligned}
$$

For strictly positive $(\tau_W, \tau_H, g, k)$, all polynomial coefficients are positive (equivalently $\operatorname{tr}(A) < 0$ and $\det(A) > 0$), so both eigenvalues have strictly negative real part and the equilibrium is asymptotically stable in this two-state linear model. Whenever $4 g k\,\tau_W\tau_H > (\tau_W - \tau_H)^2$, the discriminant is negative and the approach is a damped oscillation. In the worked case ($\tau_W = 4$, $\tau_H = 1$, $g = 1$, $k = 3$):

$$
4\lambda^2 + 5\lambda + 4 = 0 \implies \lambda = \frac{-5 \pm i\sqrt{64 - 25}}{8} = -\frac{5}{8} \pm i\,\frac{\sqrt{39}}{8}.
$$

Damped oscillatory modes and a stable final steady state coexist naturally here. The observed trajectory depends on initial conditions and disturbance entry; do not interpret the modal frequency as a universal biological rhythm.

Adding an explicit transport delay, reversing feedback sign, adding higher-order stages, or introducing nonlinear saturation can alter stability. The unconditional stability guarantee applies solely to these two linear equations: "negative feedback always stabilizes every system" is false in general, and conversely, observing oscillations in one measured signal neither uniquely identifies a hormone loop nor proves instability.

## Bound the controller and test reserve

Real effectors have finite operating limits. Suppose the controller target $-kw$ is clipped to $[h_{\min}, h_{\max}]$ before relaxation:

$$
\tau_H\dot{h} = \operatorname{clip}(-kw,\; h_{\min},\; h_{\max}) - h.
$$

If the unbounded equilibrium $h^* = -kw^*$ falls outside $[h_{\min}, h_{\max}]$, it is inadmissible: one must solve the active saturated branch and verify that the requested target truly violates the bound (just like checking contact constraints in mechanics).

For the [feedback assignment](../assignments/coursework-04-feedback-and-reserve.md), take $\tau_W = 2$, $\tau_H = 1$, $g = 1$, $k = 2$, $u = 0.3$, and lower effector bound $h_{\min} = -0.1$:

$$
\begin{aligned}
\text{Unbounded trial:}&\quad w^* = \frac{0.3}{1 + (1)(2)} = 0.1, \qquad h^* = -2(0.1) = -0.2 < h_{\min} \;\; (\text{inadmissible}), \\
\text{Lower-saturated branch:}&\quad h_{\mathrm{sat}} = -0.1 \implies w_{\mathrm{sat}} = u + g h_{\mathrm{sat}} = 0.3 + (1)(-0.1) = 0.2, \\
\text{Consistency check:}&\quad -k w_{\mathrm{sat}} = -2(0.2) = -0.4 < -0.1 = h_{\min} \;\; (\text{active}).
\end{aligned}
$$

Exhausting effector reserve doubles the steady water deviation from $0.1$ to $0.2$ even though the nominal gains $(g, k)$ did not change.

## Bias changes what is sensed

If a sensor carries an additive offset $b$ so that it reads $w + b$, the unbounded controller target shifts to $-k(w + b)$:

$$
\begin{aligned}
0 &= u - w^* + g h^*, \qquad 0 = -h^* - k(w^* + b), \\
w^* &= \frac{u - g k b}{1 + g k}, \qquad h^* = -k(w^* + b) = -\frac{k(u + b)}{1 + g k}.
\end{aligned}
$$

Thus a single shifted output value can stem from altered disturbance $u$, degraded gain $gk$, effector saturation $h_{\min}$, or sensor bias $b$. Distinguishing these mechanisms requires controlled perturbations across multiple measured states rather than reading one steady value.

For rehearsal, take $\tau_W = 3$, $\tau_H = 1$, $g = 2$, $k = 1$, and $u = 0.3$. Derive the steady state, initial derivatives, and both modal eigenvalues analytically, then compare unbounded and clipped responses via local numerical integration, retaining state-equation residuals, active-branch checks, and step-size convergence; a smooth plot alone never validates biological interpretation.

## Sources and scope

[MIT OCW HST.542J Organ Transport Systems Spring 2004 calendar](https://ocw.mit.edu/courses/hst-542j-quantitative-physiology-organ-transport-systems-spring-2004/pages/calendar/) supplies link-only control/integration scope, and [OpenStax A&P 2e endocrine kidney regulation](https://openstax.org/books/anatomy-and-physiology-2e/pages/25-8-endocrine-regulation-of-kidney-function) supports the general water-retention context. The equations, parameter sets, and interpretation tasks are original and developed with substantial AI assistance; no source problem, data, or physiological response curve was imported. This is a local normalized model, not a complete endocrine system or a health assessment. Qualified review and measured workload remain open; the package is partial and unreviewed.
