# Time scaling, clearance and stopping bounds

**Status:** original formative instruction with substantial AI assistance. Paths, speeds, accelerations, latency and clearance values are synthetic. This lesson distinguishes a geometric path from its timing and gives conditional paper checks for motion limits. It provides no certified stopping distance or permission to operate a robot.

## Learning objectives

1. Calculate velocity and acceleration from a declared path and time scaling.
2. Choose a duration that satisfies stated scalar speed and acceleration limits.
3. Combine latency, braking and geometric allowances without treating a sampled path as continuously verified.

## A path does not specify its execution time

Let $\mathbf{q}(s)$ describe a smooth joint-space geometric path for path parameter $s \in [0, 1]$, and let a monotonic time scaling $s(t)$ map $t \in [0, T]$ onto $[0, 1]$. Differentiating with respect to time gives joint velocity, joint acceleration, and task-space velocity:

$$
\begin{aligned}
\dot{\mathbf{q}}(t) &= \mathbf{q}_s(s)\,\dot{s}(t), \\
\ddot{\mathbf{q}}(t) &= \mathbf{q}_s(s)\,\ddot{s}(t) + \mathbf{q}_{ss}(s)\,\bigl[\dot{s}(t)\bigr]^2, \\
\mathbf{v}(t) &= J\bigl(\mathbf{q}(s(t))\bigr)\,\dot{\mathbf{q}}(t),
\end{aligned}
$$

where $\mathbf{q}_s = d\mathbf{q}/ds$ and $\mathbf{q}_{ss} = d^2\mathbf{q}/ds^2$. Along a straight joint-space segment, $\mathbf{q}_{ss} = \mathbf{0}$. Along a curved path, the centripetal curvature term $\mathbf{q}_{ss}\dot{s}^2$ persists even when $\dot{s}$ is constant ($\ddot{s} = 0$); omitting it underestimates acceleration and required dynamic torque.

A straight joint-space path generally curves in Cartesian space, and its tool velocity $J(\mathbf{q})\dot{\mathbf{q}}$ varies with posture even at constant joint speed. Conversely, a straight Cartesian path requires feasible inverse configurations across its entire interior, not merely at its endpoints. Slowing the time scaling reduces $|\dot{\mathbf{q}}|$ and $|\ddot{\mathbf{q}}|$ without altering the geometric path: it can satisfy a speed or torque constraint, but it can never remove a geometric collision or make an unreachable pose reachable.

## A cubic scaling makes endpoint velocity zero

For a scalar move $\Delta q = q_1 - q_0$ completed in duration $T > 0$, define normalized time $s = t/T \in [0, 1]$. Imposing the four boundary conditions $q(0) = q_0$, $q(T) = q_0 + \Delta q$, and $\dot{q}(0) = \dot{q}(T) = 0$ uniquely determines the cubic polynomial time scaling:

$$
\begin{aligned}
q(t) &= q_0 + \Delta q\,\bigl(3s^2 - 2s^3\bigr), \\
\dot{q}(t) &= \frac{\Delta q}{T}\,\bigl(6s - 6s^2\bigr), \\
\ddot{q}(t) &= \frac{\Delta q}{T^2}\,\bigl(6 - 12s\bigr).
\end{aligned}
$$

Endpoint velocities vanish identically ($\dot{q}(0) = \dot{q}(T) = 0$), while endpoint accelerations are nonzero ($\ddot{q}(0) = +6\Delta q/T^2$, $\ddot{q}(T) = -6\Delta q/T^2$), creating an acceleration step if joined to a stationary dwell. Optimizing $|\dot{q}|$ (zero of $\ddot{q}$ at $s = 1/2$) and $|\ddot{q}|$ (linear extremum at $s \in \{0, 1\}$) yields the exact peak magnitudes and minimum feasible duration under declared caps $v_{\max}, a_{\max} > 0$:

$$
\begin{aligned}
\max_{t \in [0, T]} |\dot{q}(t)| &= \frac{3|\Delta q|}{2T} = \frac{1.5|\Delta q|}{T} \le v_{\max}
\quad \Longleftrightarrow \quad T \ge \frac{1.5|\Delta q|}{v_{\max}}, \\
\max_{t \in [0, T]} |\ddot{q}(t)| &= \frac{6|\Delta q|}{T^2} \le a_{\max}
\quad \Longleftrightarrow \quad T \ge \sqrt{\frac{6|\Delta q|}{a_{\max}}}, \\
T_{\min} &= \max\!\left(\frac{1.5|\Delta q|}{v_{\max}},\; \sqrt{\frac{6|\Delta q|}{a_{\max}}}\right).
\end{aligned}
$$

To eliminate endpoint acceleration jumps as well ($\ddot{q}(0) = \ddot{q}(T) = 0$), use the quintic time scaling $\sigma_5(s) = 10s^3 - 15s^4 + 6s^5$:

$$
\begin{aligned}
\sigma_5(s) &= 10s^3 - 15s^4 + 6s^5, \\
\sigma_5'(s) &= 30s^2 - 60s^3 + 30s^4 = 30s^2(1 - s)^2, \qquad \max_{s \in [0, 1]} \sigma_5'(s) = \sigma_5'\!\left(\frac{1}{2}\right) = \frac{15}{8} = 1.875, \\
\sigma_5''(s) &= 60s - 180s^2 + 120s^3 = 60s(1 - s)(1 - 2s).
\end{aligned}
$$

Because its peak normalized speed is $1.875 > 1.5$, the quintic requires a $25\%$ longer duration than the cubic under an identical speed cap $v_{\max}$. Smooth endpoints do not automatically minimize time or satisfy dynamic actuator limits; geometry, time scaling, and torque envelopes must be verified together.

## Stopping begins after information and actuation delays

For a one-dimensional constructed motion at positive speed $v$, suppose a hazard is detected and braking begins after total latency $\ell$, followed immediately by constant deceleration $a > 0$ until rest. Adding a separately declared deterministic position allowance $\delta \ge 0$ gives the conditional stopping distance allowance:

$$
\begin{aligned}
d_{\mathrm{latency}} &= v\ell, \qquad
d_{\mathrm{brake}} = \int_0^{v/a} (v - a\tau)\,d\tau = \frac{v^2}{2a}, \\
d_{\mathrm{allow}} &= v\ell + \frac{v^2}{2a} + \delta, \qquad
r_{\mathrm{clear}} = c_{\mathrm{static}} - d_{\mathrm{allow}}.
\end{aligned}
$$

Every term is conditional: the expression assumes zero acceleration during latency $\ell$, known initial speed $v$, immediate constant deceleration $a$ thereafter, and adequate braking torque under the current payload and gravity. Real stopping distance also depends on jerk limits, communications, controller state, power-loss dynamics, and drive saturation. Without justified bounds on $\ell$ and $a$, this formula is not a measured guarantee.

Keep deterministic clearance allowance $\delta$ distinct from statistical standard uncertainty: substituting a single standard deviation ($1\sigma$) as if it were a strict worst-case bound changes the meaning of the claim. Correlated localization errors and moving obstacles require a broader analysis.

## Sampling needs a motion bound

Suppose a tracked point's speed satisfies $\|\dot{\mathbf{p}}(t)\|_2 \le V$ throughout an interval $[t_k, t_k + \Delta t]$. By the mean-value / integral inequality, its displacement from the checked sample is bounded by

$$
\|\mathbf{p}(t) - \mathbf{p}(t_k)\|_2 = \left\|\int_{t_k}^{t} \dot{\mathbf{p}}(\tau)\,d\tau\right\|_2 \le \int_{t_k}^{t} V\,d\tau \le V\,\Delta t.
$$

This bounds what a single point can traverse between samples, but does not cover rotating link interiors or elbows unless the bound applies to every point on every link body (developed in the whole-link clearance foundation). Positive clearance at sampled poses can conceal an interior collision between samples; report sampled evidence honestly unless a continuous motion bound supports a stronger claim.

## Worked example

Consider a synthetic scalar cubic joint move $\Delta q = 0.4\,\mathrm{rad}$ over $T = 2\,\mathrm{s}$:

$$
\begin{aligned}
\text{At } t = 1\,\mathrm{s}\ (s = 0.5): &\quad
q(1) - q_0 = 0.4\bigl(3(0.5)^2 - 2(0.5)^3\bigr) = 0.4(0.5) = 0.2\,\mathrm{rad}, \\
&\quad \dot{q}(1) = \frac{0.4}{2}\bigl(6(0.5) - 6(0.5)^2\bigr) = 0.2(1.5) = 0.3\,\mathrm{rad/s}, \\
\text{Peak acceleration } (s \in \{0, 1\}): &\quad
|\ddot{q}|_{\max} = \frac{6(0.4)}{2^2} = 0.6\,\mathrm{rad/s^2}.
\end{aligned}
$$

Now impose caps $v_{\max} = 0.2\,\mathrm{rad/s}$ and $a_{\max} = 0.4\,\mathrm{rad/s^2}$ on the same $\Delta q = 0.4\,\mathrm{rad}$ cubic move:

$$
\begin{aligned}
T_v &= \frac{1.5(0.4)}{0.2} = 3.0\,\mathrm{s}, \qquad
T_a = \sqrt{\frac{6(0.4)}{0.4}} = \sqrt{6} \approx 2.44949\,\mathrm{s}, \\
T_{\min} &= \max(3.0,\, 2.44949) = 3.0\,\mathrm{s}.
\end{aligned}
$$

The speed cap binds at $T = 3.0\,\mathrm{s}$ (reducing peak acceleration to $6(0.4)/3^2 \approx 0.267\,\mathrm{rad/s^2} \le 0.4\,\mathrm{rad/s^2}$), though scalar timing says nothing about obstacles or dynamic torque from another model.

For a separate Cartesian stopping check, take $v = 0.2\,\mathrm{m/s}$, $\ell = 0.05\,\mathrm{s}$, $a = 1\,\mathrm{m/s^2}$, deterministic position allowance $\delta = 0.003\,\mathrm{m}$, and supplied static clearance $c_{\mathrm{static}} = 0.040\,\mathrm{m}$:

$$
\begin{aligned}
d_{\mathrm{allow}} &= (0.2)(0.05) + \frac{0.2^2}{2(1)} + 0.003 = 0.010 + 0.020 + 0.003 = 0.033\,\mathrm{m}, \\
r_{\mathrm{clear}} &= 0.040 - 0.033 = 0.007\,\mathrm{m}.
\end{aligned}
$$

This $0.007\,\mathrm{m}$ nominal reserve is a conditional arithmetic result under the stated assumptions, not evidence that a real stop or protective system is safe.

## Common mistakes

Treating a geometric path as a timed trajectory, dropping the curvature acceleration $\mathbf{q}_{ss}\dot{s}^2$, assuming zero endpoint velocity implies zero endpoint acceleration, and attempting to fix a geometric collision by slowing the time scaling all miss fundamental constraints. Quoting $v\ell + v^2/(2a) + \delta$ without declaring its latency and braking assumptions, or calling finite-sample clearance a continuous proof, likewise overstates the evidence.

## Limits of this lesson

The scalar trajectory and one-dimensional stop are simplified paper models. They do not cover complete multi-joint constraints, hardware validation, or standards compliance. Numeric and choice items assess selected calculations, not motion-planner code or a safety system. The [Modern Robotics trajectory supplement](https://modernrobotics.northwestern.edu/nu-gm-book-resource/9-1-and-9-2-point-to-point-trajectories-part-1-of-2/) is link-only. Original instruction and parameters are CC BY 4.0; no figure or trajectory example was copied. Qualified review and workload evidence remain absent.
