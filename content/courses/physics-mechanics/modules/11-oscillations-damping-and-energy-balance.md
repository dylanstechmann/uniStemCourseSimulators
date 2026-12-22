# Oscillations, damping and energy balance

## Learning objectives

1. Calculate natural and damped frequencies under a stated mass–spring model.
2. Relate the damped solution to initial conditions and an energy-loss balance.
3. Distinguish decay, critical damping and driven-response claims.

## A restoring law and an equilibrium

Let $x(t)$ measure one-dimensional displacement from a declared static equilibrium of a synthetic point mass $m$ attached to an ideal linear spring of stiffness $k$ and an ideal linear viscous damper of coefficient $c > 0$. With restoring force $F_s = -k x$, linear drag $F_d = -c\dot{x}$, and no external driving force for $t \ge 0$, Newton's second law yields the homogeneous linear second-order ODE

$$
m\frac{d^2 x}{dt^2} + c\frac{dx}{dt} + k x = 0 \iff \ddot{x} + 2\delta\,\dot{x} + \omega_0^2 x = 0,
$$

where the **undamped natural angular frequency** $\omega_0$ and **exponential decay rate** $\delta$ are defined by

$$
\omega_0 = \sqrt{\frac{k}{m}}, \qquad \delta = \frac{c}{2m}.
$$

Any constant gravitational force on a vertical spring is already absorbed into the static equilibrium shift $x_{\mathrm{eq}} = mg/k$; do not add $-mg$ again once $x$ is measured from static equilibrium.

Stipulate synthetic teaching parameters $m = 0.50\,\mathrm{kg}$, $k = 50\,\mathrm{N/m}$, and $c = 0.80\,\mathrm{N\cdot s/m}$ (not measured device or tissue properties). Then

$$
\begin{aligned}
\omega_0 &= \sqrt{\frac{k}{m}} = \sqrt{\frac{50\,\mathrm{N/m}}{0.50\,\mathrm{kg}}} = \sqrt{100}\,\mathrm{rad/s} = 10\,\mathrm{rad/s}, \\
\delta &= \frac{c}{2m} = \frac{0.80\,\mathrm{N\cdot s/m}}{2\,(0.50\,\mathrm{kg})} = 0.80\,\mathrm{s^{-1}}.
\end{aligned}
$$

Angular frequency $\omega$ ($\mathrm{rad/s}$) and ordinary cycle frequency $f = \omega / (2\pi)$ ($\mathrm{Hz} = \mathrm{s^{-1}}$) differ by a factor of $2\pi$; never read radians per second as cycles per second.

## Underdamped time dependence

Seeking exponential solutions $x(t) \propto e^{\lambda t}$ produces the characteristic equation $\lambda^2 + 2\delta\lambda + \omega_0^2 = 0$, with roots

$$
\lambda_{\pm} = -\delta \pm \sqrt{\delta^2 - \omega_0^2}.
$$

Because the selected parameters satisfy the **underdamped** inequality $\delta < \omega_0$ ($0.80 < 10$), the roots are a complex conjugate pair $\lambda_\pm = -\delta \pm i\omega_d$, defining the **damped angular frequency** $\omega_d$ and **damped period** $T_d$:

$$
\begin{aligned}
\omega_d &= \sqrt{\omega_0^2 - \delta^2} = \sqrt{10^2 - 0.80^2}\,\mathrm{rad/s} = \sqrt{99.36}\,\mathrm{rad/s} \approx 9.967949\,\mathrm{rad/s}, \\
T_d &= \frac{2\pi}{\omega_d} = \frac{2\pi}{\sqrt{99.36}}\,\mathrm{s} \approx 0.63034\,\mathrm{s}.
\end{aligned}
$$

The [OpenStax damped-oscillation section](https://openstax.org/books/university-physics-volume-1/pages/15-5-damped-oscillations) is a link-only reference for the basic regime distinction; all numerical examples here are constructed independently.

The general underdamped solution is $x(t) = e^{-\delta t}\bigl[A\cos(\omega_d t) + B\sin(\omega_d t)\bigr]$. Imposing initial conditions $x(0) = x_0 = 0.020\,\mathrm{m}$ and $\dot{x}(0) = 0$ gives $A = x_0$ and $\dot{x}(0) = -\delta A + \omega_d B = 0 \implies B = (\delta/\omega_d)\,x_0$, so

$$
x(t) = x_0\,e^{-\delta t}\!\left[\cos(\omega_d t) + \frac{\delta}{\omega_d}\sin(\omega_d t)\right].
$$

The sine term $(\delta/\omega_d)\sin(\omega_d t)$ is essential to enforce zero initial velocity while the exponential envelope $e^{-\delta t}$ is already sloping downward. Writing only $x_0 e^{-\delta t}\cos(\omega_d t)$ instead corresponds to nonzero initial velocity $\dot{x}(0) = -\delta x_0 = -0.016\,\mathrm{m/s}$, a distinct initial-value problem.

The exponential envelope decays as $e^{-\delta t}$. Solving $e^{-\delta t_{1/2}} = \frac{1}{2}$ yields the **envelope half-time**:

$$
t_{1/2} = \frac{\ln 2}{\delta} = \frac{\ln 2}{0.80\,\mathrm{s^{-1}}} \approx 0.866434\,\mathrm{s}.
$$

This envelope half-time is neither the damped period $T_d \approx 0.63034\,\mathrm{s}$ nor the time of any particular zero crossing. Displacement $x(t)$ oscillates through zero twice per period while the envelope remains positive. Always specify whether a reported decay time refers to displacement $x(t)$, envelope amplitude $e^{-\delta t}$, velocity $\dot{x}(t)$, or mechanical energy $E(t)$ (whose envelope scales as $e^{-2\delta t}$).

## Mechanical energy provides a second check

Instantaneous mechanical energy is the sum of kinetic and spring potential energy:

$$
E(t) = \frac{1}{2} m \dot{x}^2 + \frac{1}{2} k x^2.
$$

At $t = 0$ the mass is released from rest at $x_0 = 0.020\,\mathrm{m}$, so initial mechanical energy is

$$
E_0 = \frac{1}{2} k x_0^2 = \frac{1}{2}(50\,\mathrm{N/m})(0.020\,\mathrm{m})^2 = 0.0100\,\mathrm{J}.
$$

Differentiating $E(t)$ and substituting $m\ddot{x} + kx = -c\dot{x}$ yields the exact **power-dissipation identity**:

$$
\begin{aligned}
\frac{dE}{dt} &= \dot{x}\,(m\ddot{x} + kx) = \dot{x}\,(-c\dot{x}) = -c\dot{x}^2 \le 0, \\
E(t) + \int_{0}^{t} c\bigl[\dot{x}(\tau)\bigr]^2\,d\tau &= E_0.
\end{aligned}
$$

For $c > 0$, $E(t)$ is monotonically nonincreasing, and the cumulative drag dissipation $\int_0^t c\dot{x}^2\,d\tau$ accounts identically for the mechanical-energy reduction $E_0 - E(t)$ in this unforced model.

Crucially, $E(t)$ is **not** a pure exponential $E_0 e^{-2\delta t}$ at every instant: because $dE/dt = -c\dot{x}^2$, the energy curve flattens horizontally ($dE/dt = 0$) at every displacement turning point ($\dot{x} = 0$) and falls fastest near equilibrium crossings where $|\dot{x}|$ peaks. An envelope or cycle-averaged exponential $E_0 e^{-2\delta t}$ is an approximation that must be labeled rather than substituted for the exact instantaneous balance.

This energy identity also serves as a sign and numerical-stability check. Reversing the sign to $+c\dot{x}$ injects energy ($dE/dt = +c\dot{x}^2 \ge 0$) and models an unstable active system rather than passive damping. If a numerical integrator exhibits energy growth under $c \ge 0$ and zero external drive, inspect the discretization scheme and step size (as studied in Assignment 4) before inventing a physical explanation.

## The damping boundary

Setting the discriminant $\delta^2 - \omega_0^2 = 0$ defines **critical damping**, separating oscillatory from non-oscillatory regimes:

$$
\delta = \omega_0 \iff \frac{c_{\mathrm{crit}}}{2m} = \sqrt{\frac{k}{m}} \iff c_{\mathrm{crit}} = 2\sqrt{mk} = 2\sqrt{(0.50\,\mathrm{kg})(50\,\mathrm{N/m})} = 10\,\mathrm{N\cdot s/m}.
$$

Introducing the dimensionless damping ratio $\zeta = c / c_{\mathrm{crit}} = \delta / \omega_0$ classifies the three regimes cleanly:
- **Underdamped ($\zeta < 1$, $c < c_{\mathrm{crit}}$):** complex conjugate roots, decaying oscillations at $\omega_d = \omega_0\sqrt{1 - \zeta^2}$ (here $\zeta = 0.80 / 10 = 0.080$).
- **Critically damped ($\zeta = 1$, $c = c_{\mathrm{crit}}$):** repeated negative real root $\lambda = -\omega_0$, solution $(A + B t)e^{-\omega_0 t}$.
- **Overdamped ($\zeta > 1$, $c > c_{\mathrm{crit}}$):** two distinct negative real roots $\lambda_\pm = -\delta \pm \sqrt{\delta^2 - \omega_0^2}$, pure exponential decay without oscillation.

Substituting $c > c_{\mathrm{crit}}$ into $\sqrt{\omega_0^2 - \delta^2}$ and ignoring the imaginary result applies the wrong solution family. Critical damping is a mathematical boundary, not a universal engineering optimum or clinical interpretation; initial conditions, constraints, and the chosen settling metric all matter.

## Forcing changes the question

Adding a harmonic driving force $F_0\cos(\omega_{\mathrm{dr}} t)$ changes the equation to $m\ddot{x} + c\dot{x} + kx = F_0\cos(\omega_{\mathrm{dr}} t)$, whose steady-state displacement amplitude is

$$
X(\omega_{\mathrm{dr}}) = \frac{F_0}{\sqrt{(k - m\omega_{\mathrm{dr}}^2)^2 + (c\omega_{\mathrm{dr}})^2}}.
$$

When $c > 0$, the displacement amplitude peaks below $\omega_0$ (specifically at $\omega_{\mathrm{res}} = \sqrt{\omega_0^2 - 2\delta^2}$ provided $\zeta < 1/\sqrt{2}$), whereas steady-state velocity amplitude peaks at $\omega_0$ and transmitted force peaks at a different frequency. A frequency where one plotted signal peaks therefore does not uniquely determine $k$ without knowing $m$, $c$, and which variable was measured.

Transients following release or a step input also differ from the steady driven state. Sensor offset or gain alters apparent amplitude without changing the underlying ODE, whereas altering mass or boundary stiffness shifts $\omega_0$ itself. Separating measurement artifacts from parameter changes requires independent calibration, developed in the compliance lessons and lab.

## Worked example

**Problem.** For the synthetic oscillator $m = 0.50\,\mathrm{kg}$, $k = 50\,\mathrm{N/m}$, $c = 0.80\,\mathrm{N\cdot s/m}$ released from rest at $x_0 = 0.020\,\mathrm{m}$, compute $\omega_0$, $\delta$, $\omega_d$, $T_d$, $t_{1/2}$, $E_0$, and $c_{\mathrm{crit}}$, and state the exact initial-value solution.

**Step 1 (frequencies and regime check).** Compute $\omega_0 = \sqrt{50/0.50} = 10\,\mathrm{rad/s}$ and $\delta = 0.80/(2 \times 0.50) = 0.80\,\mathrm{s^{-1}}$, confirming $\delta < \omega_0$ (and $c = 0.80 < c_{\mathrm{crit}} = 2\sqrt{0.50 \times 50} = 10\,\mathrm{N\cdot s/m}$). Evaluate $\omega_d = \sqrt{100 - 0.64} = \sqrt{99.36} \approx 9.967949\,\mathrm{rad/s}$.

**Step 2 (period, envelope half-time, and exact waveform).** Divide $T_d = 2\pi/\omega_d \approx 0.63034\,\mathrm{s}$ and $t_{1/2} = \ln 2 / \delta \approx 0.866434\,\mathrm{s}$. Impose $\dot{x}(0) = 0$ to retain the sine term: $x(t) = 0.020\,e^{-0.80 t}\bigl[\cos(\omega_d t) + (0.80/\omega_d)\sin(\omega_d t)\bigr]\,\mathrm{m}$.

**Step 3 (energy check).** Compute $E_0 = \frac{1}{2}(50)(0.020)^2 = 0.0100\,\mathrm{J}$, and verify along any numerically integrated trajectory that $E(t) + \int_0^t c\dot{x}^2\,d\tau = E_0$ holds to numerical tolerance.

## Common mistakes

Do not confuse angular frequency ($\mathrm{rad/s}$) with cycle frequency ($\mathrm{Hz}$), envelope half-time ($\ln 2/\delta$) with period ($2\pi/\omega_d$), or the smooth envelope approximation $E_0 e^{-2\delta t}$ with exact instantaneous energy $E(t)$. Always check initial velocity $\dot{x}(0)$ alongside $x(0)$, test $c$ against $c_{\mathrm{crit}}$ before choosing a solution family, and avoid inferring a unique stiffness from a single response peak.

## Limits of this lesson

All parameters and motions are synthetic. Linear spring, linear drag and point-mass assumptions establish no real damping law, device stability limit or biological diagnosis. No apparatus or measurement procedure is supplied. Original instruction has substantial AI assistance. The package remains partial, unreviewed and formative-only.
