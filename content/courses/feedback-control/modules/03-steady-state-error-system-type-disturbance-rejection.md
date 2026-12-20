# Feedback Architecture, System Type, Steady-State Error Constants, and Disturbance Rejection

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. Unity vs. Non-Unity Feedback Error Formulation

In a single-input, single-output (SISO) negative unity-feedback loop with compensator $G_c(s)$, plant $G_p(s)$, and open-loop transfer function $L(s) = G_c(s)G_p(s)$, the tracking error $E(s) = R(s) - Y(s)$ satisfies:

$$E(s) = \frac{1}{1 + L(s)}\,R(s) = S(s)\,R(s),$$

where $S(s) = \frac{1}{1 + L(s)}$ is the **sensitivity function** and $T(s) = \frac{L(s)}{1 + L(s)}$ is the **complementary sensitivity function**, linked algebraically by $S(s) + T(s) = 1$.

When the feedback sensor has transfer function $H(s) \neq 1$, distinguish carefully between the *actuating signal* $E_a(s) = R(s) - H(s)Y(s)$ and the *true physical tracking error* $E(s) = R(s) - Y(s)$:

$$E(s) = R(s)\!\left(1 - \frac{G_c(s)G_p(s)}{1 + G_c(s)G_p(s)H(s)}\right) = R(s)\frac{1 + G_c(s)G_p(s)\bigl(H(s) - 1\bigr)}{1 + G_c(s)G_p(s)H(s)}.$$

Even if $G_c(s)G_p(s)$ contains an integrator ($|G_c G_p(0)| \to \infty$), a non-unity DC sensor gain $H(0) \neq 1$ forces $y(\infty) = r_0 / H(0)$ rather than $r_0$, leaving permanent steady-state offset $r_0(1 - 1/H(0))$ unless the reference is pre-scaled by $H(0)$.

## 2. First-Principles Derivation: Final Value Theorem Rigor, Internal Model Constants, and $S(s)$ vs. $T(s)$

### 2.1 Rigorous Proof and Pole-Location Prerequisite of the Final Value Theorem

Starting from the unilateral Laplace transform of the derivative $\dot{e}(t)$:

$$\int_0^\infty \dot{e}(t)\,e^{-st}\,dt = s E(s) - e(0^-).$$

Taking the limit $s \to 0^+$ requires justifying the interchange of $\lim_{s\to 0^+}$ with the improper integral $\int_0^\infty (\cdot)\,dt$. By the Dominated Convergence / Abelian theorem, that interchange is valid if $\lim_{t\to\infty} e(t)$ exists and is finite—which for a rational Laplace transform $E(s)$ holds **if and only if every pole of $s E(s)$ lies strictly in the open left half-plane ($\mathrm{Re}(p_i) < 0$)** (equivalently, $E(s)$ has at most a single simple pole at $s = 0$ and no other poles in the closed RHP $\mathrm{Re}(s) \ge 0$). Under that strict prerequisite:

$$\lim_{s\to 0^+} \bigl(s E(s) - e(0^-)\bigr) = \int_0^\infty \dot{e}(t)\,dt = \lim_{t\to\infty} e(t) - e(0^-) \implies e_{ss} = \lim_{t\to\infty} e(t) = \lim_{s\to 0} s E(s).$$

Why is checking closed-loop stability *before* applying FVT mandatory? Consider two fatal counterexamples:
- **Unstable pole ($p = +1$):** $e(t) = e^{+t}$ has $E(s) = \frac{1}{s - 1}$, so blindly computing $\lim_{s\to 0} s E(s) = 0$ predicts zero steady-state error even though $e(t) \to +\infty$!
- **Imaginary-axis poles ($p = \pm j\omega_0$):** $e(t) = \sin(\omega_0 t)$ has $E(s) = \frac{\omega_0}{s^2 + \omega_0^2}$, giving $\lim_{s\to 0} s E(s) = 0$ even though $e(t)$ oscillates perpetually between $-1$ and $+1$ and never converges.

Thus, the Routh–Hurwitz or Nyquist stability check is an indispensable logical precondition for every FVT calculation.

### 2.2 Derivation of System Type and Static Error Constants via the Internal Model Principle

Factor an open-loop transfer function $L(s)$ in Bode low-frequency form to isolate its $N \ge 0$ pure integrators (poles at the origin):

$$L(s) = \frac{K_{\text{dc}}}{s^N}\,\frac{\prod_{j=1}^m (1 + s/z_j)}{\prod_{i=1}^{n-N} (1 + s/p_i)}, \qquad \text{with } z_j, p_i \neq 0.$$

The integer $N$ is the **system type**. Near $s = 0$, $L(s) = K_{\text{dc}} s^{-N}\bigl(1 + \mathcal{O}(s)\bigr)$. For a canonical $k$-th degree polynomial reference $r(t) = \frac{t^k}{k!} u(t)$ ($k = 0$ step, $k = 1$ ramp, $k = 2$ parabola), $R(s) = \frac{1}{s^{k+1}}$, so assuming closed-loop stability:

$$e_{ss}^{(k)} = \lim_{s\to 0} \frac{s \cdot s^{-(k+1)}}{1 + L(s)} = \lim_{s\to 0} \frac{1}{s^k + s^k L(s)} = \lim_{s\to 0} \frac{1}{s^k + K_{\text{dc}} s^{k-N}}.$$

Inspecting the exponent $k - N$ immediately proves the entire error-constant taxonomy:
- **$N > k$ (more integrators than reference degree):** $s^{k-N} \to \infty$ as $s \to 0$, so $e_{ss}^{(k)} = 0$ (asymptotically exact tracking).
- **$N = k$ (matched type):** $K_0 = K_p = \lim_{s\to 0} L(s)$, $K_1 = K_v = \lim_{s\to 0} s L(s)$, and $K_2 = K_a = \lim_{s\to 0} s^2 L(s)$ take finite value $K_{\text{dc}}$, yielding $e_{ss,\text{step}} = \frac{1}{1 + K_p}$, $e_{ss,\text{ramp}} = \frac{1}{K_v}$, and $e_{ss,\text{parabola}} = \frac{1}{K_a}$.
- **$N < k$ (insufficient type):** Both $s^k$ and $s^k L(s)$ vanish as $s \to 0$, so $e_{ss}^{(k)} = \infty$ (unbounded tracking lag).

This generalizes to the **Internal Model Principle** (Francis & Wonham): if an exogenous reference or disturbance has unstable/marginal generating denominator $\Phi_w(s)$ (e.g., $s$ for a step, $s^2$ for a ramp, $s^2 + \omega_0^2$ for a sinusoid at $\omega_0$), then $E(s) = S(s)W(s) = \frac{D_L(s)}{D_L(s) + N_L(s)}\frac{N_w(s)}{\Phi_w(s)}$ eliminates all $\Phi_w(s)$ modes from $e(t)$ as $t \to \infty$ if and only if $\Phi_w(s)$ divides the open-loop denominator $D_L(s)$ without unstable cancellation.

### 2.3 Sensitivity $S(s)$, Complementary Sensitivity $T(s)$, and Upstream vs. Downstream Disturbance Rejection

Consider a complete unity-feedback loop exposed to reference $R(s)$, input load disturbance $D_u(s)$ entering *between* $G_c(s)$ and $G_p(s)$, output disturbance $D_y(s)$, and sensor noise $N_s(s)$ added at the feedback measurement:

$$Y(s) = T(s)R(s) + S(s)G_p(s)D_u(s) + S(s)D_y(s) - T(s)N_s(s),$$

where $S(s) = \frac{1}{1 + G_c(s)G_p(s)}$ and $T(s) = \frac{G_c(s)G_p(s)}{1 + G_c(s)G_p(s)}$. Differentiating $T$ logarithmically with respect to plant $G_p$ and sensor $H$ (for general $T = \frac{G_c G_p}{1 + G_c G_p H}$) yields the exact **Bode sensitivity functions**:

$$S_{G_p}^T(s) = \frac{\partial T / T}{\partial G_p / G_p} = \frac{G_p}{T}\frac{G_c(1 + G_c G_p H) - G_c G_p (G_c H)}{(1 + G_c G_p H)^2} = \frac{1}{1 + G_c(s)G_p(s)H(s)} = S(s),$$

$$S_H^T(s) = \frac{\partial T / T}{\partial H / H} = -\frac{G_c(s)G_p(s)H(s)}{1 + G_c(s)G_p(s)H(s)} = -T(s).$$

Two vital architectural consequences follow immediately:
1. **Plant vs. sensor asymmetry:** Making $|L(j\omega)| \gg 1$ drives $|S(j\omega)| \to 0$, suppressing plant gain drift and output disturbances $D_y$, yet simultaneously drives $|T(j\omega)| \to 1$, passing sensor noise $N_s$ and sensor calibration errors $\Delta H / H$ straight through to $Y(s)$ unattenuated!
2. **Upstream integrator requirement for load disturbances:** For a constant step load disturbance $D_u(s) = d_0 / s$ entering at the plant input, assuming closed-loop stability:
   $$y_{d,ss} = \lim_{s\to 0} s\cdot\frac{G_p(s)}{1 + G_c(s)G_p(s)H(s)}\frac{d_0}{s} = \lim_{s\to 0} \frac{d_0}{G_p(s)^{-1} + G_c(s)H(s)}.$$
   If the plant itself contains an integrator ($G_p(s) \sim K_1/s$ so $G_p(s)^{-1} \to 0$) while the controller is purely proportional ($G_c(0) = K_P$), then $y_{d,ss} = \frac{d_0}{K_P H(0)} \neq 0$! Only placing an integrator **upstream** of $D_u(s)$ inside $G_c(s)$ ($|G_c(0)| \to \infty$) drives $y_{d,ss} = 0$.

## 3. Quantitative Scaling & Regime Comparison Table

| Loop Architecture / Type | Exogenous Input | Static Error Constant | Steady-State Error $e_{ss}$ | Upstream Step Load Offset $y_{d,ss}$ | Stability Penalty of Increasing Type |
| --- | --- | --- | --- | --- | --- |
| Type 0 ($N = 0$, $G_c = K_P$) | Step $r_0 / s$ | $K_p = K_P G_p(0)$ | $\frac{r_0}{1 + K_p}$ | $\frac{G_p(0) d_0}{1 + K_P G_p(0)}$ | Baseline phase margin; no origin lag |
| Type 1 (integrator in $G_p$, $G_c = K_P$) | Ramp $v_0 / s^2$ | $K_v = K_P \lim_{s\to 0} s G_p$ | Step: $0$; Ramp: $\frac{v_0}{K_v}$ | $\frac{d_0}{K_P} \neq 0$ (downstream $1/s$) | $-90^\circ$ low-frequency phase shift |
| Type 1 (integrator in $G_c$, Type-0 $G_p$) | Step & Load $d_0 / s$ | $K_v = K_I G_p(0)$ | Step: $0$; Ramp: $\frac{v_0}{K_v}$ | $0$ (upstream $1/s$ rejects $d_0$) | PI zero needed to restore crossover PM |
| Type 2 (integrator in $G_c$ and $G_p$) | Parabola $a_0 / s^3$ | $K_a = \lim_{s\to 0} s^2 L(s)$ | Step/Ramp: $0$; Parab: $\frac{a_0}{K_a}$ | $0$ (and zero to ramp load if $G_c$ has $1/s^2$) | $-180^\circ$ DC phase; conditionally stable without lead zero |
| Resonant Internal Model | Sinusoid $\omega_0$ | $|L(j\omega_0)| = \infty$ | $0$ at exact $\omega_0$ | $0$ at $\omega_0$ if upstream | Sharp phase jump across $\omega_0$; sensitive to frequency drift |

## 4. Worked Example: Synthetic Type 2 Velocity Loop with Input Disturbance

Suppose a synthetic plant $G_p(s) = \frac{6.0}{s(s + 3.0)}$ is driven by a proportional-integral controller $G_c(s) = 2.0 + \frac{4.0}{s} = \frac{2(s+2)}{s}$ in unity feedback ($H = 1$). The open-loop transfer function $L(s) = \frac{12(s+2)}{s^2(s+3)}$ contains two integrators (**Type 2** for reference tracking). Before invoking FVT, check closed-loop stability of $D_{cl}(s) = s^3 + 3s^2 + 12s + 24 = 0$: all coefficients are positive and the Routh product satisfies $3 \times 12 = 36 > 24$, confirming all closed-loop poles lie strictly in the open LHP.
- **Reference tracking:** $K_p = \infty$ ($e_{ss,\text{step}} = 0$), $K_v = \infty$ ($e_{ss,\text{ramp}} = 0$), and $K_a = \lim_{s\to 0} s^2 \frac{12(s+2)}{s^2(s+3)} = 8.00\text{ s}^{-2}$, giving unit-parabola error $e_{ss,\text{parab}} = \frac{1}{8.00} = 0.125$.
- **Load disturbance rejection:** For a step load disturbance $D_u(s) = 0.50/s$ entering at the plant input, $Y_d(s) = \frac{6/[s(s+3)]}{1 + 12(s+2)/[s^2(s+3)]}\,\frac{0.50}{s} = \frac{3s}{s^3 + 3s^2 + 12s + 24}\frac{1}{s}$. Since all poles of $s Y_d(s)$ lie strictly in the open LHP, $y_{d,ss} = \lim_{s\to 0} s Y_d(s) = 0$. Replacing $G_c(s)$ with pure proportional gain $K_P = 2.0$ leaves $y_{d,ss} = 0.50 / 2.0 = 0.250$ even though $G_p(s)$ itself is Type 1!

## 5. Model Breakdown & Physical Confounders

1. **Unchecked instability invalidating FVT:** Applying $e_{ss} = 1/(1 + K_p)$ to a loop whose gain $K_P$ exceeds its Routh stability boundary produces a finite algebraic number for an exponentially diverging physical trajectory.
2. **Sensor bias, scale drift, and quantization deadband:** Because $S_H^T = -T \approx -1$ at DC, no amount of integral gain in $G_c(s)$ can remove a static offset or gain drift in the feedback transducer $H(s)$; furthermore, finite ADC quantization resolution creates a minimum unobservable error band.
3. **Actuator saturation breaking the Internal Model Principle:** Zero steady-state load disturbance rejection requires the controller output to settle at $u_{ss} = -d_0$; whenever $|d_0|$ exceeds the actuator limit $u_{\max}$, the loop opens and steady-state error persists indefinitely.
4. **Slow disturbance drift versus pure step idealization:** Real load disturbances often drift slowly as ramps or low-frequency sinusoids rather than ideal steps; a single upstream integrator rejects steps completely but still tracks a ramp load with finite steady-state offset.

All error constants and worked models here are original synthetic teaching exercises carrying no hardware commissioning, PLC safety certification, or clinical therapeutic dosing claims.
