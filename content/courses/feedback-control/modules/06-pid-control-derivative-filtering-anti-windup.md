# PID Control Architectures, Derivative Filtering, and Integrator Anti-Windup

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. Parallel and Series PID Parameterizations

A classical proportional–integral–derivative (PID) controller fuses present tracking error $e(t) = r(t) - y(t)$, accumulated integral error, and error rate of change. In **parallel (non-interacting)** form:

$$G_{\text{PID}}(s) = K_P + \frac{K_I}{s} + K_D s = K_P\!\left(1 + \frac{1}{T_i s} + T_d s\right),$$

where $T_i = K_P / K_I$ is the integral reset time and $T_d = K_D / K_P$ is the derivative time constant. In **series (interacting)** form, $G_{\text{series}}(s) = K_c\!\left(1 + \frac{1}{\tau_i s}\right)(\tau_d s + 1)$ expands directly to parallel gains:

$$K_P = K_c\!\left(1 + \frac{\tau_d}{\tau_i}\right), \qquad K_I = \frac{K_c}{\tau_i}, \qquad K_D = K_c \tau_d.$$

Conversely, an arbitrary parallel PID can be factored into real-zero series form only when $T_i \ge 4 T_d$ (since $T_i T_d s^2 + T_i s + 1 = 0$ has real roots iff discriminant $T_i^2 - 4 T_i T_d \ge 0$); parallel PID with $T_i < 4 T_d$ produces a complex-conjugate zero pair useful for lightly damped oscillatory plants.

## 2. First-Principles Derivation: Derivative Filtering, Anti-Windup Stability, and ZN vs. IMC Tuning

### 2.1 Ideal vs. Band-Limited Filtered PID and Noise Amplification

Ideal differentiation $K_D s$ is **improper** ($\lim_{\omega\to\infty} |K_D j\omega| = \infty$). In a unity-feedback loop with measurement noise $N_s(s)$, the noise-to-actuator transfer function is $T_{u n}(s) = -\frac{G_c(s)}{1 + G_c(s)G_p(s)}$. Because every physical plant $G_p(s)$ is strictly proper ($|G_p(j\omega)| \to 0$ as $\omega \to \infty$), high-frequency actuator agitation obeys $|T_{un}(j\omega)| \to |G_c(j\omega)|$. Ideal PID therefore amplifies broadband sensor noise without bound, driving actuators into rapid saturation chatter, and injects an impulsive Dirac spike (**derivative kick**) on discontinuous setpoint steps.

Inserting a first-order low-pass filter pole at $p_f = N / T_d$ (typically $5 \le N \le 20$) yields the proper, physically realizable **filtered PID**:

$$G_{\text{PID,filt}}(s) = K_P\!\left(1 + \frac{1}{T_i s} + \frac{T_d s}{1 + (T_d / N)s}\right) = K_P + \frac{K_I}{s} + \frac{K_P N s}{s + N/T_d}.$$

Evaluating the asymptotic high-frequency limit $\omega \gg N/T_d$ gives:

$$\lim_{\omega \to \infty} \bigl|G_{\text{PID,filt}}(j\omega)\bigr| = K_P(1 + N),$$

capping high-frequency noise gain cleanly while preserving nearly ideal $+90^\circ$ derivative phase lead below $\omega \lesssim p_f / 3$. To eliminate setpoint derivative kick completely without degrading load disturbance rejection, apply derivative action (and optionally weighted proportional gain $0 \le b \le 1$) only to the measured output $-Y(s)$, forming the **two-degree-of-freedom (2-DOF) PID law**:

$$U(s) = K_P\!\left[\bigl(b R(s) - Y(s)\bigr) + \frac{1}{T_i s}\bigl(R(s) - Y(s)\bigr) - \frac{T_d s}{1 + (T_d/N)s}\,Y(s)\right].$$

Because $R(s)$ bypasses the derivative channel entirely, step changes in $r(t)$ trigger zero derivative kick while the feedback loop $L(s)$ seen by disturbances $D_u(s)$ remains unaltered.

### 2.2 Back-Calculation Anti-Windup ODE Stabilization Proof

Real actuators clip the commanded signal $v(t) = u_P(t) + x_I(t) + u_D(t)$ through $u_{\text{sat}}(t) = \operatorname{sat}(v, u_{\min}, u_{\max})$. During saturation ($v > u_{\max}$, so $u_{\text{sat}} = u_{\max}$ is constant), the plant decouples from $v(t)$ while $e(t) > 0$ persists, causing an unprotected integrator $\dot{x}_I = K_I e(t)$ to grow unboundedly (**integrator windup**). Once $y(t)$ finally crosses $r(t)$, $e(t)$ must stay negative for a long period just to discharge the excess $x_I$, causing massive secondary overshoot.

With **back-calculation anti-windup** (tracking time constant $T_t > 0$, classically chosen near $T_t \approx \sqrt{T_i T_d}$ for PID or $T_t \approx T_i$ for PI), the integrator ODE becomes:

$$\dot{x}_I(t) = K_I e(t) + \frac{1}{T_t}\bigl(u_{\text{sat}}(t) - v(t)\bigr).$$

To prove stabilization during upper saturation ($u_{\text{sat}} = u_{\max}$), substitute $v(t) = x_I(t) + u_{PD}(t)$ where $u_{PD} = u_P + u_D$:

$$\dot{x}_I(t) + \frac{1}{T_t} x_I(t) = K_I e(t) + \frac{1}{T_t}\bigl(u_{\max} - u_{PD}(t)\bigr).$$

Observe the structure of this first-order linear ODE! While saturated, the integrator's pole shifts from $s = 0$ (neutrally unstable open-loop integration) into the strict left half-plane at **$s = -1/T_t$**, guaranteeing bounded exponential relaxation toward the equilibrium $x_{I,\text{eq}} = u_{\max} - u_{PD} + K_I T_t e$. The moment $v(t)$ drops back below $u_{\max}$, $u_{\text{sat}} - v \equiv 0$ identically, restoring exact zero-offset integral action seamlessly without chattering! (By contrast, **conditional integration / clamping** simply sets $\dot{x}_I = 0$ whenever $v \neq u_{\text{sat}}$ and $e \cdot (v - u_{\text{sat}}) > 0$.)

### 2.3 Ziegler–Nichols vs. Internal Model Control (IMC) Tuning Derivation

Classical **Ziegler–Nichols (ZN)** tuning provides rapid empirical baselines:
1. **Closed-loop ultimate gain ($K_u, T_u$):** Increase proportional gain until sustained oscillation at ultimate gain $K_u$ and period $T_u$, then set $K_P = 0.60 K_u$, $T_i = 0.50 T_u$, $T_d = 0.125 T_u$.
2. **Open-loop FOPDT reaction curve:** For $G_p(s) \approx \frac{K_{\text{dc}} e^{-Ls}}{\tau s + 1}$, ZN sets $K_P = \frac{1.2\,\tau}{K_{\text{dc}} L}$, $T_i = 2L$, $T_d = 0.5L$.

Because ZN targets a quarter-amplitude decay ratio, it routinely yields aggressive $25\%\text{–}35\%$ overshoot and narrow sensitivity margins ($M_s \approx 2.5\text{–}3.5$). **Internal Model Control (IMC)** replaces empirical multipliers with an explicit closed-loop speed-vs-robustness knob $\lambda > 0$. Factor the plant model $\tilde{G}_p(s) = \tilde{G}_{p+}(s)\tilde{G}_{p-}(s)$ into its non-invertible delay/RHP part $\tilde{G}_{p+}(s) = e^{-Ls}$ and invertible minimum-phase part $\tilde{G}_{p-}(s) = \frac{K_{\text{dc}}}{\tau s + 1}$. Choosing the IMC filter $Q(s) = \frac{1}{\tilde{G}_{p-}(s)(\lambda s + 1)} = \frac{\tau s + 1}{K_{\text{dc}}(\lambda s + 1)}$ gives desired closed-loop tracking $T(s) = \tilde{G}_p(s)Q(s) = \frac{e^{-Ls}}{\lambda s + 1}$. Transforming $Q(s)$ into classical unity feedback $G_c(s) = \frac{Q(s)}{1 - \tilde{G}_p(s)Q(s)}$ and approximating $e^{-Ls} \approx 1 - Ls$ at low frequency yields an exact analytical **IMC-PI law**:

$$G_c(s) = \frac{\tau s + 1}{K_{\text{dc}}\bigl(\lambda s + 1 - (1 - Ls)\bigr)} = \frac{\tau s + 1}{K_{\text{dc}}(\lambda + L)s} = K_P\!\left(1 + \frac{1}{T_i s}\right), \qquad K_P = \frac{\tau}{K_{\text{dc}}(\lambda + L)}, \quad T_i = \tau.$$

Using a first-order Padé approximation $e^{-Ls} \approx \frac{1 - Ls/2}{1 + Ls/2}$ yields an IMC-PID law with $T_i = \tau + L/2$ and $T_d = \frac{\tau L}{2\tau + L}$. Tuning the single physical parameter $\lambda \ge \max(0.8L,\; 0.1\tau)$ directly dials in smooth monotonic step response and $M_s \le 1.6$ without trial-and-error oscillation!

## 3. Quantitative Scaling & Regime Comparison Table

| PID Architecture / Tuning Method | Key Parameter Scaling | High-Frequency Noise Gain | Typical Overshoot & $M_s$ | Best Operating Regime & Caveat |
| --- | --- | --- | --- | --- |
| Ideal parallel PID | $K_P, K_I, K_D$ unconstrained | $\infty$ (unbounded) | Depends on pole placement | Theoretical only; physically unrealizable |
| Filtered 2-DOF PID | $p_f = N/T_d$, $N \in [5, 20]$, $b \in [0, 1]$ | $K_P(1 + N)$ (bounded) | Zero step kick; tuned $M_s \le 1.8$ | Standard practical loop; keep $p_f \gg \omega_{gc}$ |
| Ziegler–Nichols PID | $K_P = 0.60 K_u$, $T_i = 0.50 T_u$, $T_d = 0.125 T_u$ | Moderate–high | $25\%\text{–}35\%$ OS; $M_s \approx 2.5\text{–}3.5$ | Fast load rejection; too aggressive for tight margins |
| IMC-PI (FOPDT) | $K_P = \frac{\tau}{K_{\text{dc}}(\lambda + L)}$, $T_i = \tau$ | $K_P$ (no derivative term) | Near $0\%$ OS; $M_s \approx 1.3\text{–}1.7$ | Delay-dominant loops; slow load rejection if $\tau \gg L$ |
| Back-calculation anti-windup | Pole at $s = -1/T_t$, $T_t \approx \sqrt{T_i T_d}$ | Unchanged in linear zone | Rapid linear recovery | Too small $T_t$ reacts to derivative noise spikes |

## 4. Worked Example: Synthetic PID Filtering, Back-Calculation, and IMC Comparison

Consider a synthetic thermal loop with filtered parallel PID gains $K_P = 4.0$, $K_I = 8.0\text{ s}^{-1}$ ($T_i = 0.50\text{ s}$), $K_D = 0.50\text{ s}$ ($T_d = 0.125\text{ s}$), and $N = 10$.
- **Derivative roll-off:** The filter pole lies at $p_f = N/T_d = 10/0.125 = 80.0\text{ rad/s}$, capping high-frequency derivative gain at $K_P N = 40.0$ and total HF gain at $K_P(1 + N) = 44.0$.
- **Back-calculation drain:** On a step where $u_{\max} = 5.0$, $v = 12.0$, and $e = 0.60$, an unclamped integrator charges at $\dot{x}_I = 8.0(0.60) = +4.80\text{ s}^{-1}$. Adding back-calculation with $1/T_t = 1/\sqrt{0.50 \times 0.125} = 4.0\text{ s}^{-1}$ yields $\dot{x}_I = 4.80 + 4.0(5.0 - 12.0) = -23.2\text{ s}^{-1}$, immediately draining the integral state toward the linear edge.
- **IMC-PI comparison:** For a synthetic FOPDT plant with $K_{\text{dc}} = 2.50$, $\tau = 16.0\text{ s}$, and dead time $L = 2.00\text{ s}$, choosing $\lambda = 3.00\text{ s}$ sets $K_P = \frac{16.0}{2.50(3.00 + 2.00)} = 1.280$ and $T_i = 16.0\text{ s}$—far gentler than the ZN FOPDT gain $\frac{1.2(16.0)}{2.50(2.00)} = 3.84$.

## 5. Model Breakdown & Physical Confounders

1. **Slew-rate saturation defeating amplitude anti-windup:** Amplitude back-calculation tracks $u_{\text{sat}} - v$, but if a hydraulic valve or motor drive hits a *velocity/slew limit* $|\dot{u}| \le \dot{u}_{\max}$ below $u_{\max}$, integrator windup still accumulates unless a rate-limited actuator model feeds the back-calculation residual.
2. **Quantization noise through derivative action:** Even with filter $N = 10$, coarse optical encoder quantization produces sharp staircase pulses whose filtered derivative injects high-frequency torque ripple and audible acoustic chatter.
3. **Lag-dominant vs. delay-dominant IMC pole cancellation:** Standard IMC-PI sets $T_i = \tau$ to cancel the slow plant pole; while excellent for setpoint tracking, canceling a very slow plant pole ($\tau \gg L$) leaves slow decay $e^{-t/\tau}$ in response to input load disturbances (addressed by Skogestad SIMC: $T_i = \min(\tau,\; 4(\lambda + L))$).
4. **Deadband and stiction limit cycles with integral action:** Combining an integrator with static valve friction causes classic stick-slip sawtooth oscillations because $x_I$ ramps slowly until breakaway force is exceeded, then overshoots and sticks again.

All tuning constants and thermal/servo cases here are original synthetic teaching examples providing no hardware commissioning, PLC safety certification, or clinical therapeutic dosing guidance.
