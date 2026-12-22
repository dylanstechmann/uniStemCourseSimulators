# Sliding to rolling: contact velocity, torque and power

The [rolling lesson](10-torque-angular-momentum-and-rolling.md) assumes no slip and then checks whether static friction can sustain it. A rigid body launched onto a surface with mismatched translation and spin does not satisfy that constraint initially. Kinetic friction simultaneously alters center-of-mass translation and spin until the contact point's relative velocity reaches zero. This reading derives that finite-time transition, its retained rolling speed, and its contact-power energy ledger on a fixed horizontal surface. It concerns ideal mathematical bodies and gives no surface-treatment, braking or equipment instructions.

## Define signs at the contact point

Consider a symmetric rigid circular body of mass $m$, radius $R$, and central moment of inertia $I = \beta m R^2$ ($\beta > 0$, e.g., $\beta = \frac{1}{2}$ for a uniform solid cylinder, $\beta = \frac{2}{5}$ for a solid sphere, $\beta = 1$ for a thin hoop) moving on a fixed horizontal plane. Choose rightward center-of-mass velocity $v$ as positive and **clockwise** angular velocity $\omega$ as positive (so pure rightward rolling corresponds to $v = R\omega$). Define the instantaneous bottom-point **slip velocity** relative to the stationary floor:

$$
s(t) = v(t) - R\omega(t).
$$

Positive slip ($s > 0$) means the bottom contact patch slides right relative to the floor, so kinetic friction on the body points left ($-f$); negative slip ($s < 0$, overspin) means the bottom contact patch slides left relative to the floor, so kinetic friction points right ($+f$), even while the center of mass moves right ($v > 0$). Friction always opposes relative slip $s$, not necessarily center velocity $v$.

Stipulate rigid-body geometry, maintained horizontal contact ($N = mg$), constant kinetic friction coefficient $\mu$ while $s \neq 0$, zero external horizontal drive, and zero rolling resistance. In the $s > 0$ slipping phase ($f = \mu mg$ leftward, producing clockwise torque $+fR$ about the center of mass):

$$
\begin{aligned}
m\frac{dv}{dt} &= -f = -\mu m g \implies \frac{dv}{dt} = -\mu g, \\
I\frac{d\omega}{dt} &= +f R \implies (\beta m R^2)\frac{d\omega}{dt} = \mu m g R \implies R\frac{d\omega}{dt} = +\frac{\mu g}{\beta}, \\
\frac{ds}{dt} &= \frac{dv}{dt} - R\frac{d\omega}{dt} = -\mu g\!\left(1 + \frac{1}{\beta}\right).
\end{aligned}
$$

Whenever $s(0) > 0$, this constant negative rate drives $s(t)$ linearly to zero at a finite transition event $t = t_*$. These kinetic-friction ODEs hold **strictly** on $0 \le t < t_*$: extending the same constant signed force past $t_*$ would reverse the slip sign while friction still pointed left, violating the contact law.

## Transition time and the retained rolling speed

Let initial center velocity be $u = v(0)$ and initial rim speed be $w_0 = R\omega(0)$, with initial slip $s_0 = u - w_0$. For $s_0 > 0$, setting $s(t_*) = s_0 - \mu g(1 + 1/\beta)\,t_* = 0$ determines the transition time $t_*$ and common rolling state $v_* = R\omega_*$:

$$
\begin{aligned}
t_* &= \frac{u - w_0}{\mu g\,(1 + 1/\beta)} = \frac{\beta\,(u - w_0)}{(1 + \beta)\,\mu g}, \\
v_* &= u - \mu g\,t_* = u - \frac{\beta}{1 + \beta}(u - w_0) = \frac{u + \beta w_0}{1 + \beta}, \qquad \omega_* = \frac{v_*}{R}.
\end{aligned}
$$

An independent conservation check verifies $v_*$ in one line: because gravity and normal force have equal-and-opposite torques when $v$ is horizontal and kinetic friction acts right along the floor line, net torque about any stationary point on the floor line is zero, so angular momentum about the floor is conserved throughout slipping:

$$
L_{\mathrm{floor}} = m R u + I \omega_0 = m R v_* + I \frac{v_*}{R} \implies m R(u + \beta w_0) = m R(1 + \beta)\,v_* \implies v_* = \frac{u + \beta w_0}{1 + \beta}.
$$

For initially negative slip ($s_0 = u - w_0 < 0$), friction points right ($dv/dt = +\mu g$, $R\,d\omega/dt = -\mu g/\beta$), reversing the sign of $ds/dt = +\mu g(1 + 1/\beta)$ and replacing $(u - w_0)$ with $|u - w_0|$ in $t_*$:

$$
t_* = \frac{|u - w_0|}{\mu g\,(1 + 1/\beta)}, \qquad v_* = R\omega_* = \frac{u + \beta w_0}{1 + \beta}.
$$

Limiting checks verify the model: if $\mu \to 0$ with $u \neq w_0$, then $t_* \to \infty$ (rolling is never reached); if $u = w_0$ initially, then $t_* = 0$, $v_* = u$, and zero friction is needed on the ideal level surface once slip vanishes. Notably, $v_*$ is independent of $\mu$ under constant kinetic friction, whereas $t_*$ and stopping/transition distance scale as $1/\mu$. That cancellation is specific to this ideal model and does not imply that real tires or contacts are unaffected by surface properties.

## Worked spin-up example

Take synthetic parameters $m = 3\,\mathrm{kg}$, $R = 0.20\,\mathrm{m}$, solid-cylinder shape factor $\beta = 0.5$, initial forward slide $u = 4\,\mathrm{m/s}$ with zero initial spin ($w_0 = 0$), $\mu = 0.25$, and $g = 9.81\,\mathrm{m/s^2}$. Evaluating the transition state and duration:

$$
\begin{aligned}
v_* &= \frac{4 + 0.5\,(0)}{1 + 0.5} = \frac{8}{3}\,\mathrm{m/s} \approx 2.667\,\mathrm{m/s}, \qquad \omega_* = \frac{v_*}{R} = \frac{8/3}{0.20} = \frac{40}{3}\,\mathrm{rad/s} \approx 13.33\,\mathrm{rad/s}, \\
t_* &= \frac{4 - 0}{(0.25)(9.81)(1 + 2)} = \frac{4}{7.3575}\,\mathrm{s} \approx 0.54366293\,\mathrm{s}.
\end{aligned}
$$

Here center speed decreases from $4\,\mathrm{m/s}$ to $\frac{8}{3}\,\mathrm{m/s}$ while clockwise spin rises from $0$ to $\frac{40}{3}\,\mathrm{rad/s}$. If a calculation increases both translation and spin simultaneously from this unforced no-spin launch, a force or torque sign is inverted.

Checking the mechanical-energy ledger between $t = 0$ and $t = t_*$:

$$
\begin{aligned}
K_i &= \frac{1}{2} m u^2 + \frac{1}{2} I \omega_0^2 = \frac{1}{2}(3)(4)^2 + 0 = 24\,\mathrm{J}, \\
K_f &= \frac{1}{2} m v_*^2 + \frac{1}{2}(\beta m R^2)\!\left(\frac{v_*}{R}\right)^2 = \frac{1}{2} m (1 + \beta)\,v_*^2 = \frac{1}{2}(3)(1.5)\!\left(\frac{8}{3}\right)^2 = 16\,\mathrm{J}, \\
D &= K_i - K_f = 24\,\mathrm{J} - 16\,\mathrm{J} = 8\,\mathrm{J}.
\end{aligned}
$$

Linear momentum of the body alone is not conserved during slipping because the floor supplies horizontal friction impulse $J_f = m(v_* - u) = -4\,\mathrm{N\cdot s}$; conservation of $L_{\mathrm{floor}}$ holds instead.

## Power belongs to the force application point

During the positive-slip phase ($s > 0$), leftward kinetic friction $-f$ does negative translational power on the center of mass ($P_{\mathrm{trans}} = -f v$) while its clockwise torque $+fR$ does positive rotational power ($P_{\mathrm{rot}} = +fR\omega$). Adding both contributions yields the instantaneous mechanical power transferred by friction at the slipping contact patch:

$$
P_{\mathrm{contact}}(t) = P_{\mathrm{trans}} + P_{\mathrm{rot}} = -f v + f R\omega = -f(v - R\omega) = -f\,s(t) = -f\,|s(t)| \le 0.
$$

Because $s(t)$ decays linearly from $s_0 = u - w_0$ to $0$ over $[0, t_*]$, integrating $-P_{\mathrm{contact}}(t) = f|s(t)|$ computes the exact triangular area under the contact-power curve and derives the general dissipation identity:

$$
\begin{aligned}
D &= \int_{0}^{t_*} f\,|s(t)|\,dt = \frac{1}{2} f\,|u - w_0|\,t_* = \frac{1}{2}(\mu m g)\,|u - w_0|\,\frac{\beta\,|u - w_0|}{(1 + \beta)\,\mu g} \\
  &= \frac{1}{2} m \frac{\beta}{1 + \beta}\,(u - w_0)^2.
\end{aligned}
$$

The exact same formula results from algebraic subtraction $K_i - K_f = \frac{1}{2}m(u^2 + \beta w_0^2) - \frac{1}{2}m(1+\beta)v_*^2$. Notice that multiplying $f$ by the center-of-mass travel $\Delta x_{\mathrm{cm}}$ alone gives $f\,\Delta x_{\mathrm{cm}} = \frac{1}{2}m(u^2 - v_*^2)$, which omits the rotational energy gain $+\frac{1}{2}I\omega_*^2$ and therefore **overestimates** true dissipation $D$. Because $D \ge 0$, vanishes when $u = w_0$, and depends on $(u - w_0)^2$ independently of $\mu$, it provides a sharp diagnostic for sign errors. This rigid-body contact model does not predict microscopic heating, surface wear, or local temperature rise.

## A rehearsal that tests the opposite intuition

Compare two synthetic runs for a solid cylinder ($\beta = 0.5$, $m = 2\,\mathrm{kg}$, $\mu = 0.20$, $g = 9.81\,\mathrm{m/s^2}$):

1. **Pure initial slide ($u = 3\,\mathrm{m/s}$, $w_0 = 0$, $s_0 = +3\,\mathrm{m/s} > 0$):** friction points left, slowing the center and spinning up the cylinder until

$$
v_* = \frac{3 + 0}{1.5} = 2\,\mathrm{m/s}, \qquad t_* = \frac{3}{(0.20)(9.81)(3)} \approx 0.509684\,\mathrm{s}, \qquad D = \frac{1}{2}(2)\!\left(\frac{0.5}{1.5}\right)(3)^2 = 3\,\mathrm{J}.
$$

2. **Overspin launch ($u = 1\,\mathrm{m/s}$, $w_0 = 2\,\mathrm{m/s}$, $s_0 = -1\,\mathrm{m/s} < 0$):** the bottom patch slips **left**, so kinetic friction points **right**, **accelerating** the center of mass forward while slowing the spin until

$$
\begin{aligned}
v_* &= \frac{1 + 0.5\,(2)}{1.5} = \frac{4}{3}\,\mathrm{m/s} > u, \\
K_i &= \frac{1}{2}(2)\bigl(1^2 + 0.5\cdot 2^2\bigr) = 3\,\mathrm{J}, \qquad K_f = \frac{1}{2}(2)(1.5)\!\left(\frac{4}{3}\right)^2 = \frac{8}{3}\,\mathrm{J}, \\
D &= K_i - K_f = \frac{1}{3}\,\mathrm{J} = \frac{1}{2}(2)\!\left(\frac{1}{3}\right)(-1)^2.
\end{aligned}
$$

In the overspin run, translational kinetic energy increases from $1\,\mathrm{J}$ to $\frac{16}{9}\,\mathrm{J}$ while rotational kinetic energy drops from $2\,\mathrm{J}$ to $\frac{8}{9}\,\mathrm{J}$: the center speeds up even as total mechanical energy falls by $\frac{1}{3}\,\mathrm{J}$!

This overspin comparison disproves the slogan that friction always slows an object's center of mass. Report contact slip $s$, friction direction, center acceleration $dv/dt$, and contact power $-f|s|$ as separate signed quantities — they can carry different signs without contradiction. Once $s = 0$ is reached on this ideal horizontal unforced plane, static friction drops abruptly to $f_s = 0$; an incline or external torque after $t_*$ requires solving a new post-event static-friction balance and verifying $|f_s| \le \mu_s N$.

## Study task and boundaries

Before using feedback, derive the transition for both slip signs ($s_0 > 0$ and $s_0 < 0$), integrate the contact-power history $\int_0^{t_*} P_{\mathrm{contact}}(t)\,dt$, and test the no-slip ($u = w_0$) and frictionless ($\mu \to 0$) limits. The [contact-transition assignment](../assignments/coursework-03-contact-transition.md) asks for a phase-resolved simulation with an explicit event stop at $s = 0$ instead of blindly continuing kinetic friction.

MIT OCW [8.01SC Classical Mechanics Fall 2016 syllabus](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/syllabus/) and its rolling-dynamics/energy strand provide a link-only scope comparator. All explanations, inputs and derivations here are original and developed with substantial AI assistance; no source problem or diagram was imported. Deformable contact, moving belts, impacts, three-dimensional motion and real friction characterization remain outside this selected model. Qualified review and measured workload remain open; the course is partial and unreviewed.
