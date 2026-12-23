# Second-order systems and mechanical response

A mass–spring–damper model is a second-order differential equation because acceleration is the second derivative of position. It describes an idealized mechanical degree of freedom with inertia, elastic restoring force, viscous damping, and an applied load. A free-body diagram determines the signs; the coefficients then determine the natural time scale and the qualitative form of the transient.

## Derive the force balance

Let $x(t)$ be displacement from a chosen equilibrium, positive in one specified direction. For mass $m$, spring stiffness $k$, viscous damping coefficient $c$, and applied external force $F(t)$, summing forces on the free-body diagram with Newton's second law gives

$$
\begin{aligned}
m\ddot{x} &= F(t) - c\dot{x} - kx, \\
m\ddot{x} + c\dot{x} + kx &= F(t).
\end{aligned}
$$

The spring force $-kx$ opposes displacement from equilibrium, and the viscous damper force $-c\dot{x}$ opposes velocity. Moving those opposing forces to the left-hand side gives them positive coefficients. This sign convention assumes positive $x$ in the direction of the applied force; choosing the opposite direction flips signs consistently without changing the physical prediction.

Dimensional analysis provides an immediate check on the equation:

$$
[m\ddot{x}] = \mathrm{kg}\cdot\frac{\mathrm{m}}{\mathrm{s}^2} = \mathrm{N},
\qquad
[c\dot{x}] = \left(\frac{\mathrm{N\cdot s}}{\mathrm{m}}\right)\!\left(\frac{\mathrm{m}}{\mathrm{s}}\right) = \mathrm{N},
\qquad
[kx] = \left(\frac{\mathrm{N}}{\mathrm{m}}\right)\!\mathrm{m} = \mathrm{N}.
$$

If the coordinate is measured from a reference that is not the static equilibrium, a constant load $F_0$ shifts the equilibrium position by $x_{\mathrm{eq}} = F_0 / k$. Shifting coordinates to $u(t) = x(t) - x_{\mathrm{eq}}$ isolates the transient response around that equilibrium.

## Natural frequency and damping ratio

For the unforced system, set $F(t) = 0$ and divide by the mass $m > 0$:

$$
\ddot{x} + \frac{c}{m}\dot{x} + \frac{k}{m}x = 0.
$$

Define the **undamped natural angular frequency** $\omega_n$ and the dimensionless **damping ratio** $\zeta$ (comparing $c$ to the critical damping coefficient $c_c = 2\sqrt{km}$):

$$
\omega_n = \sqrt{\frac{k}{m}},
\qquad
\zeta = \frac{c}{2\sqrt{km}} = \frac{c}{2m\omega_n},
\qquad
\ddot{x} + 2\zeta\omega_n\dot{x} + \omega_n^2 x = 0.
$$

Here $\omega_n$ is measured in $\mathrm{rad/s}$ when time is in seconds, and $\zeta$ is dimensionless. The frequency $\omega_n$ sets the inertia–stiffness time scale, while $\zeta$ determines whether the unforced motion oscillates or decays monotonically.

**Worked example.** For synthetic parameters $m = 2\,\mathrm{kg}$, $k = 50\,\mathrm{N/m}$, and $c = 3\,\mathrm{N\cdot s/m}$,

$$
\omega_n = \sqrt{\frac{50}{2}} = 5\,\mathrm{rad/s},
\qquad
\zeta = \frac{3}{2\sqrt{50 \times 2}} = \frac{3}{20} = 0.15,
$$

so the response is underdamped ($0 \le \zeta < 1$). For the separate system in the practice force-balance question, $m = 2\,\mathrm{kg}$, $k = 8\,\mathrm{N/m}$, and $c = 3\,\mathrm{N\cdot s/m}$ give

$$
\omega_n = \sqrt{\frac{8}{2}} = 2\,\mathrm{rad/s},
\qquad
\zeta = \frac{3}{2\sqrt{8 \times 2}} = \frac{3}{8} = 0.375.
$$

These values are synthetic and illustrate classification, not a measured tissue or device.

## Classify the unforced transient

Substituting the exponential trial $x(t) = e^{st}$ into $\ddot{x} + 2\zeta\omega_n\dot{x} + \omega_n^2 x = 0$ yields the characteristic equation and its quadratic roots:

$$
s^2 + 2\zeta\omega_n s + \omega_n^2 = 0
\implies
s_{1,2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}.
$$

The sign of the discriminant $\zeta^2 - 1$ separates three qualitative transient regimes:

- **Underdamped ($0 \le \zeta < 1$):** the roots form a complex-conjugate pair $s_{1,2} = -\zeta\omega_n \pm i\omega_d$, where the damped angular frequency is $\omega_d = \omega_n\sqrt{1 - \zeta^2}$. The response oscillates inside a decaying exponential envelope when $\zeta > 0$ (and oscillates without decay at $\zeta = 0$ in the ideal model):

$$
x(t) = e^{-\zeta\omega_n t}\bigl(A\cos(\omega_d t) + B\sin(\omega_d t)\bigr),
\qquad
A = x_0,
\qquad
B = \frac{v_0 + \zeta\omega_n x_0}{\omega_d}.
$$

- **Critically damped ($\zeta = 1$):** there is a repeated real root $s_1 = s_2 = -\omega_n$, giving the general solution

$$
x(t) = (C_1 + C_2 t)\,e^{-\omega_n t},
\qquad
C_1 = x_0,
\qquad
C_2 = v_0 + \omega_n x_0.
$$

The response returns without oscillation; for the ideal linear model it marks the boundary between oscillatory and nonoscillatory transients.

- **Overdamped ($\zeta > 1$):** there are two distinct negative real roots $s_{1,2} = -\omega_n\bigl(\zeta \mp \sqrt{\zeta^2 - 1}\bigr) < 0$, giving a nonoscillatory sum of two decaying exponentials:

$$
x(t) = C_1 e^{s_1 t} + C_2 e^{s_2 t},
\qquad
C_1 = \frac{v_0 - s_2 x_0}{s_1 - s_2},
\qquad
C_2 = \frac{s_1 x_0 - v_0}{s_1 - s_2}.
$$

The slower mode (closer to zero) dominates the late-time decay.

For the worked example with $\zeta = 0.15$ and $\omega_n = 5\,\mathrm{rad/s}$, the damped angular frequency is

$$
\omega_d = \omega_n\sqrt{1 - \zeta^2} = 5\sqrt{1 - 0.15^2} \approx 4.943\,\mathrm{rad/s} \approx 4.94\,\mathrm{rad/s},
$$

and for the second example ($\omega_n = 2\,\mathrm{rad/s}$, $\zeta = 0.375$), $\omega_d = 2\sqrt{1 - 0.375^2} \approx 1.854\,\mathrm{rad/s}$. In every underdamped case $\omega_d < \omega_n$ because damping slows the oscillation rate. Notice that every solution form above requires both an **initial displacement** $x(0) = x_0$ and an **initial velocity** $\dot{x}(0) = v_0$: a second-order equation requires both initial conditions to select one trajectory. Identical coefficients with different initial states produce different amplitudes and phases.

## Forced response to an applied force

When $F(t)$ is nonzero, linearity splits the complete response into a free transient determined by the initial conditions and a particular **forced response** driven by $F(t)$:

$$
x(t) = x_h(t) + x_p(t).
$$

For sinusoidal forcing $F(t) = F_0\cos(\omega t)$, substituting the steady-state complex response $z_p(t) = Z\,e^{i\omega t}$ into $m\ddot{z} + c\dot{z} + kz = F_0 e^{i\omega t}$ gives

$$
\begin{aligned}
\bigl[(k - m\omega^2) + i c\omega\bigr] Z &= F_0, \\
|Z| &= \frac{F_0}{\sqrt{(k - m\omega^2)^2 + (c\omega)^2}}
= \frac{F_0 / k}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}},
\qquad
r = \frac{\omega}{\omega_n}.
\end{aligned}
$$

Thus the displacement amplitude relative to the static deflection $F_0 / k$ is the dimensionless magnification factor

$$
M(r, \zeta) = \frac{|Z|}{F_0 / k} = \frac{1}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}},
\qquad
r = \frac{\omega}{\omega_n}.
$$

Near $r = 1$, a lightly damped system responds strongly, while damping limits the peak height. Because the free transient $x_h(t)$ and the forced steady response $x_p(t)$ are distinct parts of the solution, the initial oscillation should not be mistaken for the long-time periodic behavior under sustained loading.

## Know where the model applies

The constant-coefficient model assumes a linear spring, a viscous damper, a fixed mass, and one coordinate with the stated boundary conditions. It can be a useful local approximation for small motions or a limited frequency range. Biological tissues and robotic mechanisms can have nonlinear stiffness, viscoelastic memory, changing contact, multiple coupled modes, or active control. In those cases a fitted $m$, $c$, or $k$ may summarize one test regime rather than remain valid under another loading condition.

Before interpreting a measured response, state the coordinate, reference equilibrium, force direction, initial position and velocity, units, loading frequency, and regime used to identify parameters. A free-body diagram checks force signs; units check dimensions; and comparing observed decay or oscillation with the predicted response checks whether the model is plausible over the interval of interest.

## Common mistakes

- Giving the spring or damping term a negative coefficient after already moving its opposing force to the left side.
- Confusing natural angular frequency with damping ratio, or assigning units to the dimensionless ratio $\zeta$.
- Classifying the response from $\omega_n$ alone without computing or interpreting $\zeta$.
- Forgetting that a second-order model needs both initial displacement and initial velocity.
- Applying a linear viscous model outside the deformation or frequency range it represents.
