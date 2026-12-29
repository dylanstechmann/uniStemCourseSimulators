# Cumulative Quantitative Synthesis: End-to-End Classical and State-Space Loop Audits

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. Chaining Time, Frequency, State-Space, and Discrete Audits

Real control engineering requires verifying that time-domain transient specs, steady-state error budgets, algebraic stability bounds, Bode/Nyquist margins, sensitivity peaks, and discrete implementation constraints all hold simultaneously on a single plant—and understanding which knobs help one specification while stressing another. Consider a standard synthetic chain:

1. **Continuous plant & closed-loop poles:** From $G_p(s)$ and $G_c(s)$, verify Routh-Hurwitz polynomial positivity (no unstable cancellations!) and extract dominant $(\omega_n, \zeta)$, percent overshoot $\%\text{OS}$, and $2\%$ settling time $T_s = 4/(\zeta\omega_n)$.
2. **Steady-state accuracy:** Evaluate system type $N$ and static error constants ($K_p, K_v, K_a$) for tracking and upstream disturbance rejection.
3. **Frequency & delay robustness:** Compute crossover $\omega_{gc}$, nominal $\text{PM}_0$, delay-and-hold margin $\text{PM}_{\text{eff}} = \text{PM}_0 - \frac{180}{\pi}\omega_{gc}(\tau_d + T_{\text{samp}}/2)$, and sensitivity peak $M_s = 1/\inf_\omega |1 + L(j\omega)|$.
4. **Limiting asymptotic checks:** Before trusting any numerical audit, check four exact limits:
   - **High-gain limit ($K \to \infty$):** Does an extra LHP pole or RHP zero pull root-locus branches into the RHP, or does $K_{\max}$ stay finite under ZOH sampling?
   - **Zero-delay limit ($\tau_d \to 0, T_{\text{samp}} \to 0$):** Does $\text{PM}_{\text{eff}}$ recover continuous $\text{PM}_0$ and $G_{\text{ZOH}}(z)$ converge to continuous poles via $z \approx 1 + sT_s$?
   - **Low-frequency limit ($s \to 0$):** Does $S(0) = 1/(1+K_p)$ vanish only when $L(s)$ contains an integrator upstream of disturbances?
   - **Observer-controller separation limit:** Do eigenvalues of $A - BK$ and $A - LC$ remain independent while $M_s$ and noise gain $\|K(sI - A + BK + LC)^{-1}L\|_\infty$ stay bounded?

## 2. Worked Example: End-to-End Synthetic Electromechanical Loop Audit

Consider the synthetic plant $G_p(s) = \frac{4.0}{s + 2.0}$ with the PI controller $G_c(s) = 3.0 + \frac{10.0}{s}$:
- **Closed-loop polynomial:** $s(s+2) + 4(3s + 10) = s^2 + 14s + 40 = (s + 4)(s + 10) = 0$. Here $\omega_n = \sqrt{40} = 6.3246\text{ rad/s}$, $\zeta = \frac{14}{2\sqrt{40}} = 1.1068$ (overdamped, with real poles at $-4$ and $-10\text{ rad/s}$). Two real poles alone would give no overshoot, but the PI controller adds a closed-loop zero at $-10/3 = -3.333\text{ rad/s}$, closer to the origin than either pole. The step response $y(t) = 1 + \frac{1}{3}e^{-4t} - \frac{4}{3}e^{-10t}$ therefore overshoots by about $4.3\%$ at $t = 0.38\text{ s}$.
- **Steady-state ramp constant:** $K_v = \lim_{s\to 0} s\,G_c(s)G_p(s) = \frac{4.0 \times 10.0}{2.0} = 20.0\text{ s}^{-1}$, so unit-ramp error is $e_{ss,\text{ramp}} = 0.0500\text{ s}$.
- **Bode crossover & delay limit:** Solving $|G_c(j\omega)G_p(j\omega)| = 1$ gives $\frac{4\sqrt{9\omega^2 + 100}}{\omega\sqrt{\omega^2 + 4}} = 1 \implies \omega^4 + 4\omega^2 = 144\omega^2 + 1600 \implies \omega^4 - 140\omega^2 - 1600 = 0 \implies \omega_{gc}^2 = 70 + \sqrt{6500} = 150.62 \implies \omega_{gc} = 12.273\text{ rad/s}$. There $\angle G_c(j\omega_{gc}) = -90^\circ + \arctan(3 \times 12.273 / 10) = -90^\circ + 74.805^\circ = -15.195^\circ$ and $\angle G_p(j\omega_{gc}) = -\arctan(12.273/2) = -80.744^\circ$, so $\text{PM}_0 = 180^\circ - 95.939^\circ = 84.06^\circ$. Even with $\tau_d = 0.040\text{ s}$ and $T_{\text{samp}} = 0.020\text{ s}$ ($\tau_{\text{eff}} = 0.050\text{ s}$), $\text{PM}_{\text{eff}} = 84.06^\circ - \frac{180}{\pi}(12.273)(0.050) = 48.90^\circ$, still a comfortable margin.
- **Discrete ZOH pole check at $T_{\text{samp}} = 0.020\text{ s}$:** Continuous poles $-4, -10$ map roughly to $e^{-0.08} = 0.9231$ and $e^{-0.20} = 0.8187$, safely inside the unit circle.

## 3. Model Assumptions and Scope Boundaries

Chaining linearized continuous metrics with half-sample hold lag breaks down if $\omega_{gc} T_{\text{samp}} > 1\text{ rad}$ or if actuator saturation triggers integrator windup. All numbers are synthetic synthesis checks with no physical certification claims.
