# Case Analysis: Model Discrimination and Parameter Identifiability in Feedback Loops

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. Closed-Loop Parameter Non-Identifiability and Degeneracy

Matching a single closed-loop step metric, steady-state error, or phase margin does **not** uniquely identify plant parameters or controller structure! Three classic degeneracies arise frequently in feedback control audits:
1. **Closed-loop feedback correlation (direct identification failure):** In a closed loop $y = G_p u + v$ operating under fixed proportional controller $u = -K y$ with zero external excitation ($r = 0$) and unmeasured output disturbance/noise $v$, input and noise satisfy $u = -\frac{K}{1 + G_p K}v$. Regressing $y$ against $u$ simply recovers $-1/K$—the inverse of the **controller**—rather than the plant $G_p$!
2. **Steady-state gain vs. actuator/sensor scaling degeneracy:** Matching $e_{ss,\text{step}} = 1/(1 + K_p G_c(0))$ at a single operating gain identifies only the loop product $K_{\text{loop}} = G_c(0) G_p(0) H(0)$, failing to separate forward plant DC gain $G_p(0)$ from sensor gain $H(0)$ or actuator efficiency.
3. **Time delay vs. high-frequency lag degeneracy at a single crossover:** At one fixed gain crossover $\omega_{gc}$, a pure transport delay $e^{-s\tau_d}$ producing phase loss $-\omega_{gc}\tau_d$ and an unmodeled high-frequency first-order pole $(1 + s/\omega_f)^{-1}$ producing phase loss $-\arctan(\omega_{gc}/\omega_f)$ can yield the **identical** measured phase margin!

## 2. Orthogonal Experimental Probes That Break Degeneracies

To restore mathematical parameter identifiability without altering safety boundaries:
- **External persistently exciting reference or two-controller switching:** Injecting a known multi-sine or step reference $r(t)$ uncorrelated with disturbance $v(t)$ allows unbiased **indirect identification** of $G_p(s) = \frac{T_{yr}(s)}{T_{ur}(s)}$ (ratio of reference-to-output and reference-to-input closed-loop spectra), or changing controller gain $K_1 \neq K_2$ breaks the fixed-controller correlation.
- **Multi-frequency Bode sweep beyond $\omega_{gc}$:** Evaluating phase across $\omega \in [0.5\omega_{gc}, 4\omega_{gc}]$ separates linear-in-$\omega$ transport delay phase ($-\omega\tau_d$, dropping unboundedly while magnitude stays flat) from saturating $-90^\circ$ first-order pole phase (accompanied by $-20\text{ dB/decade}$ magnitude roll-off).
- **Load-disturbance vs. setpoint injection:** Comparing $Y(s)/R(s)$ against $Y(s)/D(s)$ separates sensor scaling $H(0)$ from forward plant gain $G_p(0)$.

## 3. Worked Example: Delay vs. Filter-Pole Degeneracy Discrimination

Consider two competing synthetic open-loop models around $L_0(s) = \frac{5.0}{s}$ ($\omega_{gc} = 5.00\text{ rad/s}$, nominal $\text{PM}_0 = 90.0^\circ$):
- **Model M1 (pure delay):** $L_1(s) = \frac{5.0}{s} e^{-s\tau_d}$ with $\tau_d = 0.140\text{ s}$. At $\omega_{gc} = 5.00\text{ rad/s}$, $|L_1(j5)| = 1.000$ and $\text{PM}_1 = 90.0^\circ - \frac{180}{\pi}(5.00)(0.140) = 49.89^\circ$.
- **Model M2 (unmodeled filter pole):** $L_2(s) = \frac{5.0}{s(1 + s/p_f)}$ with $p_f = 5.980\text{ rad/s}$ and gain adjusted by $\sqrt{1 + (5/5.980)^2} = 1.3035$ so $|L_2(j5)| = 1.000$ at $\omega_{gc} = 5.00\text{ rad/s}$! Then $\arctan(5.00/5.980) = 39.90^\circ$, giving $\text{PM}_2 = 90.0^\circ - 39.90^\circ$? Wait: with $\tau_d$ giving $40.11^\circ$ lag ($\text{PM}_1 = 49.89^\circ$), setting $\arctan(5.00/p_f) = 40.11^\circ$ puts $p_f = \frac{5.00}{\tan(40.11^\circ)} = 5.935\text{ rad/s}$ (gain factor $1.3075$), making $\text{PM}_2 = 49.89^\circ$ identically at $\omega_{gc} = 5.00\text{ rad/s}$!
- **Breaking the degeneracy at $\omega = 15.0\text{ rad/s}$:** At $\omega = 15.0\text{ rad/s}$, Model M1 has phase $-90^\circ - \frac{180}{\pi}(15.0)(0.140) = -210.3^\circ$ (already past $-180^\circ$!), whereas Model M2 has phase $-90^\circ - \arctan(15.0/5.935) = -158.4^\circ$ (never reaches $-180^\circ$!) and drops by $20\text{ dB/decade}$ faster in magnitude! Probing at $\omega = 15.0\text{ rad/s}$ cleanly separates the two models by $51.9^\circ$ of phase.

## 4. Model Assumptions and Scope Boundaries

Mathematical identifiability guarantees only parameter uniqueness under noise-free synthetic LTI models; it does not establish physical hardware qualification, industrial PLC safety certification, aerospace flight clearance, or clinical closed-loop dosing validity.
