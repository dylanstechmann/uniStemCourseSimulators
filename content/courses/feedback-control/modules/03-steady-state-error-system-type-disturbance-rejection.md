# Feedback Architecture, System Type, Steady-State Error Constants, and Disturbance Rejection

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. Unity vs. Non-Unity Feedback Error Formulation

In a single-input, single-output (SISO) negative unity-feedback loop with compensator $G_c(s)$, plant $G_p(s)$, and open-loop transfer function $L(s) = G_c(s)G_p(s)$, the tracking error $E(s) = R(s) - Y(s)$ satisfies:

$$E(s) = \frac{1}{1 + L(s)}\,R(s) = S(s)\,R(s).$$

Provided all closed-loop poles lie strictly in the open left half-plane ($\text{Re}(s) < 0$), the Laplace Final Value Theorem (FVT) yields the steady-state tracking error:

$$e_{ss} = \lim_{t \to \infty} e(t) = \lim_{s \to 0} s\,E(s) = \lim_{s \to 0} \frac{s\,R(s)}{1 + L(s)}.$$

When the sensor path has non-unity gain $H(s) \neq 1$, the true physical error is $E(s) = R(s) - Y(s) = R(s)\left[1 - \frac{G_c(s)G_p(s)}{1 + G_c(s)G_p(s)H(s)}\right]$. Note carefully that if $H(0) \neq 1$, even a loop with an integrator ($L(0) \to \infty$) tracks $R(s)/H(0)$ rather than $R(s)$ unless the reference is pre-scaled by $H(0)$!

## 2. System Type, Static Error Constants, and the Internal Model Principle

Let $L(s) = \frac{K\prod(s+z_i)}{s^N \prod(s+p_j)}$ have $N \ge 0$ pure integrators (poles at $s = 0$). The integer $N$ defines the **system type**. For canonical polynomial references—unit step $R(s) = 1/s$, unit ramp $R(s) = 1/s^2$, and unit parabola $R(s) = 1/s^3$—three static error constants govern tracking:

$$K_p = \lim_{s \to 0} L(s), \qquad K_v = \lim_{s \to 0} s\,L(s), \qquad K_a = \lim_{s \to 0} s^2 L(s),$$

giving steady-state errors:

$$e_{ss,\text{step}} = \frac{1}{1 + K_p}, \qquad e_{ss,\text{ramp}} = \frac{1}{K_v}, \qquad e_{ss,\text{parabola}} = \frac{1}{K_a}.$$

Specifically:
- **Type 0 ($N=0$):** Finite $K_p = L(0)$, zero $K_v = K_a = 0$; tracks steps with offset $\frac{1}{1+K_p}$, fails to track ramps ($e_{ss} = \infty$).
- **Type 1 ($N=1$):** $K_p = \infty$ ($e_{ss,\text{step}} = 0$), finite $K_v$, $K_a = 0$; tracks ramps with finite lag $1/K_v$.
- **Type 2 ($N=2$):** $K_p = K_v = \infty$ ($e_{ss,\text{step}} = e_{ss,\text{ramp}} = 0$), finite $K_a$.

This structure is a direct manifestation of the **Internal Model Principle**: asymptotically zero steady-state tracking error to an exogenous reference or disturbance whose Laplace transform has poles on the imaginary axis requires placing those same unstable/marginal poles inside the forward loop $G_c(s)G_p(s)$ (for example, $1/s$ for steps, or $s/(s^2 + \omega_0^2)$ for sinusoidal rejection at $\omega_0$).

## 3. Disturbance Rejection and Parameter Sensitivity

When a load disturbance $D(s)$ enters between controller $G_c(s)$ and plant $G_p(s)$ (at the plant input), the closed-loop output due to $D(s)$ alone is:

$$Y_d(s) = \frac{G_p(s)}{1 + G_c(s)G_p(s)H(s)}\,D(s).$$

Crucially, rejecting a constant step load disturbance $D(s) = d_0/s$ requires an integrator **upstream** of the disturbance entry point—inside the controller $G_c(s)$—because $\lim_{s\to 0} s \frac{G_p(s)}{1 + G_c(s)G_p(s)H(s)} \frac{d_0}{s} = \frac{d_0}{G_c(0)H(0)}$ when $G_p(0)$ is nonzero. If the integrator resides only inside the plant $G_p(s)$ downstream of $D(s)$, the step disturbance still leaves a nonzero steady-state offset $\frac{d_0}{G_c(0)H(0)}$!

Similarly, the logarithmic sensitivity of closed-loop transfer function $T(s) = \frac{G_c G_p}{1 + G_c G_p H}$ to small plant variations $\Delta G_p$ is:

$$S_{G_p}^T(s) = \frac{\partial T / T}{\partial G_p / G_p} = \frac{1}{1 + G_c(s)G_p(s)H(s)}.$$

Large open-loop gain $|G_c G_p H| \gg 1$ shrinks sensitivity to plant drift, whereas sensor gain sensitivity $S_H^T = -\frac{G_c G_p H}{1 + G_c G_p H} \approx -1$ shows that feedback cannot attenuate errors in the feedback sensor $H(s)$ itself.

## 4. Worked Example: Synthetic Type 1 Velocity Loop with Input Disturbance

Suppose a synthetic plant $G_p(s) = \frac{6.0}{s(s + 3.0)}$ is driven by a proportional-integral controller $G_c(s) = 2.0 + \frac{4.0}{s} = \frac{2(s+2)}{s}$ in unity feedback ($H = 1$). Because $G_c(s)G_p(s) = \frac{12(s+2)}{s^2(s+3)}$ contains two poles at the origin, the open-loop system is **Type 2** for reference tracking:
- $K_p = \infty$ ($e_{ss,\text{step}} = 0$), $K_v = \infty$ ($e_{ss,\text{ramp}} = 0$), and acceleration constant $K_a = \lim_{s\to 0} s^2 \frac{12(s+2)}{s^2(s+3)} = 8.00\text{ s}^{-2}$, giving parabolic error $e_{ss,\text{parab}} = \frac{1}{8.00} = 0.125\text{ rad}$.
- For a step load disturbance $D(s) = 0.50/s$ at the plant input, $Y_d(s) = \frac{6/[s(s+3)]}{1 + 12(s+2)/[s^2(s+3)]}\,\frac{0.50}{s} = \frac{3s}{s^3 + 3s^2 + 12s + 24}\,\frac{1}{s}$ (checking FVT after verifying stability: Routh $3\times 12 = 36 > 24$, stable!), so $y_{d,ss} = \lim_{s\to 0} s Y_d(s) = 0$. Replacing $G_c(s)$ with pure proportional gain $K_P = 2.0$ would leave $y_{d,ss} = 0.50 / 2.0 = 0.250\text{ rad}$ even though $G_p(s)$ itself is Type 1!

## 5. Model Assumptions and Scope Boundaries

Application of the Final Value Theorem is strictly invalid if any closed-loop pole lies in the closed right half-plane ($\text{Re}(s) \ge 0$), where the true time-domain error diverges or oscillates indefinitely. All error constants assume linear unsaturated actuators and exact synthetic plant parameters.
