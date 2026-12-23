# Motor envelope, backlash and sampled feedback

**Status:** original formative instruction with substantial AI assistance. Motor constants, limits and gains are synthetic. This lesson combines the preserved gearbox budget with speed-dependent actuation and a deliberately simple control model. No gain or threshold below is a recommendation for a real robot.

## Learning objectives

1. Calculate a conditional motor current/torque envelope and transmission output.
2. Distinguish reflected inertia, backlash and encoder quantization in a joint budget.
3. Relate an ideal PD response to saturation and sampled sensing limits.

## A torque rating needs operating conditions

In steady electrical operation (neglecting winding inductance $L\,dI/dt$), a permanent-magnet DC motor satisfies the armature voltage loop and electromagnetic torque relation

$$
\begin{aligned}
V &= R I + k_e \omega, \qquad \tau_{\mathrm{motor}} = k_t I, \\
I_{\mathrm{avail}}(\omega) &= \min\!\left(I_{\max},\; \frac{V_{\max} - k_e\omega}{R}\right), \qquad
\tau_{\mathrm{avail}}(\omega) = k_t I_{\mathrm{avail}}(\omega) \qquad (0 \le \omega \le V_{\max}/k_e).
\end{aligned}
$$

As angular speed $\omega$ rises, the back-emf $k_e\omega$ consumes more of the bus voltage $V_{\max}$, shrinking the available voltage headroom $(V_{\max} - k_e\omega)$ across winding resistance $R$. Below the corner speed $\omega_{\mathrm{corner}} = (V_{\max} - R I_{\max})/k_e$, the drive current limit $I_{\max}$ caps torque; above $\omega_{\mathrm{corner}}$, the bus voltage limit caps torque. Use consistent SI units ($k_e$ in $\mathrm{V\cdot s/rad}$ and $k_t$ in $\mathrm{N\cdot m/A}$ are numerically equal in an ideal lossless energy converter) and state whether a rating is continuous, peak, or algebraic. Real inductance, drive PWM behavior, and winding heating add dynamics omitted here.

Consider a constructed motor with $V_{\max} = 12\,\mathrm{V}$, $R = 2\,\Omega$, $k_e = 0.1\,\mathrm{V\cdot s/rad}$, $k_t = 0.1\,\mathrm{N\cdot m/A}$, and drive current cap $I_{\max} = 2\,\mathrm{A}$ (corner speed $\omega_{\mathrm{corner}} = (12 - 4)/0.1 = 80\,\mathrm{rad/s}$):

$$
\begin{aligned}
\omega = 100\,\mathrm{rad/s}: &\quad
I_V = \frac{12 - (0.1)(100)}{2} = 1.0\,\mathrm{A} \le 2\,\mathrm{A}
\implies \tau_{\mathrm{motor}} = (0.1)(1.0) = 0.10\,\mathrm{N\cdot m}, \\
\omega = 20\,\mathrm{rad/s}: &\quad
I_V = \frac{12 - (0.1)(20)}{2} = 5.0\,\mathrm{A} > 2\,\mathrm{A}
\implies I = 2.0\,\mathrm{A},\quad \tau_{\mathrm{motor}} = (0.1)(2.0) = 0.20\,\mathrm{N\cdot m}, \\
\omega = 0\,\mathrm{rad/s}: &\quad
I_{\mathrm{stall},V} = \frac{12}{2} = 6.0\,\mathrm{A} > 2\,\mathrm{A}
\implies I_{\mathrm{permitted}} = 2.0\,\mathrm{A}.
\end{aligned}
$$

This envelope applies strictly to the positive-motoring quadrant ($\omega \ge 0$, $\tau \ge 0$). It does not model regenerative braking, negative speeds, or a thermal duty cycle. A quoted maximum supply voltage never overrides a lower drive current or thermal limit.

## Gearing changes torque, speed and inertia

With speed reduction $N = \omega_{\mathrm{motor}}/\omega_{\mathrm{out}} > 1$ and forward motoring efficiency $\eta$, the output operating point and reflected motor inertia are

$$
\begin{aligned}
\omega_{\mathrm{out}} &= \frac{\omega_{\mathrm{motor}}}{N}, \qquad
\tau_{\mathrm{out}} = \eta N \tau_{\mathrm{motor}}, \\
K_{\mathrm{rotor}} &= \frac{1}{2}J_m \omega_{\mathrm{motor}}^2 = \frac{1}{2}\!\left(N^2 J_m\right)\omega_{\mathrm{out}}^2 \implies J_{\mathrm{refl}} = N^2 J_m.
\end{aligned}
$$

For $N = 50$, $\eta = 0.8$, and rotor inertia $J_m = 0.0001\,\mathrm{kg\cdot m^2}$:

$$
\begin{aligned}
\text{At } \omega_{\mathrm{motor}} = 20\,\mathrm{rad/s}: &\quad
\tau_{\mathrm{out}} = (0.8)(50)(0.20) = 8.0\,\mathrm{N\cdot m}, \qquad
\omega_{\mathrm{out}} = \frac{20}{50} = 0.4\,\mathrm{rad/s}, \\
\text{Reflected inertia:} &\quad
J_{\mathrm{refl}} = (50)^2(0.0001\,\mathrm{kg\cdot m^2}) = 0.25\,\mathrm{kg\cdot m^2}.
\end{aligned}
$$

Torque and speed must come from the same operating point; pairing high-speed $\omega_{\mathrm{out}}$ from one point with low-speed $\tau_{\mathrm{out}}$ from another invents impossible power. Reflected inertia $J_{\mathrm{refl}} = 0.25\,\mathrm{kg\cdot m^2}$ enters acceleration torque and stored kinetic energy directly; the motoring efficiency $\eta$ in $\tau_{\mathrm{out}} = \eta N \tau_{\mathrm{motor}}$ is not a blanket rule to scale every inertial term by $\eta$.

The same reduction that refines nominal motor-side encoder quantization can mask output backlash. Encoder count spacing is quantization; a discrepancy between motor-equivalent position and measured output position after a direction reversal points toward backlash, compliance, or another transmission effect, which an independent output-side sensor helps separate.

## Feedback describes a model and its limits

For an ideal single joint with effective inertia $M$, viscous damping $b$, and zero uncompensated gravity ($M\ddot{q} + b\dot{q} = \tau$), applying proportional-derivative (PD) feedback toward a constant reference $q_{\mathrm{ref}}$ with error $e = q_{\mathrm{ref}} - q$ yields a linear second-order error ODE:

$$
\begin{aligned}
\tau &= K_p(q_{\mathrm{ref}} - q) - K_d\dot{q} = K_p e + K_d\dot{e}, \\
M\ddot{e} + (b + K_d)\dot{e} + K_p e &= 0, \\
\omega_n &= \sqrt{\frac{K_p}{M}}, \qquad
\zeta = \frac{b + K_d}{2\sqrt{M K_p}}.
\end{aligned}
$$

With synthetic values $M = 0.02\,\mathrm{kg\cdot m^2}$, $b = 0.01\,\mathrm{N\cdot m\cdot s/rad}$, $K_p = 2\,\mathrm{N\cdot m/rad}$, and $K_d = 0.39\,\mathrm{N\cdot m\cdot s/rad}$:

$$
\begin{aligned}
\omega_n &= \sqrt{\frac{2}{0.02}} = \sqrt{100} = 10\,\mathrm{rad/s}, \\
\zeta &= \frac{0.01 + 0.39}{2\sqrt{(0.02)(2)}} = \frac{0.40}{2(0.20)} = 1.0 \quad (\text{critically damped}).
\end{aligned}
$$

From an initial error $e(0)$ with $\dot{e}(0) = 0$, this continuous-time critically damped model settles monotonically without overshoot: $e(t) = e(0)(1 + \omega_n t)e^{-\omega_n t}$. A sampled, delayed, or saturated implementation need not preserve that ideal response.

High gains can easily demand torque beyond the actuator envelope. At $e = 0.5\,\mathrm{rad}$ and $\dot{q} = 0$ with an actuator cap $\tau_{\mathrm{cap}} = 0.3\,\mathrm{N\cdot m}$:

$$
\tau_{\mathrm{cmd}} = K_p e = (2\,\mathrm{N\cdot m/rad})(0.5\,\mathrm{rad}) = 1.0\,\mathrm{N\cdot m} > 0.3\,\mathrm{N\cdot m}
\implies \tau_{\mathrm{deliv}} = \operatorname{sat}(\tau_{\mathrm{cmd}},\, 0.3) = 0.3\,\mathrm{N\cdot m}.
$$

Once clipped, the linear error equation no longer governs the closed loop. Adding an integral term requires an explicit anti-windup policy rather than assuming integrator buildup compensates for missing actuator authority.

## Differencing position can amplify measurement changes

Finite-difference velocity estimation from quantized samples $q_k$ separated by interval $\Delta t$ amplifies discretization error inversely with $\Delta t$:

$$
\hat{\omega}_k = \frac{q_k - q_{k-1}}{\Delta t}, \qquad
|\delta\hat{\omega}_k| \le \frac{\Delta q_{\mathrm{enc}}}{\Delta t}.
$$

A single encoder count step across a short $\Delta t$ produces a large velocity spike. Low-pass filtering smooths noise at the cost of phase lag, altering effective derivative damping; missing or jittered timestamps corrupt the rate estimate even when encoder counts are exact.

Record measured position, commanded position, delivered-current information, and timestamps separately. Commanded torque is not delivered torque; motor current supports a torque estimate only through validated motor constants and drive behavior, while gear losses intervene before the output shaft.

## Worked example

Compare the two motor operating points through the $50:1$, $\eta = 0.8$ gearbox explicitly:

$$
\begin{aligned}
\text{Point A } (\omega_{\mathrm{motor}} = 100\,\mathrm{rad/s}): &\quad
\tau_{\mathrm{out}} = (0.8)(50)(0.10) = 4.0\,\mathrm{N\cdot m}, \quad
\omega_{\mathrm{out}} = \frac{100}{50} = 2.0\,\mathrm{rad/s}, \quad
P_{\mathrm{out}} = 8.0\,\mathrm{W}, \\
\text{Point B } (\omega_{\mathrm{motor}} = 20\,\mathrm{rad/s}): &\quad
\tau_{\mathrm{out}} = (0.8)(50)(0.20) = 8.0\,\mathrm{N\cdot m}, \quad
\omega_{\mathrm{out}} = \frac{20}{50} = 0.4\,\mathrm{rad/s}, \quad
P_{\mathrm{out}} = 3.2\,\mathrm{W}.
\end{aligned}
$$

Mixing torque from Point B with speed from Point A would falsely claim $(8.0\,\mathrm{N\cdot m})(2.0\,\mathrm{rad/s}) = 16.0\,\mathrm{W}$, exceeding the motor's envelope at every speed.

Separately, a synthetic output backlash of $\theta_{\mathrm{backlash}} = 0.1^\circ$ at tool radius $r = 0.30\,\mathrm{m}$ translates to

$$
\Delta s_{\mathrm{backlash}} = r\,\theta_{\mathrm{backlash}} = (0.30\,\mathrm{m})\!\left(0.1^\circ \times \frac{\pi}{180^\circ}\right) \approx 0.523599\,\mathrm{mm}.
$$

During a direction reversal, a motor-side encoder reports fine counts while the output shaft pauses across the gear deadband. Motor-side resolution therefore remains a quantization budget, not a tool accuracy guarantee.

## Common mistakes

Combining torque and speed from different operating points, extending a positive-motoring envelope into regeneration without a drive model, omitting $N^2 J_m$ reflected inertia, and treating commanded current as measured output torque all mislead. Using continuous-time unsaturated PD poles as proof of stability after adding sampling, delay, or torque clipping is another frequent error.

## Limits of this lesson

The construction omits winding inductance, temperature, gear compliance, and validated drive limits. It supplies no real tuning procedure or machine safety claim. The [Modern Robotics torque-control supplement](https://modernrobotics.northwestern.edu/nu-gm-book-resource/11-4-motion-control-with-torque-or-force-inputs-part-1-of-3/) is link-only context. All examples and calculations are original CC BY 4.0 content with substantial AI assistance. No diagram or code was imported; qualified review remains absent.
