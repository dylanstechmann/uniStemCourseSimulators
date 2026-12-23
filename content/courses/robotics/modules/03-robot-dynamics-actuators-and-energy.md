# Robot dynamics, actuators, and energy

Kinematics describes where a mechanism can move; dynamics asks what torques and forces produce that motion. For a single rigid rotor turning about a fixed axis with constant moment of inertia $I$, Newton–Euler rotational dynamics reduces to

$$
\tau_{\mathrm{net}} = I\alpha = I\ddot{\theta}.
$$

This single-axis relation builds physical intuition, but a multi-joint robot arm exhibits configuration-dependent inertia $M(\mathbf{q})$, velocity-dependent Coriolis and centrifugal couplings $\mathbf{h}(\mathbf{q}, \dot{\mathbf{q}})$, gravity $\mathbf{G}(\mathbf{q})$, and friction:

$$
\boldsymbol{\tau} = M(\mathbf{q})\ddot{\mathbf{q}} + \mathbf{h}(\mathbf{q}, \dot{\mathbf{q}}) + \mathbf{G}(\mathbf{q}) + \boldsymbol{\tau}_{\mathrm{fric}}.
$$

A later lesson derives the two-joint mass matrix and energy ledger explicitly. Do not treat a single-rotor calculation as a complete actuator specification.

## Torque, work, and mechanical power

Torque is measured in newton-metres ($\mathrm{N\cdot m}$). When a net torque $\tau(\theta)$ acts through an angular displacement from $\theta_0$ to $\theta_1$, the rotational work equals the change in rotational kinetic energy:

$$
\begin{aligned}
W &= \int_{\theta_0}^{\theta_1} \tau(\theta)\,d\theta
   = \int_{t_0}^{t_1} \tau(t)\,\omega(t)\,dt, \\
W_{\mathrm{net}} &= \int_{t_0}^{t_1} I\dot{\theta}\ddot{\theta}\,dt
   = \int_{\omega_0}^{\omega_1} I\omega\,d\omega
   = \frac{1}{2}I\omega_1^2 - \frac{1}{2}I\omega_0^2 = \Delta K.
\end{aligned}
$$

For constant torque $\tau$, the work simplifies to $W = \tau\,\Delta\theta$. Instantaneous mechanical power is the rate of doing work:

$$
P(t) = \frac{dW}{dt} = \tau(t)\,\omega(t), \qquad \omega(t) = \frac{d\theta}{dt}.
$$

Because radians are dimensionless in SI, $(\mathrm{N\cdot m})(\mathrm{rad/s}) = \mathrm{J/s} = \mathrm{W}$. Torque and energy share the same base units ($\mathrm{kg\cdot m^2/s^2}$) but describe different quantities: one is a moment that changes rotation, whereas the other is transferred energy.

Consider a constructed rotor with $I = 0.02\,\mathrm{kg\cdot m^2}$, initial angular speed $\omega_0 = 2.0\,\mathrm{rad/s}$, and constant net torque $\tau = 0.10\,\mathrm{N\cdot m}$ applied for $\Delta t = 0.40\,\mathrm{s}$. Its angular kinematics and energy ledger are:

$$
\begin{aligned}
\alpha &= \frac{\tau}{I} = \frac{0.10\,\mathrm{N\cdot m}}{0.02\,\mathrm{kg\cdot m^2}} = 5.0\,\mathrm{rad/s^2}, \\
\omega_1 &= \omega_0 + \alpha\,\Delta t = 2.0 + (5.0)(0.40) = 4.0\,\mathrm{rad/s}, \\
\Delta\theta &= \omega_0\,\Delta t + \frac{1}{2}\alpha\,(\Delta t)^2 = (2.0)(0.40) + \frac{1}{2}(5.0)(0.40)^2 = 0.80 + 0.40 = 1.2\,\mathrm{rad}.
\end{aligned}
$$

Evaluating rotational kinetic energy, applied work, and instantaneous power confirms the energy balance:

$$
\begin{aligned}
K_0 &= \frac{1}{2}I\omega_0^2 = \frac{1}{2}(0.02)(2.0)^2 = 0.04\,\mathrm{J}, \qquad
K_1 = \frac{1}{2}I\omega_1^2 = \frac{1}{2}(0.02)(4.0)^2 = 0.16\,\mathrm{J}, \\
\Delta K &= K_1 - K_0 = 0.12\,\mathrm{J} = \tau\,\Delta\theta = (0.10\,\mathrm{N\cdot m})(1.2\,\mathrm{rad}) = W, \\
P_0 &= \tau\omega_0 = (0.10)(2.0) = 0.20\,\mathrm{W}, \qquad
P_1 = \tau\omega_1 = (0.10)(4.0) = 0.40\,\mathrm{W}.
\end{aligned}
$$

Power rises linearly from $0.20\,\mathrm{W}$ to $0.40\,\mathrm{W}$ during this constant-torque acceleration. This balance assumes the stated net torque is the only work contribution; friction, gravity, or an external load adds separate terms to the ledger.

## A gearbox trades speed for torque

Let a reduction gearbox have speed ratio $N = \omega_{\mathrm{motor}} / \omega_{\mathrm{out}} > 1$ and forward motoring efficiency $0 < \eta \le 1$. Under the stated sign convention, the output speed, output torque, and mechanical power satisfy

$$
\begin{aligned}
\omega_{\mathrm{out}} &= \frac{\omega_{\mathrm{motor}}}{N}, \\
\tau_{\mathrm{out}} &\approx \eta N \tau_{\mathrm{motor}}, \\
P_{\mathrm{out}} &= \tau_{\mathrm{out}}\omega_{\mathrm{out}} \approx (\eta N \tau_{\mathrm{motor}})\!\left(\frac{\omega_{\mathrm{motor}}}{N}\right) = \eta P_{\mathrm{in}}.
\end{aligned}
$$

The approximation models gear-mesh and bearing losses through a single supplied efficiency $\eta$. Because the motor rotor turns $N$ times faster than the output shaft, kinetic-energy invariance $\tfrac{1}{2}I_m\omega_{\mathrm{motor}}^2 = \tfrac{1}{2}(N^2 I_m)\omega_{\mathrm{out}}^2$ also reflects rotor inertia $I_m$ to the output shaft as

$$
I_{\mathrm{refl}} = N^2 I_m, \qquad I_{\mathrm{eff,out}} = I_{\mathrm{load}} + N^2 I_m.
$$

If a motor supplies $\tau_{\mathrm{motor}} = 0.10\,\mathrm{N\cdot m}$ at $\omega_{\mathrm{motor}} = 20\,\mathrm{rad/s}$ through a $20:1$ reduction ($N = 20$) with $\eta = 0.80$, the output state and power loss are

$$
\begin{aligned}
\tau_{\mathrm{out}} &= (0.80)(20)(0.10\,\mathrm{N\cdot m}) = 1.6\,\mathrm{N\cdot m}, \qquad
\omega_{\mathrm{out}} = \frac{20\,\mathrm{rad/s}}{20} = 1.0\,\mathrm{rad/s}, \\
P_{\mathrm{in}} &= \tau_{\mathrm{motor}}\omega_{\mathrm{motor}} = (0.10)(20) = 2.0\,\mathrm{W}, \\
P_{\mathrm{out}} &= \tau_{\mathrm{out}}\omega_{\mathrm{out}} = (1.6)(1.0) = 1.6\,\mathrm{W} = 0.80\,P_{\mathrm{in}}, \qquad
P_{\mathrm{loss}} = P_{\mathrm{in}} - P_{\mathrm{out}} = 0.40\,\mathrm{W}.
\end{aligned}
$$

The gearbox increases torque while reducing speed; it does not create power.

## Ratings and model limits

An actuator's peak torque rating, continuous thermal rating, speed range, and voltage–current envelope answer different engineering questions. A short acceleration burst must stay below the instantaneous peak limit, while sustained operation over a duty cycle of period $T$ is governed by root-mean-square torque and copper-loss heating:

$$
\max_{t \in [0, T]} |\tau(t)| \le \tau_{\mathrm{peak}}, \qquad
\tau_{\mathrm{rms}} = \sqrt{\frac{1}{T}\int_0^T \tau(t)^2\,dt} \le \tau_{\mathrm{cont}}.
$$

A short acceleration can require more torque than steady motion, while sustained torque can overheat a motor even when it remains well below a brief peak rating. A load model should declare its inertias, gravity direction, speed and acceleration profile, and any efficiency or friction assumptions. Static holding torque alone does not establish dynamic performance.

The numbers here are constructed examples for mechanics practice. They establish no motor, gearbox, biological contact, or safety limit. The later actuator lesson adds a conditional torque and sensing budget; the multijoint dynamics lesson includes configuration, coupling, and gravity explicitly.
