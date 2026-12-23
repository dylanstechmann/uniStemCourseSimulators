# Exact sampled PI states and Schur stability

A half-sample phase estimate is useful context, but a specified digital loop has an exact update order and state matrix. This original foundation derives a two-state PI implementation, proves its strict unit-circle stability conditions and compares it with a continuous-time design. All plant and gain values are normalized mathematical inputs, not controller settings for equipment.

## Preserve the sampling and update contract

For a first-order plant driven by a command held constant over each sampling period $T > 0$, the exact zero-order-hold (ZOH) recurrence is

$$
y[k + 1] = a\,y[k] + b\,u[k], \qquad a = e^{-T/\tau}, \qquad b = K_{\mathrm{plant}}(1 - a),
$$

with $0 < a < 1$ and $b > 0$. Let $z[k]$ store the discrete integral of tracking error $e[k] = r[k] - y[k]$, and declare an explicit **old-integrator update contract** in which $u[k]$ uses $z[k]$ (not $z[k+1]$):

$$
\begin{aligned}
u[k] &= k_p\bigl(r[k] - y[k]\bigr) + k_i\,z[k], \\
z[k + 1] &= z[k] + T\bigl(r[k] - y[k]\bigr).
\end{aligned}
$$

Substituting $u[k]$ into $y[k + 1]$ couples $(y[k], z[k])$ into a two-state linear recurrence. For a constant attainable reference $r[k] \equiv r$ and $k_i \ne 0$, the ideal steady-state equilibrium $(y^*, u^*, z^*)$ solves $y^* = a y^* + b u^*$ and $r - y^* = 0$:

$$
y^* = r, \qquad u^* = \frac{1 - a}{b}\,r, \qquad z^* = \frac{1 - a}{b k_i}\,r.
$$

Subtracting the equilibrium to form state deviations $\tilde{y}[k] = y[k] - y^*$ and $\tilde{z}[k] = z[k] - z^*$ yields the homogeneous closed-loop state matrix $A_d$ and its characteristic polynomial:

$$
\begin{aligned}
\begin{pmatrix} \tilde{y}[k + 1] \\ \tilde{z}[k + 1] \end{pmatrix} &= A_d \begin{pmatrix} \tilde{y}[k] \\ \tilde{z}[k] \end{pmatrix}, \qquad
A_d = \begin{pmatrix} a - b k_p & b k_i \\ -T & 1 \end{pmatrix}, \\
t = \operatorname{tr}(A_d) &= 1 + a - b k_p, \qquad d = \det(A_d) = a - b k_p + b k_i T, \\
p(\lambda) &= \det(\lambda I - A_d) = \lambda^2 - t\,\lambda + d.
\end{aligned}
$$

With physical units, $z$ carries output-times-time, $k_p$ carries input-per-output, and $k_i$ carries input-per-output-per-time; hence $b k_p$, $b k_i T$, the trace $t$, the determinant $d$, and the eigenvalues $\lambda$ are all dimensionless.

Using $z[k + 1]$ in $u[k]$ instead would modify the top row of $A_d$ (replacing $a - b k_p$ with $a - b(k_p + k_i T)$). Adding a one-step computational delay would introduce a third state. Never reuse the same characteristic polynomial after altering update timing. Clamping commands likewise turns the loop into a nonlinear hybrid recurrence rather than preserving this global linear matrix.

Existence of the algebraic equilibrium $(y^*, z^*)$ does not prove convergence; the strict eigenvalue conditions below supply that stability proof for the linear model. The update contract also has an immediate one-step diagnostic starting from rest ($y[0] = z[0] = 0$) with a unit step reference $r[0] = 1$:

$$
y[1] = b k_p, \qquad z[1] = T \qquad (\text{whereas using } z[1] \text{ inside } u[0] \text{ would give } y[1] = b k_p + b k_i T).
$$

One sample therefore exposes a timing mismatch that a final-value comparison misses.

## Derive strict unit-circle conditions

To test when both roots of $p(\lambda) = \lambda^2 - t\lambda + d = 0$ satisfy $|\lambda| < 1$ (strict Schur stability), apply the bilinear (Möbius) map $\lambda = \frac{1 + \eta}{1 - \eta}$, which maps the open left half-plane $\Re(\eta) < 0$ bijectively onto the open unit disk $|\lambda| < 1$. Multiplying $p\bigl(\frac{1+\eta}{1-\eta}\bigr)$ by $(1 - \eta)^2$ transforms $p(\lambda)$ into a real quadratic in $\eta$:

$$
\begin{aligned}
(1 - \eta)^2\,p\!\left(\frac{1 + \eta}{1 - \eta}\right) &= (1 + \eta)^2 - t(1 + \eta)(1 - \eta) + d(1 - \eta)^2 \\
&= (1 + t + d)\,\eta^2 + 2(1 - d)\,\eta + (1 - t + d).
\end{aligned}
$$

For a real quadratic $c_2\eta^2 + c_1\eta + c_0$, both roots satisfy $\Re(\eta) < 0$ if and only if $c_2, c_1, c_0$ share the same strict sign. Here the three coefficients sum to a strictly positive constant:

$$
(1 + t + d) + 2(1 - d) + (1 - t + d) = 4 > 0,
$$

which rules out the all-negative case. Therefore both discrete poles lie strictly inside the unit circle ($|\lambda_1|, |\lambda_2| < 1$) if and only if the **second-order Schur–Jury conditions** hold strictly:

$$
1 - t + d > 0, \qquad 1 + t + d > 0, \qquad 1 - d > 0.
$$

In terms of the loop parameters, notice that $1 - t + d = b k_i T > 0$ (requiring positive integral gain $k_i > 0$), $1 - d = 1 - a + b k_p - b k_i T > 0$ (bounding $k_i$ from above), and $1 + t + d = 2(1 + a - b k_p) + b k_i T > 0$ (preventing real-negative oscillation past $\lambda = -1$). The bilinear singularity at $\lambda = -1$ and boundary equalities require care; strict inequalities intentionally exclude marginal unit-circle poles. A continuous-time polynomial sign test never substitutes for this discrete characteristic.

## Worked and distinct rehearsal

**Worked model:** Set $a = b = 0.5$, $T = 1$, and $k_p = k_i = 1$:

$$
\begin{aligned}
A_d &= \begin{pmatrix} 0 & 0.5 \\ -1 & 1 \end{pmatrix}, \qquad t = 1, \qquad d = \frac{1}{2}, \\
\lambda_{1,2} &= \frac{1 \pm \sqrt{1 - 2}}{2} = \frac{1}{2} \pm \frac{1}{2}i, \qquad |\lambda_{1,2}| = \sqrt{\frac{1}{2}} < 1.
\end{aligned}
$$

Both poles lie strictly inside the unit circle, so the linear update decays geometrically.

**Rehearsal model:** Set $a = 0.8$, $b = 0.2$, $T = 1$, $k_p = 2$, and $k_i = 1$:

$$
\begin{aligned}
A_d &= \begin{pmatrix} 0.4 & 0.2 \\ -1 & 1 \end{pmatrix}, \qquad t = 1.4, \qquad d = 0.6, \\
\lambda_{1,2} &= 0.7 \pm i\sqrt{0.6 - 0.49} = 0.7 \pm i\sqrt{0.11}, \qquad |\lambda_{1,2}| = \sqrt{0.6} < 1, \\
1 - t + d &= 0.2 > 0, \qquad 1 + t + d = 3.0 > 0, \qquad 1 - d = 0.4 > 0.
\end{aligned}
$$

All three strict Schur–Jury quantities are positive. Holding $k_p = 2$ fixed and varying $k_i$ isolates the exact sampled integral-gain stability interval:

$$
\begin{aligned}
t &= 1.4, \qquad d = 0.4 + 0.2\,k_i, \\
1 - t + d &= 0.2\,k_i > 0 \implies k_i > 0, \\
1 - d &= 0.6 - 0.2\,k_i > 0 \implies k_i < 3, \\
1 + t + d &= 2.8 + 0.2\,k_i > 0 \implies \mathbf{0 < k_i < 3}.
\end{aligned}
$$

- At the boundary $k_i = 3$: $d = 1$ and the complex-conjugate pair sits directly on the unit circle ($|\lambda| = 1$), so the boundary is marginally stable rather than asymptotically stable.
- At $k_i = 4$: $d = 1.2$ and $|\lambda_{1,2}| = \sqrt{1.2} > 1$, so the sampled closed loop is **unstable** even though the open-loop plant ($a = 0.8$) is stable.

## Continuous stability does not settle implementation stability

The rehearsal's discrete plant matches a continuous first-order lag with $K_{\mathrm{plant}} = 1$, $\tau = -1/\ln(0.8)$, and sampling period $T = 1$. Closing a continuous-time PI controller with $k_p = 2$ and $k_i = 4$ around $G(s) = \frac{1}{\tau s + 1}$ gives the closed-loop characteristic polynomial

$$
1 + \left(2 + \frac{4}{s}\right)\frac{1}{\tau s + 1} = 0 \iff \tau s^2 + 3s + 4 = 0.
$$

Because $\tau > 0$, $3 > 0$, and $4 > 0$, every root of this continuous second-order polynomial lies strictly in the open left half-plane—yet the exact sampled old-integrator implementation with the exact same gains $(k_p, k_i) = (2, 4)$ is unstable ($|\lambda| = \sqrt{1.2} > 1$).

This is not a contradiction: the continuous ODE and the discrete recurrence are different dynamical systems. Discretization rule, hold behavior, and update timing all change stability limits. Even in the frequency domain, the exact normalized ZOH factor is

$$
H_{\mathrm{ZOH}}(i\omega) = e^{-i\omega T/2}\,\operatorname{sinc}\!\left(\frac{\omega T}{2}\right),
$$

whose first-lobe phase includes $-\omega T/2$ while its magnitude $\operatorname{sinc}(\omega T/2)$ is not identically $1$. Treating the hold as a pure time delay at all frequencies drops amplitude information.

## Verification and model limits

Compare direct sample-by-sample iteration of $(y[k], z[k])$ against powers $A_d^k$ across stable, boundary, and unstable gains under identical initial states. Include a repeated eigenvalue strictly inside the unit circle ($|\lambda| < 1$) to contrast decaying polynomial-times-geometric behavior ($k\lambda^{k-1}$) against polynomial growth at a boundary repeated pole ($|\lambda| = 1$). When adding actuator saturation, state the exact stored-command and integrator-clamping rule and analyze that nonlinear sequence directly rather than claiming the linear Schur inequalities establish its stability.

[MIT OCW 6.003 Fall 2011 calendar](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/calendar/) discrete approximation/Z-transform/sampling topics and selected [16.30 Fall 2010 digital-control scope](https://ocw.mit.edu/courses/16-30-feedback-control-systems-fall-2010/pages/lecture-notes/) are link-only references. The derivation and examples are original and AI-assisted; no source code, problem, figure or data is imported. General delayed/multirate/quantized control, robust guarantees, physical implementation and qualified review remain open; the course stays partial and unreviewed.
