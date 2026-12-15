# PID Control Architectures, Derivative Filtering, and Integrator Anti-Windup

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. Parallel and Series PID Laws and Tuning Heuristics

A classical proportional-integral-derivative (PID) controller combines present tracking error, accumulated integral error, and error rate of change. In **parallel (non-interacting)** form:

$$G_{\text{PID}}(s) = K_P + \frac{K_I}{s} + K_D s = K_P\left(1 + \frac{1}{T_i s} + T_d s\right),$$

where $T_i = K_P / K_I$ is the integral reset time and $T_d = K_D / K_P$ is the derivative time constant. In **series (interacting)** form, $G_{\text{series}}(s) = K_c\left(1 + \frac{1}{\tau_i s}\right)(\tau_d s + 1)$ expands to parallel coefficients $K_P = K_c(1 + \tau_d/\tau_i)$, $K_I = K_c/\tau_i$, and $K_D = K_c \tau_d$ (assuming $\tau_i \ge 4\tau_d$ for real zeros).

Ziegler and Nichols proposed two classical empirical baselines:
1. **Ultimate-gain (closed-loop) rule:** Increase pure proportional gain until sustained oscillation occurs at ultimate gain $K_u$ and ultimate period $T_u$. The standard ZN PID setting sets $K_P = 0.60 K_u$, $T_i = 0.50 T_u$, and $T_d = 0.125 T_u$ (yielding a fairly underdamped quarter-decay response with ~25–30% overshoot, often tightened via Tyreus-Luyben or pole-placement retuning).
2. **Process-reaction-curve (open-loop FOPDT) rule:** For $G_p(s) \approx \frac{K_{\text{dc}} e^{-Ls}}{\tau s + 1}$, ZN PID uses $K_P = \frac{1.2\,\tau}{K_{\text{dc}} L}$, $T_i = 2L$, and $T_d = 0.5 L$.

## 2. Derivative Kick, Low-Pass Derivative Filtering, and Setpoint Weighting

Ideal differentiation $K_D s$ is **improper** (infinite gain at high frequency), amplifying high-frequency sensor noise and producing an impulsive actuator spike (**derivative kick**) on discontinuous setpoint steps. Practical loops make the derivative band-limited with roll-off factor $N$ (typically $5 \le N \le 20$):

$$D_{\text{filt}}(s) = \frac{K_D s}{1 + \frac{T_d}{N}s} = \frac{K_P N s}{s + N/T_d},$$

limiting high-frequency derivative gain to $K_P N$. Furthermore, applying derivative (and optionally weighted proportional) action only to the measured output $-y(t)$ rather than $r(t) - y(t)$ forms a two-degree-of-freedom PID law:

$$U(s) = K_P\left[(b\,R(s) - Y(s)) + \frac{1}{T_i s}(R(s) - Y(s)) - \frac{T_d s}{1 + (T_d/N)s}\,Y(s)\right],$$

completely eliminating derivative kick on step commands while preserving full disturbance rejection and loop stability!

## 3. Actuator Saturation and Integrator Anti-Windup

Physical actuators have hard amplitude bounds $u_{\text{sat}} = \text{sat}(v, u_{\min}, u_{\max})$. When a large setpoint change saturates the actuator, the plant no longer responds to further controller increases, yet the error $e(t)$ stays large and positive—causing the pure integrator state $x_I$ to **wind up** to an arbitrarily large value. After $y(t)$ reaches the setpoint, the bloated integrator takes a long time to unwind, causing severe overshoot and sluggish recovery.

Two standard remedies prevent integrator windup:
- **Conditional integration (clamping):** Freeze the integrator ($\dot{x}_I = 0$) whenever the actuator is saturated AND $e(t)$ has the same sign pushing deeper into saturation.
- **Back-calculation tracking:** Feed the saturation residual $u_{\text{sat}} - v$ back to the integrator input with tracking gain $1/T_t$ (typically $T_t \approx \sqrt{T_i T_d}$ or $T_i$):

$$\dot{x}_I = K_I e(t) + \frac{1}{T_t}\bigl(u_{\text{sat}}(t) - v(t)\bigr),$$

so whenever $v > u_{\max}$, negative feedback $u_{\text{sat}} - v < 0$ drives $\dot{x}_I$ rapidly back toward the linear boundary.

## 4. Worked Example: Synthetic PID Filtering and Back-Calculation Balance

Consider a synthetic thermal loop where a PID controller has $K_P = 4.0$, $K_I = 8.0\text{ s}^{-1}$ ($T_i = 0.50\text{ s}$), $K_D = 0.50\text{ s}$ ($T_d = 0.125\text{ s}$), and derivative filter coefficient $N = 10$.
- The derivative pole sits at $p_f = N/T_d = 10/0.125 = 80.0\text{ rad/s}$, capping high-frequency derivative gain at $K_P N = 40.0$ instead of $\infty$ (total high-frequency proportional + derivative gain $= 4.0 + 40.0 = 44.0$).
- On a unit setpoint step with $b = 1$ and $u_{\max} = 5.0$, suppose $v = 12.0$ while $u_{\text{sat}} = 5.0$ and $e = 0.60$. Without anti-windup, $\dot{x}_I = 8.0(0.60) = +4.80\text{ s}^{-1}$ keeps charging upward. With back-calculation gain $1/T_t = 1/\sqrt{0.50 \times 0.125} = 4.0\text{ s}^{-1}$, $\dot{x}_I = 4.80 + 4.0(5.0 - 12.0) = -23.2\text{ s}^{-1}$, immediately draining excess integral state until unsaturated operation resumes!

## 5. Model Assumptions and Scope Boundaries

Ziegler-Nichols heuristics assume stable, monotone or gently oscillatory plants without dominant structural resonances; back-calculation assumes smooth actuator clamping without hard rate limits or stiction. All tuning numbers are synthetic examples carrying no operational safety or clinical dosing guidance.
