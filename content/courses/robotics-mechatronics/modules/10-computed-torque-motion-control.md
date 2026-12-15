# Model-Based Motion Control: PD+Gravity and Computed-Torque Feedback Linearization

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Gravity Sag under Pure PD Setpoint Control

Controlling the nonlinear manipulator $M(q)\ddot{q} + C(q,\dot{q})\dot{q} + g(q) = \tau$ toward a fixed desired angle $q_d$ with a simple proportional-derivative law $\tau = K_p e - K_v \dot{q}$ ($e = q_d - q$, $K_p, K_v \succ 0$) leaves a permanent steady-state droop at rest ($\dot{q} = \ddot{q} = 0$):

$$K_p e_{\text{ss}} = g(q_{\text{eq}}) \quad \Longrightarrow \quad e_{\text{ss}} = K_p^{-1} g(q_{\text{eq}}).$$

Adding an integral term (PID) removes static droop only at the cost of reduced phase margin and integrator windup during actuator saturation or rigid contact. Instead, **PD + feedforward gravity compensation** $\tau = K_p e - K_v \dot{q} + g(q)$ cancels static gravity loads directly. Using the Lyapunov candidate $V(e, \dot{q}) = \frac{1}{2}\dot{q}^T M(q)\dot{q} + \frac{1}{2} e^T K_p e$ together with Christoffel skew-symmetry ($\dot{q}^T(\dot{M}-2C)\dot{q} = 0$) yields $\dot{V} = -\dot{q}^T K_v \dot{q} \le 0$; by LaSalle's invariance principle, $q(t) \to q_d$ globally asymptotically for any symmetric positive-definite $(K_p, K_v)$ without needing $M(q)$.

## 2. Computed-Torque Control (Inverse Dynamics Feedback Linearization)

During high-speed trajectory tracking ($q_d(t), \dot{q}_d(t), \ddot{q}_d(t)$), configuration-varying inertia $M(q)$ and Coriolis coupling $C(q,\dot{q})\dot{q}$ degrade fixed-gain PD bandwidth. **Computed-torque control** partitions control into a nonlinear model-based inner loop and a linear outer error loop using $e = q_d - q$:

$$\tau = \hat{M}(q)\left(\ddot{q}_d + K_v \dot{e} + K_p e\right) + \hat{C}(q, \dot{q})\dot{q} + \hat{g}(q).$$

When the plant model is exact ($\hat{M} = M$, $\hat{C} = C$, $\hat{g} = g$) and $M(q)$ is invertible, substituting $\tau$ into the manipulator equation cancels all nonlinear coupling, leaving decoupled linear second-order error dynamics for every joint:

$$\ddot{e} + K_v \dot{e} + K_p e = 0.$$

Selecting diagonal gains $K_p = \omega_n^2 I$ and $K_v = 2\zeta\omega_n I$ assigns identical closed-loop natural frequency $\omega_n$ and damping ratio $\zeta$ across the entire workspace regardless of arm extension. Notice the critical role of feedforward $\hat{M}(q)\ddot{q}_d$: without it, position tracking error $e$ would have to grow proportionally to supply inertial acceleration torque.

## 3. Model-Mismatch Sensitivity

If estimated inertia $\hat{M}(q)$ deviates significantly from true $M(q)$ (for example, carrying an uncalibrated payload), exact cancellation fails: $\ddot{e} + M^{-1}\hat{M}(K_v\dot{e} + K_p e) = M^{-1}\Delta\tau$, reintroducing configuration-dependent bandwidth shifts and potential high-gain instability.

## 4. Worked Example: PD Gravity Droop and Computed-Torque Gains

1. **PD gravity droop:** A single link with $K_p = 150\text{ N}\cdot\text{m/rad}$ holding $g(q_{\text{eq}}) = 12.0\text{ N}\cdot\text{m}$ without gravity feedforward exhibits static sag $|e_{\text{ss}}| = 12.0 / 150 = 0.0800\text{ rad}$ ($4.58^\circ$).
2. **Computed-torque gains and command:** To enforce $\omega_n = 15.0\text{ rad/s}$ and $\zeta = 1.0$, choose $K_p = 15.0^2 = 225\text{ s}^{-2}$ and $K_v = 2(1.0)(15.0) = 30.0\text{ s}^{-1}$. On a 1-DOF link ($M = 0.50\text{ kg}\cdot\text{m}^2$, $h = 0.80\text{ N}\cdot\text{m}$, $g = 6.00\text{ N}\cdot\text{m}$) with $\ddot{q}_d = 4.00\text{ rad/s}^2$, $e = 0.020\text{ rad}$, and $\dot{e} = -0.100\text{ rad/s}$:
   $$\tau = 0.50\bigl(4.00 + 30.0(-0.100) + 225(0.020)\bigr) + 0.80 + 6.00 = 0.50(5.50) + 6.80 = 9.55\text{ N}\cdot\text{m}.$$

## 5. Model Boundaries

Computed-torque guarantees assume full-state position/velocity availability, unbounded actuator voltage, and exact inverse dynamics. Actuator saturation, unmodeled joint compliance, and functional safety interlocks lie outside ideal feedback linearization.
