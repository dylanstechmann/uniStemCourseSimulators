# Dynamic feedback and the limits of a DC gain calculation

The finite-feedback reading derives $A_0/(1 + \beta A_0)$ for a static amplifier. A dynamic amplifier must also have a stable closed-loop trajectory. Negative feedback in a block diagram is not by itself that stability proof. This original three-state example makes the distinction exact using invented pole/gain coefficients rather than a real op-amp specification.

## Add a declared dynamic model

Stipulate a third-order identical-pole open-loop transfer function $A(s) = A_0/(1 + s/\omega)^3$ with $A_0, \omega > 0$ and a constant nonnegative feedback fraction $\beta \ge 0$. With error signal $v_e = v_{\mathrm{in}} - \beta v_o$ and DC loop gain $G = \beta A_0$, the closed-loop transfer function $T(s)$ and characteristic equation are

$$
\begin{aligned}
T(s) &= \frac{V_o(s)}{V_{\mathrm{in}}(s)} = \frac{A(s)}{1 + \beta A(s)} = \frac{A_0}{(1 + s/\omega)^3 + G}, \\
\left(1 + \frac{s}{\omega}\right)^3 + G &= 0 \iff \left(\frac{s}{\omega}\right)^3 + 3\left(\frac{s}{\omega}\right)^2 + 3\left(\frac{s}{\omega}\right) + (1 + G) = 0.
\end{aligned}
$$

The three open-loop poles sit safely in the left half-plane at $s = -\omega$. Closed-loop poles solve $(1 + s/\omega)^3 = -G = G e^{j\pi(2k+1)}$ ($k = 0, 1, 2$). Letting $q = \sqrt[3]{G} = G^{1/3}$ and multiplying by the three cube roots of $-1$ ($-1$ and $\frac{1}{2} \pm j\frac{\sqrt{3}}{2}$) produces all three closed-loop roots in exact closed form:

$$
\begin{aligned}
s_1 &= -\omega(1 + q), \\
s_{2,3} &= \omega\left(-1 + \frac{q}{2}\right) \pm j\,\omega\,\frac{\sqrt{3}}{2}\,q, \qquad q = G^{1/3}.
\end{aligned}
$$

The real pole $s_1$ moves deeper into the left half-plane as $G$ grows, but the complex-conjugate pair $s_{2,3}$ moves rightward and crosses the imaginary axis when $-1 + q/2 = 0$:

$$
\mathrm{Re}(s_{2,3}) < 0 \iff \frac{q}{2} < 1 \iff q < 2 \iff 0 \le G < 8.
$$

(Independently, applying the Routh–Hurwitz criterion to the expanded cubic gives $3 \cdot 3 > 1 + G \iff G < 8$.) For $0 \le G < 8$, all roots have strictly negative real parts. At $G = 8$, the pair sits on the imaginary axis at $s_{2,3} = \pm j\sqrt{3}\,\omega$ (where each pole contributes $-60^\circ$ for a total $-180^\circ$ phase shift and $|A(j\sqrt{3}\,\omega)| = A_0/8$), and for $G > 8$ the pair enters the right half-plane. This threshold belongs solely to the stipulated identical-pole model; it is not a universal op-amp gain limit. A different pole distribution or feedback network requires a new characteristic equation.

## Formal equilibrium and attracting response differ

Setting $s = 0$ gives the formal DC transfer $T(0) = A_0/(1 + G)$ for any $G \ge 0$. That algebraic equilibrium value does not prove that a trajectory approaches it. When $\mathrm{Re}(s_{2,3}) > 0$, the equilibrium still exists algebraically while perturbations grow exponentially away from it. Real output limits, slew rate and additional nonlinear states eventually dominate; the linear model does not describe that eventual behavior.

A compatible three-state realization (cascading three first-order lags of bandwidth $\omega$) yields the linear system $\dot{\mathbf{x}} = \mathbf{M}\mathbf{x} + \mathbf{b}\,v_{\mathrm{in}}$:

$$
\begin{aligned}
x_1' &= \omega\bigl[A_0(v_{\mathrm{in}} - \beta v_o) - x_1\bigr], \qquad
x_2' = \omega(x_1 - x_2), \qquad
v_o' = \omega(x_2 - v_o), \\
\mathbf{M} &= \omega\begin{pmatrix} -1 & 0 & -G \\ 1 & -1 & 0 \\ 0 & 1 & -1 \end{pmatrix}, \qquad
\mathbf{b} = \begin{pmatrix} \omega A_0 \\ 0 \\ 0 \end{pmatrix}, \qquad
\mathbf{x}_{\mathrm{eq}} = -\mathbf{M}^{-1}\mathbf{b}\,v_{\mathrm{in}} \implies v_{o,\mathrm{eq}} = \frac{A_0}{1 + G}\,v_{\mathrm{in}}.
\end{aligned}
$$

This realization supplies independent initial-derivative, eigenvalue ($\det(s\mathbf{I} - \mathbf{M}) = (s+\omega)^3 + \omega^3 G$) and numerical ODE checks. Do not add a post-step hard clamp and then claim the same linear differential equations were solved. If an assumed linear range is violated, report an event boundary or explicitly define a different nonlinear model.

## Worked stable comparison

Choose $A_0 = 100$, $\beta = 0.04$, and $\omega = 1000\,\mathrm{rad/s}$. Then $G = \beta A_0 = 4 < 8$, $q = 4^{1/3} \approx 1.58740105$, and the static gain and closed-loop poles are

$$
\begin{aligned}
T(0) &= \frac{A_0}{1 + G} = \frac{100}{5} = 20 \quad \left(\text{vs. ideal } \frac{1}{\beta} = 25\right), \\
s_1 &= -1000(1 + 4^{1/3}) \approx -2587.40105\,\mathrm{s}^{-1}, \\
s_{2,3} &= 1000\left(-1 + \frac{4^{1/3}}{2}\right) \pm j\,1000\,\frac{\sqrt{3}}{2}\,4^{1/3} \approx (-206.299474 \pm 1374.72964\,i)\,\mathrm{s}^{-1}.
\end{aligned}
$$

All three modes decay, but the slow lightly damped oscillatory pair ($\mathrm{Re} \approx -206.3\,\mathrm{s}^{-1}$) dominates the transient long after the fast real pole ($-2587.4\,\mathrm{s}^{-1}$) dies out, showing that a single static error estimate does not describe transient behavior.

The formal gain error and the decay modes answer separate questions. A configuration can have a modest static error yet a poor oscillatory transient; another can be well damped yet have substantial finite-gain error. Numerical plots should be compared with the actual characteristic roots and original state equations.

## Distinct rehearsal and unstable variant

For the stable rehearsal, take $A_0 = 200$, $\beta = 0.005$, and $\omega = 1000\,\mathrm{rad/s}$, giving $G = 1$ ($q = 1$):

$$
\begin{aligned}
G &= (0.005)(200) = 1 < 8, \qquad T(0) = \frac{200}{1 + 1} = 100, \\
s_1 &= -1000(1 + 1) = -2000\,\mathrm{s}^{-1}, \\
s_{2,3} &= \bigl(-500 \pm 500\sqrt{3}\,i\bigr)\,\mathrm{s}^{-1} \approx (-500 \pm 866.025404\,i)\,\mathrm{s}^{-1}.
\end{aligned}
$$

These roots describe homogeneous deviations around the equilibrium, not a direct specification of every forced response peak.

For a separate unstable variant, keep $A_0 = 200$ and $\omega = 1000\,\mathrm{rad/s}$ but increase feedback to $\beta = 0.135$, giving $G = 27 > 8$ ($q = 3$):

$$
\begin{aligned}
G &= (0.135)(200) = 27 > 8, \qquad T(0) = \frac{200}{1 + 27} = \frac{200}{28} = \frac{50}{7} \approx 7.142857, \\
s_1 &= -1000(1 + 3) = -4000\,\mathrm{s}^{-1}, \\
s_{2,3} &= \bigl(+500 \pm 1500\sqrt{3}\,i\bigr)\,\mathrm{s}^{-1} \approx (+500 \pm 2598.07621\,i)\,\mathrm{s}^{-1}.
\end{aligned}
$$

Because $\mathrm{Re}(s_{2,3}) = +500\,\mathrm{s}^{-1} > 0$, perturbations grow exponentially as $e^{+500 t}\cos(2598.08\,t + \phi)$ despite the negative feedback sign and stable open-loop poles. Its finite formal DC gain $200/28$ is not an attracting steady response.

At the critical boundary $G = 8$ ($q = 2$), the eigenvalues are

$$
s_1 = -3000\,\mathrm{s}^{-1}, \qquad s_{2,3} = \pm j\,1000\sqrt{3}\,\mathrm{s}^{-1} \approx \pm 1732.0508\,i\,\mathrm{s}^{-1},
$$

so the imaginary pair neither decays nor grows in the ideal linear model. Do not label that boundary asymptotically stable, and do not infer a real sustained oscillator amplitude from it. Amplitude selection and actual oscillation require nonlinear device and circuit information absent here.

## Verification and model-specific compensation reasoning

Construct the three-state matrix $\mathbf{M}$ and compare its eigenvalues directly with the closed-form roots of $(1 + s/\omega)^3 + G = 0$. Integrate a small perturbation for stable ($G = 1, 4$) and unstable ($G = 27$) loops, halve the integration step and compare growth or decay against $e^{\mathrm{Re}(s_{2,3})t}$ before any declared linear-range event. Use a zero-input perturbation ($v_{\mathrm{in}} = 0$) to separate homogeneous modes cleanly from a forced equilibrium.

A compensation study can shift a pole or modify the feedback law and recompute the characteristic equation, but the equal-pole threshold $G = 8$ cannot simply be carried across that change. Stability, bandwidth, settling, input/output range and noise are separate constraints. A manufacturer's device data and loading could alter all of them.

[MIT OCW 6.002 Spring 2007 calendar](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/calendar/) lecture 23 identifies feedback stability and oscillators. [Texas Instruments SLOA020A, March 2001](https://www.ti.com/lit/an/sloa020a/sloa020a.pdf) provides link-only loop/stability/compensation concept support. The model, derivation and parameters here are original, not a copied TI circuit or a particular product's poles. No source figure, table or assessment is imported. Full compensation design, physical validation and qualified review remain open; the course stays partial and unreviewed.
